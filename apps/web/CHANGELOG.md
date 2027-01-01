# Changelog

## [0.33.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.32.1...web@v0.33.0) (2027-01-01)


### Features

* **web:** improve SEO indexability of the home and info pages ([#471](https://github.com/sprajeesh/location-intelligence/issues/471)) ([9a2cd18](https://github.com/sprajeesh/location-intelligence/commit/9a2cd181af2e9b7eb13db89b7c6709a06feac4af))

## [0.32.1](https://github.com/sprajeesh/location-intelligence/compare/web@v0.32.0...web@v0.32.1) (2026-10-28)


### Bug Fixes

* **web:** keep score category and facility labels on one line ([#450](https://github.com/sprajeesh/location-intelligence/issues/450)) ([8dd7342](https://github.com/sprajeesh/location-intelligence/commit/8dd7342ac824ad4db984b177ca12057af81b93e4))

## [0.32.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.31.0...web@v0.32.0) (2026-10-28)


### Features

* **ui:** language switcher re-alignment ([#447](https://github.com/sprajeesh/location-intelligence/issues/447)) ([9ad537a](https://github.com/sprajeesh/location-intelligence/commit/9ad537adf0a52e0b4ec8c604097793c3d1d99354))
* **web:** rename score settings button to "Score settings" ([#443](https://github.com/sprajeesh/location-intelligence/issues/443)) ([3eccf48](https://github.com/sprajeesh/location-intelligence/commit/3eccf484b2c6f00d5d4d76dc5dcee6e917c2031f))


### Bug Fixes

* adjust scale control css ([#441](https://github.com/sprajeesh/location-intelligence/issues/441)) ([e89b5fe](https://github.com/sprajeesh/location-intelligence/commit/e89b5fec259860f981a79f6aed810f25d9bc2774))
* **map:** leave a gap between map footer and result sheet ([#440](https://github.com/sprajeesh/location-intelligence/issues/440)) ([0296f5a](https://github.com/sprajeesh/location-intelligence/commit/0296f5a3be891628946831024828d773de2bbc44))

## [0.31.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.30.1...web@v0.31.0) (2026-10-24)


### Features

* **web:** move Report to an icon button in the mobile results sheet header ([#437](https://github.com/sprajeesh/location-intelligence/issues/437)) ([2f3f808](https://github.com/sprajeesh/location-intelligence/commit/2f3f8089ceba7ac882a2ba4d27346fcf6d99826e))


### Bug Fixes

* **web:** compact the overall score hero card on mobile ([#435](https://github.com/sprajeesh/location-intelligence/issues/435)) ([7294d12](https://github.com/sprajeesh/location-intelligence/commit/7294d1277193958800dc82dd79c6a26848544520))
* **web:** drop score prefix from mobile results sheet summary ([#434](https://github.com/sprajeesh/location-intelligence/issues/434)) ([5efe879](https://github.com/sprajeesh/location-intelligence/commit/5efe879384238db022d9d043fdbe34d8094eab45))
* **web:** keep map toolbar button size on mobile ([#433](https://github.com/sprajeesh/location-intelligence/issues/433)) ([3fd41ac](https://github.com/sprajeesh/location-intelligence/commit/3fd41ac42362bb079751f79b1017927ced0d44b3))
* **web:** match search padding in mobile results view to initial view ([#436](https://github.com/sprajeesh/location-intelligence/issues/436)) ([3d19d7a](https://github.com/sprajeesh/location-intelligence/commit/3d19d7a3d4f28be9ef161593b8da0e3d65912ad1))

## [0.30.1](https://github.com/sprajeesh/location-intelligence/compare/web@v0.30.0...web@v0.30.1) (2026-10-24)


### Bug Fixes

* **web:** upgrade @opennextjs/cloudflare to 1.20.13 for next 16.4.1 ([#429](https://github.com/sprajeesh/location-intelligence/issues/429)) ([ef9426f](https://github.com/sprajeesh/location-intelligence/commit/ef9426fa5a834fbc6352a350f6c3d4132540292d))

## [0.30.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.29.0...web@v0.30.0) (2026-10-23)


### Features

* **web:** hamburger inside mobile search, lens at right, shorter placeholder ([#425](https://github.com/sprajeesh/location-intelligence/issues/425)) ([ec47d00](https://github.com/sprajeesh/location-intelligence/commit/ec47d005cd28dd1994d79cf699386cb0cc78d78d))
* **web:** mobile declutter — overflow menu, no mobile footer, collapsed map toolbar ([#418](https://github.com/sprajeesh/location-intelligence/issues/418)) ([ec9dd4c](https://github.com/sprajeesh/location-intelligence/commit/ec9dd4c773573c6ed3ffbb79da9c4f4255992fc2))
* **web:** mobile foundations — 16px inputs, 44px touch targets, safe areas, dvh ([#417](https://github.com/sprajeesh/location-intelligence/issues/417)) ([3f0a869](https://github.com/sprajeesh/location-intelligence/commit/3f0a8693ddd16ec47468c7735e9d94ad56003370))
* **web:** mobile map-first layout with bottom results sheet ([#419](https://github.com/sprajeesh/location-intelligence/issues/419)) ([36c82f1](https://github.com/sprajeesh/location-intelligence/commit/36c82f172584dc426be8eb6552b0c4cf57a0d2d1))


### Bug Fixes

* **web:** upgrade next to 16.4.1 and ignore unfixable picomatch ReDoS ([#422](https://github.com/sprajeesh/location-intelligence/issues/422)) ([53a4f02](https://github.com/sprajeesh/location-intelligence/commit/53a4f0249e9cbfa8f3c893e06025c43a7601bb3f))


### Performance Improvements

* **web:** shared useIsDesktop listener, store selectors, lazy modals ([#420](https://github.com/sprajeesh/location-intelligence/issues/420)) ([b280a5e](https://github.com/sprajeesh/location-intelligence/commit/b280a5e983244e8d7c4065ae385d96d1b9d71e23))

## [0.29.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.28.0...web@v0.29.0) (2026-10-15)


### Features

* **web:** enable map correction submit only when required fields are set ([#410](https://github.com/sprajeesh/location-intelligence/issues/410)) ([0ab0e9e](https://github.com/sprajeesh/location-intelligence/commit/0ab0e9e1caadcf1984b7b495ff08cd1a0fb42a4a))
* **web:** map corrections UI behind a feature flag ([#389](https://github.com/sprajeesh/location-intelligence/issues/389)) ([#404](https://github.com/sprajeesh/location-intelligence/issues/404)) ([b52cd9d](https://github.com/sprajeesh/location-intelligence/commit/b52cd9d5b881355a11590b52b4a6445abf6a1371))

## [0.28.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.27.0...web@v0.28.0) (2026-10-14)


### Features

* **web:** add remove all markers button to map toolbar ([#383](https://github.com/sprajeesh/location-intelligence/issues/383)) ([7f8c364](https://github.com/sprajeesh/location-intelligence/commit/7f8c364eb7899e0ad6493b72ad397e2ef9c3be6e))
* **web:** switch global font to Plus Jakarta Sans ([#385](https://github.com/sprajeesh/location-intelligence/issues/385)) ([c13e23a](https://github.com/sprajeesh/location-intelligence/commit/c13e23a3430d0eef5d826a627ae71459bbbf3d24))

## [0.27.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.26.0...web@v0.27.0) (2026-10-13)


### Features

* **web:** add close button to search radius panel ([#377](https://github.com/sprajeesh/location-intelligence/issues/377)) ([0c394b9](https://github.com/sprajeesh/location-intelligence/commit/0c394b9c795a1eefe381b95d2bbc6712e5c15e3c))
* **web:** mark matched address with house icon instead of parcel polygon ([#378](https://github.com/sprajeesh/location-intelligence/issues/378)) ([c40602e](https://github.com/sprajeesh/location-intelligence/commit/c40602ea8525b03317b63e2a688f8966f1850736))
* **web:** redesign mobile map view controls ([#376](https://github.com/sprajeesh/location-intelligence/issues/376)) ([152b9e6](https://github.com/sprajeesh/location-intelligence/commit/152b9e63562fdf3da5e61ed3fa549bd3037da82b))

## [0.26.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.25.0...web@v0.26.0) (2026-10-12)


### Features

* frontend error tracking and request ID correlation ([#359](https://github.com/sprajeesh/location-intelligence/issues/359)) ([#367](https://github.com/sprajeesh/location-intelligence/issues/367)) ([f1d343c](https://github.com/sprajeesh/location-intelligence/commit/f1d343c5bb5d24afac7ab91356d4204d4e37bc37))
* per-action correlation IDs across frontend, API and backend logs ([#360](https://github.com/sprajeesh/location-intelligence/issues/360)) ([#368](https://github.com/sprajeesh/location-intelligence/issues/368)) ([dbfb028](https://github.com/sprajeesh/location-intelligence/commit/dbfb02849cca2154e0d0210bc2b4b67571406452))


### Bug Fixes

* **web:** hide footer caption on mobile ([#370](https://github.com/sprajeesh/location-intelligence/issues/370)) ([7c6f4eb](https://github.com/sprajeesh/location-intelligence/commit/7c6f4eb1e7660e6532a58c8ea4a7774d99e3103a))

## [0.25.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.24.0...web@v0.25.0) (2026-10-09)


### Features

* **web:** add language switcher (EN/MI) to the footer ([#345](https://github.com/sprajeesh/location-intelligence/issues/345)) ([df446ce](https://github.com/sprajeesh/location-intelligence/commit/df446ce347f769cc0a23dadf99c03612628ab3fe))
* **web:** add Textarea ui component ([#343](https://github.com/sprajeesh/location-intelligence/issues/343)) ([434cb2f](https://github.com/sprajeesh/location-intelligence/commit/434cb2fc171ffad91c713a52b50f10d8677b2c09))
* **web:** let Button submit forms and style links like buttons ([#342](https://github.com/sprajeesh/location-intelligence/issues/342)) ([cfc6f13](https://github.com/sprajeesh/location-intelligence/commit/cfc6f13ea380834ca0639f23eb8be01e03c7bb6b))
* **web:** redesign Contact, FAQ and About pages for desktop ([#344](https://github.com/sprajeesh/location-intelligence/issues/344)) ([9e9b790](https://github.com/sprajeesh/location-intelligence/commit/9e9b7903da9ca7d5c66e8876673dcd99a288602b))

## [0.24.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.23.2...web@v0.24.0) (2026-10-08)


### Features

* add Contact page and feedback form ([#337](https://github.com/sprajeesh/location-intelligence/issues/337)) ([192476a](https://github.com/sprajeesh/location-intelligence/commit/192476a83cab1339cc5bdf4f56c0ec0bdc6a7662))

## [0.23.2](https://github.com/sprajeesh/location-intelligence/compare/web@v0.23.1...web@v0.23.2) (2026-10-08)


### Bug Fixes

* **web:** add CSP, HSTS and Permissions-Policy headers ([#333](https://github.com/sprajeesh/location-intelligence/issues/333)) ([2cbca73](https://github.com/sprajeesh/location-intelligence/commit/2cbca73d3de90a10e20290dccf93a0cf4f62eec2))

## [0.23.1](https://github.com/sprajeesh/location-intelligence/compare/web@v0.23.0...web@v0.23.1) (2026-10-06)


### Bug Fixes

* **web:** keep mobile controls inside the panel on small screens ([#325](https://github.com/sprajeesh/location-intelligence/issues/325)) ([009dfb3](https://github.com/sprajeesh/location-intelligence/commit/009dfb33dba2185556d7ac8578e74f95df99f65b))

## [0.23.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.22.0...web@v0.23.0) (2026-10-05)


### Features

* **web:** display app name and version in responsive footer ([#317](https://github.com/sprajeesh/location-intelligence/issues/317)) ([da8e6c4](https://github.com/sprajeesh/location-intelligence/commit/da8e6c42cdb680c01ab0e7b927f615ed81e92bba))
* **web:** reorganize Report button placement and labels ([#320](https://github.com/sprajeesh/location-intelligence/issues/320)) ([e3eda14](https://github.com/sprajeesh/location-intelligence/commit/e3eda14a3bab24fd26ac9fa5a57836197c3068b3))


### Bug Fixes

* **web:** keep footer version visible when copyright truncates ([#318](https://github.com/sprajeesh/location-intelligence/issues/318)) ([5d1953b](https://github.com/sprajeesh/location-intelligence/commit/5d1953ba09c58a3baefae0b95349c505a5ed2b88))

## [0.22.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.21.0...web@v0.22.0) (2026-10-03)


### Features

* **api:** report data model with per-facility score breakup and low-score hints ([#306](https://github.com/sprajeesh/location-intelligence/issues/306)) ([7a02e59](https://github.com/sprajeesh/location-intelligence/commit/7a02e5925bb65f148b3b9d40f0a7cdae678be80b))

## [0.21.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.20.0...web@v0.21.0) (2026-10-02)


### Features

* **web:** add /faq and /about pages ([#292](https://github.com/sprajeesh/location-intelligence/issues/292)) ([9850361](https://github.com/sprajeesh/location-intelligence/commit/9850361f22c73eff36e7c18946c0b0c9451ba5be))
* **web:** add site footer and /data-sources page ([#291](https://github.com/sprajeesh/location-intelligence/issues/291)) ([c0987d1](https://github.com/sprajeesh/location-intelligence/commit/c0987d12ad03f58ef471e53b6ad0acc051957767))
* **web:** show app version in footer ([#294](https://github.com/sprajeesh/location-intelligence/issues/294)) ([ab436d6](https://github.com/sprajeesh/location-intelligence/commit/ab436d64417c111d16662e81bec67ddc07cd840a))


### Bug Fixes

* **web:** validate locale param and escape JSON-LD ([#293](https://github.com/sprajeesh/location-intelligence/issues/293)) ([cfa0f55](https://github.com/sprajeesh/location-intelligence/commit/cfa0f5512ae0f0053b416e7b3b76831b44d617bb))

## [0.20.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.19.0...web@v0.20.0) (2026-09-30)


### Features

* **seo:** fix JSON-LD URLs, server-render html lang, stabilise sitemap ([#288](https://github.com/sprajeesh/location-intelligence/issues/288)) ([82de6c4](https://github.com/sprajeesh/location-intelligence/commit/82de6c424e4c68c8c1f1ec71eebc4c1b7df43331))

## [0.19.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.18.0...web@v0.19.0) (2026-09-29)


### Features

* **seo:** add robots.ts and dynamic sitemap metadata routes ([#282](https://github.com/sprajeesh/location-intelligence/issues/282)) ([12852bd](https://github.com/sprajeesh/location-intelligence/commit/12852bde8d5a60e05a73bdd2b0a6cfe3586fbc74))
* **seo:** enhance page metadata, hreflang alternates, keywords,   and JSON-LD schema ([#283](https://github.com/sprajeesh/location-intelligence/issues/283)) ([41e653a](https://github.com/sprajeesh/location-intelligence/commit/41e653a75c853ab49e7b2b80077a1fba602ffadb))


### Bug Fixes

* **i18n:** replace placeholder strings in mi.json with authentic te reo Maori translations ([#284](https://github.com/sprajeesh/location-intelligence/issues/284)) ([d1ac0cb](https://github.com/sprajeesh/location-intelligence/commit/d1ac0cb4d16a17fd6a2bcb52a75c8d9e19a896c1))

## [0.18.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.17.0...web@v0.18.0) (2026-09-28)


### Features

* **web,api:** expose facility-level score sub-components in UI ([#278](https://github.com/sprajeesh/location-intelligence/issues/278)) ([48b3989](https://github.com/sprajeesh/location-intelligence/commit/48b3989248083a180078fbad3f9bc6aaa23c7ea2))
* **web:** improve scoring config modal UI/UX ([#277](https://github.com/sprajeesh/location-intelligence/issues/277)) ([4618ab3](https://github.com/sprajeesh/location-intelligence/commit/4618ab3c6d8e75727c944d9d1df37374aea13086))

## [0.17.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.16.0...web@v0.17.0) (2026-09-27)


### Features

* **web:** add back navigation to score explain modal ([#272](https://github.com/sprajeesh/location-intelligence/issues/272)) ([988c74d](https://github.com/sprajeesh/location-intelligence/commit/988c74d689b232ed07f8123994a91c946d305529))
* **web:** show score alongside weight in explain modal bars ([#273](https://github.com/sprajeesh/location-intelligence/issues/273)) ([579ca98](https://github.com/sprajeesh/location-intelligence/commit/579ca985a640963744ce7cfca5d653db3dd7970b))

## [0.16.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.15.0...web@v0.16.0) (2026-09-27)


### Features

* **web:** redesign score explanation modal ([#267](https://github.com/sprajeesh/location-intelligence/issues/267)) ([746a379](https://github.com/sprajeesh/location-intelligence/commit/746a379918085b849f12b384b1316f74e2e0a617))

## [0.15.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.14.0...web@v0.15.0) (2026-09-25)


### Features

* **api,web:** add score explainability with per-criterion breakdown and contribution weights ([#263](https://github.com/sprajeesh/location-intelligence/issues/263)) ([a7a0eb4](https://github.com/sprajeesh/location-intelligence/commit/a7a0eb46f130f5d15ccb0f854fb6b1feb7a80ae3))

## [0.14.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.13.0...web@v0.14.0) (2026-09-24)


### Features

* **web:** move Scoring and Theme controls off the map into app-level placement ([#247](https://github.com/sprajeesh/location-intelligence/issues/247)) ([0ef78a8](https://github.com/sprajeesh/location-intelligence/commit/0ef78a8cedfcb7cc185f2236d4a38348a813e24f))
* **web:** rebrand primary color scale to [#007198](https://github.com/sprajeesh/location-intelligence/issues/007198) ([#257](https://github.com/sprajeesh/location-intelligence/issues/257)) ([a0083ae](https://github.com/sprajeesh/location-intelligence/commit/a0083aee21d70b73e191f1a2fa1b728cc27098f5))


### Bug Fixes

* **web,api:** route remaining literal colors through brand tokens ([#249](https://github.com/sprajeesh/location-intelligence/issues/249)) ([06686f7](https://github.com/sprajeesh/location-intelligence/commit/06686f77e9324ab1336d0957ddfcb5f58a0c0cf6))
* **web:** apply brand color to secondary/outline/ghost variants and headings ([#259](https://github.com/sprajeesh/location-intelligence/issues/259)) ([e3d4940](https://github.com/sprajeesh/location-intelligence/commit/e3d49408c80f5feb2a9834cb5bd5643f99b5e353))
* **web:** neutralize outline variant text and dedupe 404 CTA styling ([#256](https://github.com/sprajeesh/location-intelligence/issues/256)) ([d5a3618](https://github.com/sprajeesh/location-intelligence/commit/d5a3618f9295cd8591b3cc9d18c77168eff87731))

## [0.13.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.12.4...web@v0.13.0) (2026-09-22)


### Features

* display wikidata-linked facilities in facility marker popups ([#216](https://github.com/sprajeesh/location-intelligence/issues/216)) ([dd66c53](https://github.com/sprajeesh/location-intelligence/commit/dd66c53b1ef95434d0b6692f2d5aacc31b90f2ad))
* surface OSM contact/hours tags on facility markers (Stage 1) ([#215](https://github.com/sprajeesh/location-intelligence/issues/215)) ([44a7ca2](https://github.com/sprajeesh/location-intelligence/commit/44a7ca284866981561c1d2f2bc592f074bbb37c8))

## [0.12.4](https://github.com/sprajeesh/location-intelligence/compare/web@v0.12.3...web@v0.12.4) (2026-09-21)


### Bug Fixes

* **ui:** show text on exit navigation button at larger screens ([#209](https://github.com/sprajeesh/location-intelligence/issues/209)) ([c5a20e7](https://github.com/sprajeesh/location-intelligence/commit/c5a20e75aa5050ef2389fe1dce5e2689fd675c9b))
* **web:** close map popup when exiting navigation ([#210](https://github.com/sprajeesh/location-intelligence/issues/210)) ([7c3f4f3](https://github.com/sprajeesh/location-intelligence/commit/7c3f4f3a8c33bc368bb15820e0071004e359314c))
* **web:** show Route icon instead of Undo2 when a travel mode is active ([#211](https://github.com/sprajeesh/location-intelligence/issues/211)) ([2b3c7e1](https://github.com/sprajeesh/location-intelligence/commit/2b3c7e16494e505a74ae9ed600824e13c3169572))
* **web:** show Route icon on mobile map view button when a route is displayed ([#212](https://github.com/sprajeesh/location-intelligence/issues/212)) ([2c9d8c0](https://github.com/sprajeesh/location-intelligence/commit/2c9d8c0b8abb44ef94ece36f54be50f3a0cb70b7))

## [0.12.3](https://github.com/sprajeesh/location-intelligence/compare/web@v0.12.2...web@v0.12.3) (2026-09-19)


### Bug Fixes

* **web:** clear map overlays when address is cleared or changed ([#206](https://github.com/sprajeesh/location-intelligence/issues/206)) ([7e07c34](https://github.com/sprajeesh/location-intelligence/commit/7e07c340eb0d45064c844f0c6bd8121d92293961))
* **web:** remove redundant nav search bar ([#205](https://github.com/sprajeesh/location-intelligence/issues/205)) ([b2da9f5](https://github.com/sprajeesh/location-intelligence/commit/b2da9f5d0566ec7de8669c943c91bc5c11a78d46))

## [0.12.2](https://github.com/sprajeesh/location-intelligence/compare/web@v0.12.1...web@v0.12.2) (2026-09-17)


### Bug Fixes

* **web:** consolidate facility popup back-to-results icon into nav row ([#201](https://github.com/sprajeesh/location-intelligence/issues/201)) ([15006df](https://github.com/sprajeesh/location-intelligence/commit/15006df22d835c847fc027463758003477910ab4))
* **web:** stop selected-facility marker from shadowing popup clicks ([#200](https://github.com/sprajeesh/location-intelligence/issues/200)) ([e858efd](https://github.com/sprajeesh/location-intelligence/commit/e858efd01c4740d0cc3632ade7b686c4d51dd4b1))

## [0.12.1](https://github.com/sprajeesh/location-intelligence/compare/web@v0.12.0...web@v0.12.1) (2026-09-16)


### Bug Fixes

* **web:** stop discarding explicit category weights that match a coincidental default ([#196](https://github.com/sprajeesh/location-intelligence/issues/196)) ([139c282](https://github.com/sprajeesh/location-intelligence/commit/139c28207f3c4b76f8b288b384a0d6d4e2c5adf3))

## [0.12.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.11.0...web@v0.12.0) (2026-09-15)


### Features

* **web:** pick route mode directly from facility marker popups ([#187](https://github.com/sprajeesh/location-intelligence/issues/187)) ([7cce2bf](https://github.com/sprajeesh/location-intelligence/commit/7cce2bf603e95b2be0e60fae8191cff10e5a7f23))

## [0.11.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.10.0...web@v0.11.0) (2026-09-14)


### Features

* **web:** add exact-value input alongside each category weight slider ([#182](https://github.com/sprajeesh/location-intelligence/issues/182)) ([69bd112](https://github.com/sprajeesh/location-intelligence/commit/69bd112b268cd8cb14cb9a4852f18fe233ab26a8))
* **web:** merge Nearby Facilities tab into Score tab with per-facility marker visibility ([#184](https://github.com/sprajeesh/location-intelligence/issues/184)) ([3ef68cc](https://github.com/sprajeesh/location-intelligence/commit/3ef68cc0eccb87a758c4c1b863722cde04e5a4e5))


### Bug Fixes

* **web:** block Save on zero-weight categories, explain why in Settings ([#183](https://github.com/sprajeesh/location-intelligence/issues/183)) ([92d106f](https://github.com/sprajeesh/location-intelligence/commit/92d106fc73d989b0cae08aa0eda0504987c42ecc))

## [0.10.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.9.0...web@v0.10.0) (2026-09-14)


### Features

* **web:** add lucide icons to score panel categories ([#173](https://github.com/sprajeesh/location-intelligence/issues/173)) ([e00e963](https://github.com/sprajeesh/location-intelligence/commit/e00e9638d3e7b78c07a97ee6927b959360b43a24))

## [0.9.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.8.0...web@v0.9.0) (2026-09-09)


### Features

* **web:** add brand logo and wired into the app manifest ([#170](https://github.com/sprajeesh/location-intelligence/issues/170)) ([370fbdb](https://github.com/sprajeesh/location-intelligence/commit/370fbdb877bf400ea94d4742169b47c41b5e2d04))


### Bug Fixes

* **web:** Restore search bar visibility on mobile landing screen ([#169](https://github.com/sprajeesh/location-intelligence/issues/169)) ([ea1026b](https://github.com/sprajeesh/location-intelligence/commit/ea1026b5bbe47584a66568bf32e4eaf3fe29cfa1))

## [0.8.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.7.0...web@v0.8.0) (2026-09-09)


### Features

* **web:** improved icon styling for map markers ([#166](https://github.com/sprajeesh/location-intelligence/issues/166)) ([ccbae58](https://github.com/sprajeesh/location-intelligence/commit/ccbae586ee8cfa6138fa3675b03af741aa2c3a5f))
* **web:** Show parcel details card on click with contextual positioning ([#165](https://github.com/sprajeesh/location-intelligence/issues/165)) ([62c3ae4](https://github.com/sprajeesh/location-intelligence/commit/62c3ae48b07f1c5a85f01c4916cf8d28b4212b68))


### Bug Fixes

* **web:** Make MapToolbarContainer accessible on small screens ([#164](https://github.com/sprajeesh/location-intelligence/issues/164)) ([f8fa6b5](https://github.com/sprajeesh/location-intelligence/commit/f8fa6b572f995db76b979c7262ff4560962d74c8))

## [0.7.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.6.0...web@v0.7.0) (2026-09-06)


### Features

* **web:** Add collapsible results panel with responsive positioning ([#156](https://github.com/sprajeesh/location-intelligence/issues/156)) ([f97a20a](https://github.com/sprajeesh/location-intelligence/commit/f97a20a44e0a14a19353ef4697c5e28be29be216))
* **web:** Hide zoom buttons on mobile screens ([#160](https://github.com/sprajeesh/location-intelligence/issues/160)) ([86fddb5](https://github.com/sprajeesh/location-intelligence/commit/86fddb5223a881125786118085b333c0b3599170))
* **web:** Remove mobile-specific code from PanelCollapseButton ([#157](https://github.com/sprajeesh/location-intelligence/issues/157)) ([e6aa0fc](https://github.com/sprajeesh/location-intelligence/commit/e6aa0fc75dcd41fc388de1cc39b431ce0c468235))
* **web:** responsive results panel layout in mobile screen ([#159](https://github.com/sprajeesh/location-intelligence/issues/159)) ([b26c841](https://github.com/sprajeesh/location-intelligence/commit/b26c84181f89701c59b69774fef7bfa0dadafda6))

## [0.6.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.5.0...web@v0.6.0) (2026-09-03)


### Features

* **web:** hide clear button in navigation mode input fields ([#153](https://github.com/sprajeesh/location-intelligence/issues/153)) ([442cae3](https://github.com/sprajeesh/location-intelligence/commit/442cae3f602bed6cd0d4b506faf241cadb9a7075))
* **web:** move settings button to top of map toolbar ([#152](https://github.com/sprajeesh/location-intelligence/issues/152)) ([4bebb92](https://github.com/sprajeesh/location-intelligence/commit/4bebb9211c4e9444272adc58731b7e339f060997))
* **web:** pin results/route panel as a sidebar with mobile 60/40 split ([#150](https://github.com/sprajeesh/location-intelligence/issues/150)) ([44e5c6a](https://github.com/sprajeesh/location-intelligence/commit/44e5c6aefd39bee8217f1bf089818cb502089a0c))
* **web:** style walking routes with dashed lines and thinner weight ([#151](https://github.com/sprajeesh/location-intelligence/issues/151)) ([e1ceb9e](https://github.com/sprajeesh/location-intelligence/commit/e1ceb9e4baa02c05b0249838e68159719bf9bea8))


### Bug Fixes

* **web:** include API key header in parcels BFF proxy ([#148](https://github.com/sprajeesh/location-intelligence/issues/148)) ([e8078f0](https://github.com/sprajeesh/location-intelligence/commit/e8078f01b2d021522c29bf496dea0502d2309196))

## [0.5.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.4.0...web@v0.5.0) (2026-09-02)


### Features

* **web:** highlight matched parcel on address search instead of a pin ([#140](https://github.com/sprajeesh/location-intelligence/issues/140)) ([5090034](https://github.com/sprajeesh/location-intelligence/commit/5090034fefe0110bbe5991673c91b9aeee83b5bf))


### Bug Fixes

* **ui:** prevent long facility names from pushing distance and navigate button out of alignment ([#138](https://github.com/sprajeesh/location-intelligence/issues/138)) ([b5a1095](https://github.com/sprajeesh/location-intelligence/commit/b5a1095e5c0330f6c561ace89619221d8df51d0b))
* **web:** prevent analysis results from re-zooming map after address search ([#143](https://github.com/sprajeesh/location-intelligence/issues/143)) ([5a91bd5](https://github.com/sprajeesh/location-intelligence/commit/5a91bd553af15dee7d7a45843592e26122a5c4df))

## [0.4.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.3.1...web@v0.4.0) (2026-08-31)


### Features

* **web:** add food and drink category support to location scoring UI ([#133](https://github.com/sprajeesh/location-intelligence/issues/133)) ([4ca3b26](https://github.com/sprajeesh/location-intelligence/commit/4ca3b268bda2746115aaf7868b40e26503058cf8))


### Bug Fixes

* **nav:** fix NaNh duration display by normalizing route API response ([#134](https://github.com/sprajeesh/location-intelligence/issues/134)) ([6cc79a8](https://github.com/sprajeesh/location-intelligence/commit/6cc79a8e7c489853a5948259fa52bd328db0eefd))

## [0.3.1](https://github.com/sprajeesh/location-intelligence/compare/web@v0.3.0...web@v0.3.1) (2026-08-31)


### Bug Fixes

* **nav:** proxy route requests through backend to fix straight-line production bug ([#127](https://github.com/sprajeesh/location-intelligence/issues/127)) ([434e124](https://github.com/sprajeesh/location-intelligence/commit/434e124a9900c73b86291cb32c62b2ec98557c45))

## [0.3.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.2.1...web@v0.3.0) (2026-08-28)


### Features

* **web:** improvements to the slider ([#120](https://github.com/sprajeesh/location-intelligence/issues/120)) ([3e35d2f](https://github.com/sprajeesh/location-intelligence/commit/3e35d2f89f888e86c42b487edacf85f126185a48))


### Bug Fixes

* **web:** hide address suggestion list immediately on selection ([#121](https://github.com/sprajeesh/location-intelligence/issues/121)) ([3a86a9a](https://github.com/sprajeesh/location-intelligence/commit/3a86a9a9c0931290162e96c9f442ad2ead0bf8ba))
* **web:** restore address when returning from navigate mode ([#123](https://github.com/sprajeesh/location-intelligence/issues/123)) ([0171154](https://github.com/sprajeesh/location-intelligence/commit/017115406ad77a31204160163d6c6f72851b606f))

## [0.2.1](https://github.com/sprajeesh/location-intelligence/compare/web@v0.2.0...web@v0.2.1) (2026-08-24)


### Bug Fixes

* **web:** keep modal header/footer visible on mobile viewports ([#116](https://github.com/sprajeesh/location-intelligence/issues/116)) ([7ce67d5](https://github.com/sprajeesh/location-intelligence/commit/7ce67d5af79573de40ede45fc89aa1d2e6ce7a77))

## [0.2.0](https://github.com/sprajeesh/location-intelligence/compare/web@v0.1.0...web@v0.2.0) (2026-08-24)


### Features

* **web:** add category weightage sliders to Settings ([#111](https://github.com/sprajeesh/location-intelligence/issues/111)) ([9aef073](https://github.com/sprajeesh/location-intelligence/commit/9aef0734f0f07a63aa964c3c8de3793a6d2ecdea))
* **web:** animate results panel, score reveal, and facility list ([#109](https://github.com/sprajeesh/location-intelligence/issues/109)) ([96e2b88](https://github.com/sprajeesh/location-intelligence/commit/96e2b8883a2fe5af43591d83f72660f978476da7))
* **web:** inline weight sliders in Settings, one per category header ([#112](https://github.com/sprajeesh/location-intelligence/issues/112)) ([e763b7e](https://github.com/sprajeesh/location-intelligence/commit/e763b7e0c884ed7903a14d9a19317db0f61bd818))

## Changelog

All notable changes to the Web frontend will be documented in this file.
