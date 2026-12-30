# Family package pages (current, Dec 28 2026)

`packages/hypsm.html` is one page used for every HYPSM family. The student's name comes from the end of the link, so no
family is ever named in this public repo. Make a link with `python3 family_link.py "First Last"`. A trimmed link goes to the homepage.
`packages/ten-emma.html` is the 10 schools page with Emma L. as the advisor and Razi-led prices (Dec 30 2026): `python3 family_link.py "First" ten`.
The 3 / 10 / Unlimited page is retired: to bring it back, restore its host rules in `_redirects`.

# Rebuilding the package pages

The pages in `/packages` are exported from the Claude Design canvas
"CA Packages – Services Page Looks" (https://claude.ai/artifact/2ELtC8kAAWgj9mfTBZr9bS).
The live pages are built from the "in between" boards: `Between.dc.html` (applications) and `GuidanceBetween.dc.html` (guidance), edited directly. The Corkboard/Guidance and Notebook boards are the older looks. Then:

1. Download the canvas `project/` files (Between, GuidanceBetween, AskRazi, RequestPackage .dc.html) into a folder.
2. (Only for the older notebook looks: `python3 derive.py Corkboard.dc.html Notebook.dc.html "Essay Notebook packages"` and
   `python3 derive.py Guidance.dc.html GuidanceNotebook.dc.html "College guidance packages (notebook)"`.)
3. `PKG_SRC=<that folder> PKG_RUNTIME=none PKG_IMG=none python3 build_live.py ../../packages`
   (the runtime and images already live in `/packages`, so those copy steps are skipped).
4. Commit and push; Netlify deploys. Check https://packages.leagueboundconsulting.com/applications and /guidance on desktop and phone.

Do not hand-edit `packages/applications.html` or `packages/guidance.html`.
