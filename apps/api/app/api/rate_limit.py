import logging
from collections.abc import Awaitable, Callable
from math import ceil

import redis.exceptions
from fastapi import HTTPException, Request, Response
from redis.asyncio import Redis

from app.logging_config import exception_fields

logger = logging.getLogger(__name__)

# Fixed-window counter, run atomically in Redis. Returns 0 when the request is
# allowed, else the milliseconds left in the window. Adapted from
# fastapi-limiter 0.1.6 (Apache-2.0).
_LUA_SCRIPT = """
local key = KEYS[1]
local limit = tonumber(ARGV[1])
local expire_time = ARGV[2]

local current = tonumber(redis.call('get', key) or "0")
if current > 0 then
    if current + 1 > limit then
        return redis.call("PTTL", key)
    end
    redis.call("INCR", key)
    return 0
end
redis.call("SET", key, 1, "px", expire_time)
return 0
"""


class RateLimitStore:
    """Process-wide limiter state. `redis` stays None, and limiting is off, until
    init() is called with a live connection."""

    redis: Redis | None = None
    lua_sha: str | None = None
    lua_script = _LUA_SCRIPT
    prefix = "rate-limit"

    @classmethod
    async def init(cls, redis: Redis) -> None:
        cls.redis = redis
        cls.lua_sha = await redis.script_load(cls.lua_script)


def client_ip(request: Request) -> str:
    """The visitor IP the Next.js BFF asserts via X-Forwarded-Client-Ip (see
    apps/web/src/utils/clientIp.ts) -- Caddy's own X-Forwarded-For would only
    ever show the BFF's shared egress IP. Falls back to the raw connecting IP
    for local dev / direct calls that bypass the BFF."""
    ip = request.headers.get("x-forwarded-client-ip")
    if not ip:
        ip = request.client.host if request.client else "unknown"
    return ip


async def bff_client_identifier(request: Request) -> str:
    """Rate-limit key: the caller IP (see client_ip) plus the request path, so
    each route has its own bucket per caller."""
    return f"{client_ip(request)}:{request.scope['path']}"


def rate_limit_exceeded(pexpire: int) -> None:
    raise HTTPException(
        status_code=429,
        detail="Too many requests. Please slow down.",
        headers={"Retry-After": str(ceil(pexpire / 1000))},
    )


def rate_limiter(times: int, seconds: int) -> Callable[[Request, Response], Awaitable[None]]:
    """Builds a per-route rate-limit dependency.

    Fails open if Redis (and therefore RateLimitStore) is unavailable --
    every other Redis touchpoint in this app (CacheRepository,
    get_redis_client()) already fails open the same way.
    """

    async def dependency(request: Request, response: Response) -> None:
        await enforce_rate_limit(request, response, times, seconds)

    return dependency


async def enforce_rate_limit(
    request: Request,
    response: Response,
    times: int,
    seconds: int,
    *,
    scope: str | None = None,
) -> None:
    """Counts this request against `times` per `seconds` for the caller and raises
    429 when the limit is exceeded. `scope` splits one route into several buckets,
    for routes whose limit depends on the request body (see map_corrections).
    Fails open exactly as rate_limiter() does."""
    if RateLimitStore.redis is None:
        return

    rate_key = await bff_client_identifier(request)
    if scope is not None:
        rate_key = f"{rate_key}#{scope}"
    key = f"{RateLimitStore.prefix}:{rate_key}"
    milliseconds = seconds * 1000

    try:
        try:
            pexpire = await RateLimitStore.redis.evalsha(
                RateLimitStore.lua_sha, 1, key, str(times), str(milliseconds)
            )
        except redis.exceptions.NoScriptError:
            RateLimitStore.lua_sha = await RateLimitStore.redis.script_load(
                RateLimitStore.lua_script
            )
            pexpire = await RateLimitStore.redis.evalsha(
                RateLimitStore.lua_sha, 1, key, str(times), str(milliseconds)
            )
    except redis.exceptions.RedisError as exc:
        # The key embeds the caller identifier, so it is not logged.
        logger.warning(
            "Rate limiting failed open -- Redis error",
            extra={"event": "rate_limit.fail_open", **exception_fields(exc)},
        )
        return

    if pexpire != 0:
        rate_limit_exceeded(pexpire)
