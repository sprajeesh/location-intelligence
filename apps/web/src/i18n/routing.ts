export const routing = {
  locales: ["en", "mi"],
  defaultLocale: "en",
  localePrefix: "as-needed" as const, // Only prefix non-default locales
  // hreflang is set per page in metadata. The middleware's automatic Link header
  // would also advertise the noindexed /mi copies of the English-only info pages.
  alternateLinks: false,
};
