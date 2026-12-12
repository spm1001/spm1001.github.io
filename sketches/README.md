# Sketches

Ideas for the next version of this site, made with Claude on 21 Nov 2026. Not part of the Hugo build: Hugo only publishes `public/`, built from `content/`, `layouts/`, `static/` and friends, so nothing here goes live on the site.

- `web/drystone/` — "the opposite of Slopstrap": one page that flips between Slopstrap's look, its literal opposite, and its opposite in spirit.
- `web/site/` — four mockups of the site in Sameer's house style (A notebook, B found/learned/made/said, C start-here map, an essay page) and an overview page with the case for rebuilding and six ideas beyond a reskin.

The words in the mockups are Claude's placeholder copy, not Sameer's.

`web/site/*.html` are built and self-contained. To rebuild after editing `web/site/src/`: `cd web/site && python3 build.py` (`head.html` is the house-style kit from `sameer-kit/house-style/scripts/design_system.py --inline` (spm1001/sameer-kit; it was the house-style repo until 12 Dec 2026); `data.js` is the post list taken from this repo).

Moved here on 12 Dec 2026 from the private repo `spm1001/site-sketches` (now archived), which keeps the original history and the session handoff.
