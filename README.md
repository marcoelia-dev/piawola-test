# Piawola: website test

A small static test page for the history of 37 Clara Street, Corinda.
It exists only to try the publishing pipeline: this folder → GitHub → Vercel.

- `index.html`: the main landing page, film style with a strip of film frames as the timeline; photos in `film/reel/`
- `test1/` to `test4/` and `test6/` to `test8/`: draft landing pages (test8 is the landing page in the original dark colours) (test1 is the first film version; test5 became the main page and now redirects to it)
- `plain/index.html`: the earlier plain landing page; photos in `images/`
- `images/`: web-sized copies of four out-of-copyright State Library of Queensland photographs, plus the 1999 house photo (CoreLogic, credited)

The full history and viewer stay on the owner's computer and are not part of this repository.

No build step: on Vercel, use Framework Preset "Other", leave Build Command empty and
Output Directory as the repository root.
