# Rebuilding the package pages

The pages in `/packages` are exported from the Claude Design canvas
"CA Packages – Services Page Looks" (https://claude.ai/artifact/2ELtC8kAAWgj9mfTBZr9bS).
Edit the design there (the Corkboard and Guidance boards are the source; the notebook boards are derived), then:

1. Download the canvas `project/` files (Corkboard, Guidance, AskRazi, RequestPackage .dc.html) into a folder.
2. `python3 derive.py Corkboard.dc.html Notebook.dc.html "Essay Notebook packages"` and
   `python3 derive.py Guidance.dc.html GuidanceNotebook.dc.html "College guidance packages (notebook)"` (run inside that folder).
3. `PKG_SRC=<that folder> PKG_RUNTIME=../../packages/runtime.js python3 build_live.py ../../packages`
   (images already live in `/packages/img`, so the image copy step is skipped when PKG_IMG is missing).
4. Commit and push; Netlify deploys. Check https://packages.leagueboundconsulting.com/applications and /guidance on desktop and phone.

Do not hand-edit `packages/applications.html` or `packages/guidance.html`.
