repo: razihecker-lbc-hub/website
branch: main

## Last sync
date: 2026-10-29T18:29:29Z
note: upload-thankyou/ holds the thank-you page release. Do not upload support.js or International College.dc.html from this project (the repo copies are newer).

### Updated in this project
- Trailing-slash URLs now normalized so nested paths load support.js correctly
- New post-booking page at /thank-you-league-bound-consulting/ (Thank You.dc.html + LANDINGS.thanks)
- Calendly event details (name, time, host) shown on the thank-you page
- Danya's law school label corrected to "Law School Applicant"
- Kian videos removed; Jo-An renamed Ju-Li-A

### Repo-only change, 2026-12-14 (not in Claude Design yet)
- Home hero background swapped from `mlp/bg/hero-bg.jpg` (AI student photo) to `assets/reserve-princeton-campus.jpg` (Blair Arch, Princeton); the hero's desktop and mobile scrims were darkened so text reads on the brighter photo. Layout unchanged. Re-apply after a fresh export.

### Repo-only change, 2026-12-20 (not in Claude Design yet)
- New "The Course" screen at /the-course (view `coursetour`, data in the `COURSE_TOUR` const, markup in the `isCourseTour` block after Resources, `data-ct-*` mobile CSS). Framework cards stack as you scroll (sticky + the `_ctFx` scroll handler in componentDidMount, off under 980px and for reduced motion); the course CTA sits mid-page so it doesn't butt against the site footer. It walks through every lesson of From Applicant to Accepted, the Admissions Officer's Guide and the essay library, using images from `course/img/`. The Resources dropdown and mobile menu "The Course" items now open this screen; its buttons go to course.leagueboundconsulting.com with utm_medium=course_tab.
- Written testimonials can set `pinLast: true` to sort to the very end of the Results wall (used for Beth F., mom of JJ and Leah). Re-apply both after a fresh export.

