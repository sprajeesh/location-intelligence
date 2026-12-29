"use client";

import Link from "next/link";
import { useTranslations } from "next-intl";
import { SurfacePanel } from "@/components/ui/SurfacePanel";
import { localizedPath } from "@/lib/localizedPath";

/**
 * Short description shown on the map before an address is chosen. It is in the
 * server-rendered HTML, so it is also the home page's indexable text.
 */
export function HomeIntro({ locale }: { locale: string }) {
  const t = useTranslations("homeIntro");

  return (
    <SurfacePanel as="section" aria-labelledby="home-intro-heading" className="p-4">
      <h2 id="home-intro-heading" className="text-base font-semibold text-ink">
        {t("title")}
      </h2>
      <p className="mt-1 text-sm text-slate-600">{t("body")}</p>
      <Link
        href={localizedPath(locale, "/faq")}
        className="mt-2 inline-flex min-h-11 items-center md:min-h-0 text-sm font-medium text-primary-600 hover:underline focus-visible:underline"
      >
        {t("faqLink")}
      </Link>
    </SurfacePanel>
  );
}
