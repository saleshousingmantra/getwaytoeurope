# QA report (27 Nov 2026)

- 19 pages built: home, guides hub, 3 category pages, 11 guides, site map, thank-you, 404. `sitemap.xml` lists the 16 indexable pages; site map, thank-you and 404 are `noindex`.
- `scripts/qa.py`: 0 problems on titles (at most 60), descriptions (at most 160), unique titles and descriptions, one H1 per page with brand or locality, canonical, `lang="en-IN"`, alt text with the project name on every image and `data-alt`, image width and height, every link, image, CSS and JS path resolves, JSON-LD parses, FAQ schema equals the visible FAQ, `?v=` on local CSS and JS.
- Playwright at 360, 390 and 1280 px, 7 page types: no horizontal overflow, no console errors, no failed local requests, popup does not open by itself (checked after 18 s idle).
- Form: validation messages, bad phone message, styled dropdown with carpet areas, plan buttons preselect the dropdown. A live submission to Supabase was not run, to avoid test rows in the shared table.
- Guides of 410 to 580 words: the schools, hospitals, overview, amenities and cost-sheet guides are a little under the 500-word target; extend them when more facts arrive.
- Not measured: Lighthouse and real-device speed (run after deploy), Search Console data.