## Known gaps
- assets/shanghai-skyline.jpg (9 MB) and assets/international-flags.jpg (6.7 MB) are heavy; compress before or after pushing.
- mlp/videos/*.mp4 are referenced but binaries can't be verified from here; confirm they exist in the repo.
- Almaya removed from the site (Oct 2026). Delete `Elmayat.html` from the repo; /almaya and /elmayat 301 to the homepage.
- `support.js` keeps the /vendor repoint in the repo.

## Screen map
| Screen | Built from |
| --- | --- |
| Home, Services, Results, Resources, Team, Grad, Footer | League Bound Site.dc.html |
| Law / John Locke / Transfer / Summer / MBA / Founding Strategy / College Essays landings | League Bound Site.dc.html (LANDINGS const) |
| International Students (/international/college) | International College.dc.html (entry) + League Bound Site.dc.html (LANDINGS.international) |
| Thank You (/thank-you-league-bound-consulting/) | Thank You.dc.html (entry) + League Bound Site.dc.html (LANDINGS.thanks) |
| Photography, book covers, logos | assets/ |
| School logos, team photos, testimonial video | mlp/ |

## Private package pages (added Dec 2026)

`packages/` holds the college applications and college guidance pricing pages, served at
`https://packages.leagueboundconsulting.com/applications` and `/guidance` (also reachable at
`/packages/*.html` on the main domain). They are not linked from the site and are `noindex`.

- Source of truth is the Claude Design canvas "CA Packages – Services Page Looks" (notebook boards).
  The pages are exported with a small standalone runtime (`packages/runtime.js`); do not hand-edit
  `applications.html` / `guidance.html`, re-export instead.
- Routing: host rules for `packages.leagueboundconsulting.com` sit at the top of `_redirects`
  and must stay above the `/` rule. DNS: CNAME `packages` → `league-bound.netlify.app` in Wix.
- Personal links: `?f=LastName&p=3|10|u` (applications), `?f=LastName&g=9|10|11&p=g|pp|all&ca=3|10|u` (guidance).
- A fresh full-site export must keep `packages/` and the host rules.

## Booklet sign-up pages (added Dec 8 2026)

Hand-written static pages in `booklets/` (not a Claude Design export, so a fresh export must keep `booklets/`,
`assets/booklets/`, `mlp/misc/ji-avatar.jpg` and the booklet rules in `_redirects` / `netlify.toml`).

| URL | File | HubSpot form |
| --- | --- | --- |
| /harvard-booklet-signup | booklets/harvard.html | ab04c83c-43ed-4181-949a-5a366c6a603e |
| /penn-booklet-signup | booklets/upenn.html | 583a7384-5bb3-4015-a9a4-dfea681058dd |
| /cornell-booklet-signup | booklets/cornell.html | bae0ad50-39b2-419a-b39e-2cf3bc02f09b |
| /uc-booklet-signup | booklets/uc.html | 795f77e1-0386-447b-bc78-d02ea9a0502e |
| /stanford-yale-booklet-signup | booklets/stanford-yale.html | 1653bcdd-8728-412b-9595-3ecf84758853 |
| /booklet-thank-you | booklets/thank-you.html | (none) |

- Not linked anywhere and noindex (meta tag + X-Robots-Tag header). The old go.leagueboundconsulting.com/{harvard,upenn,cornell,uc,stanfordandyale}
  HubSpot pages 302 to these (HubSpot > Settings > Domains & URLs > URL Redirects); delete a redirect to bring a HubSpot page back.
- The forms are HubSpot's iframe embed, so HubSpot's booklet emails and the Zapier "<school> form to sales email sequence" Zaps keep working.
- `booklets/booklet.js` reads budget + grad year on submit, stores a segment in sessionStorage (nothing personal in the URL) and sends
  everyone to /booklet-thank-you, which shows: seniors (a, b) → essay-review Calendly + CA video; under $2k / 2031+ (d) → course;
  everyone else (c) → guidance-call Calendly + CG video. Calendly links carry utm_source=booklet and utm_campaign=<school>_booklet.
- Meta pixel PageView only (same as the HubSpot pages had).

## Course page (added Dec 11 2026)

`/course/` holds the From Applicant to Accepted sales page (`index.html`, `guarantee.html`, `img/`).
It is served at https://course.leagueboundconsulting.com (Netlify domain alias; Wix CNAME `course` →
`league-bound.netlify.app`, previously pointed at Course Creator 360's `sites.ludicrous.cloud`) and at
leagueboundconsulting.com/course. Host rules for it sit near the top of `_redirects`, above the `/` rule.
The checkout is an iframe of the Course Creator 360 offer page, which only works on a real domain
(Claude artifacts block it). The page shows a per-visitor 48-hour countdown for coupon ACCEPTED20
(20% off, set up in CC360 Payments → Coupons); the timer lives in the visitor's localStorage.
It is hand-built, not a Claude Design export.
Personal funnel codes (Dec 11 2026): links like `/?code=RAZI20-AB12&off=20&until=<unix seconds>` show that family's
code, price and a countdown to `until`, remembered in localStorage (`lbc_course_personal`); the page then strips those
params from the address bar. Anyone who arrived from a funnel email (`lbc_course_funnel`) never sees ACCEPTED20. The
codes themselves are created in CC360 Payments → Coupons by the Zapier coupon step (one use, 48 hours), on products
6b186806ad2c6e8036a24376 and 6b1867dcdc23db86cf101b9c.

## Course sales page (course/, served at course.leagueboundconsulting.com)

Hand-written, not a Claude Design export. Restructured Dec 16 2026 from Jacob Danis's "Webpage notes":
attention (hero: value prop, overview video, bundle, $299, big shining button, guarantee) → consulting
testimonials → Our Results (clearly labeled as consulting students) → Benefits → What's inside (features,
3-module course overview, Admissions Officer's Guide mini-course with the box mockup, no blurred photo) →
FAQ → Enroll (checkout embed) → About Razi, library, decision-day texts.
No public sale: the ACCEPTED20 48-hour timer and the $399 strike-through were removed. Personal funnel codes
(`?code=&off=&until=`) still show in the top bar and update the price. `course/video/course-overview.mp4` is the
web encode (720p, CRF 30) of "Web video draft 2".
Dec 16 2026 (round 2, Jacob's follow-up): benefits cut to the four that hold up, worded from Razi's overview video;
videos combined into one "20 videos · 2+ hours" tile (exact runtime of the AO videos not confirmed); course overview shows
the video's five sections; AO topics match the seven in the video; campus photos behind hero (Princeton), results (Yale),
AO (Harvard Memorial Hall) and enroll (Weeks Bridge), fixed/parallax on desktop; scroll-in reveal animations, count-up
stats and a gold scroll-progress line (script at the bottom of course/index.html; respects reduced motion).
Dec 16 2026 (round 3, Razi): byline pill at the top of the hero ("By Razi Hecker, Harvard '20 · Published in 50 Successful
Harvard Application Essays", photo course/img/razi-face.jpg); "essay booklets" and "how-to guides" wording; the five course
sections are photo cards that open an auto-playing walkthrough modal (lessons, what you walk away with; Esc/arrows/close;
data lives in the script after the cards); order is now FAQ → Enroll → Library → About → texts, with About restyled light
so two navy bands never touch; faint campus photos added behind benefits (Columbia), FAQ card (Yale), library (Princeton)
and About (MIT).

## Booklet sign-up pages and the flying testimonials (Jan 1, 2027)
- The booklet pages (`booklets/*.html`) use the homepage header and footer, copied in by `python3 tools/booklets/restyle.py`. Re-run it after changing the header or footer in `new/U1-GateScroll.dc.html`.
- The sign-up form sits on a plain leather book cover (`.tome` in `booklets/booklet.css`). Razi, Dec 31 2026: no photo cover and no opening animation, it looked AI-made and too long. "What's Included" uses the plain `book-*.webp` books. The card is wide on purpose so first and last name share a row.
- The privacy/terms checkbox was taken off all five HubSpot forms; one line under the form links both. The two optional texting checkboxes stay as they are while the Salesmsg carrier review (submitted Dec 31, 2026) is open.
- No "never before seen" wording on these pages (Razi). "Book a Free Consultation" sits only in the footer; the header button jumps to the form.
- The flying-testimonials band has 32 cards (was 24) in three files: `new/U1-GateScroll.dc.html`, `League Bound Site.dc.html`, `course/index.html`. Names are always filler behind the blur, never real. `tools/booklets/testimonial_band.py` is the script that added the 8 new ones; keep the count a multiple of 4.
