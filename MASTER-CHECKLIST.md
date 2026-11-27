# Master checklist for every new real-estate landing page

Built from four live sites (United Athila, Serenia, Raahee Parna, Tanish Urbania) and Gateway to Europe. Tick every box in order. Rule 0 applies to every line: never invent a fact. A missing fact becomes a visible placeholder and an entry in the README.

Companion files: `new-landing-page-prompt.md` (the build prompt), `landing-page-playbook.md`, `reusable-js.zip` (form, popup, dropdown, guide scripts) and `landing-toolkit.zip` (`qa.py`, `audit.js`, `optimize.sh`).

---

## Phase 0. Collect inputs (before any design)
- [ ] Project name, short brand (brand + locality, used in every H1), developer, locality and city
- [ ] Domain and where it is registered; canonical host (https, no www)
- [ ] RERA number, status (pre-launch, new launch, under construction, ready), possession date
- [ ] Site address, pincode, map pin or coordinates
- [ ] Land area, towers, units, green space, amenity count
- [ ] Configurations with carpet areas and all-inclusive prices; cost sheet; launch offers
- [ ] Brochure PDFs, floor plans, renders, logo, developer details
- [ ] Sales phone, WhatsApp, manager name and email (blank is allowed)
- [ ] Connectivity and nearby place names (names only; distances only if printed in the brochure)
- [ ] Hosting plan: Git deploy or zip upload; GitHub repo name (check the spelling of an existing repo before creating another)
- [ ] Written permission to use the brochure renders and prices publicly (some brochures are marked "internal use")
- [ ] Spot conflicts between sources (the brochure said 1,099 sq ft where the price table said 1,098; 714 vs 715) and ask which is right
- [ ] Note any images captioned as another project's photo; leave them out

## Phase 1. Images
- [ ] Extract the embedded images from the PDF (`pdfimages`), not page screenshots. Watermarks usually sit on a separate layer, so the originals are clean. Combine transparency masks.
- [ ] Skip logos of other brands, price-table images and duplicates
- [ ] Convert to WebP: photos at most 1,600 px (quality about 74), floor plans at most 2,000 px (quality about 85)
- [ ] Make 480 and 800 px versions for phones (photos quality 60 to 64, plans 72 to 76)
- [ ] Descriptive hyphenated file names; labels say "artist's impression" for renders
- [ ] Hero image under 110 KB at 800 px, preloaded with `fetchpriority="high"`

## Phase 2. Structure and URLs
- [ ] `/` landing page, `/blog/` hub with search and filters, category pages, `/sitemap/` HTML site map, `/thank-you/` and `/404.html` (both noindex)
- [ ] Project pages: price list, floor plans, RERA details, amenities, overview
- [ ] Keyword pages: "2 BHK flats in <locality>", "3 BHK flats in <locality>" (one per configuration)
- [ ] Locality guides: living in, schools and colleges, hospitals and shopping, roads, metro and airport
- [ ] Buying guides: size comparison, how to read a cost sheet, launch-stage buying checklist
- [ ] URLs lowercase, hyphenated, keyword in the slug, trailing slash, at most 3 levels
- [ ] One main keyword per page; no two pages chase the same search

## Phase 3. Landing page content (in this order)
- [ ] Header, hero with H1 (brand + locality), status badge, price-from chip, Enquire and Cost Sheet buttons, enquiry form
- [ ] Trust strip (developer, RERA or location, status)
- [ ] Key highlights counters
- [ ] Configurations and pricing (all-inclusive price, "terms and conditions apply, subject to change")
- [ ] Overview with master plan
- [ ] Gallery with the artist's-impression note
- [ ] Floor plans: tabs and a zoom viewer
- [ ] Amenities (icon grid and clubhouse detail)
- [ ] Location: tap-to-load map, connectivity list (times marked approximate and from the brochure)
- [ ] Developer and RERA with a verify link
- [ ] Guides teaser (3 cards and quick links to project pages)
- [ ] FAQ: 8 to 10 questions, several linking into guides; schema text identical to the visible text
- [ ] Final contact form, footer with site map link, disclaimer, RERA, mobile call bar, floating WhatsApp
- [ ] Disclaimer present: renders are artist's impressions, prices and specifications subject to change as per approvals
- [ ] No fake reviews, awards, scarcity, guaranteed returns or invented distances

## Phase 4. Guide content
- [ ] Each guide answers one question completely, has key takeaways, a contents list, related guides and a soft call to action
- [ ] Aim for 500+ words of article text (measured without headers, cards and sidebar). Our live guides average 250 to 380, so this is a target not yet reached; add real substance, never padding
- [ ] Place names with Google Maps links and a "how this guide was compiled" note
- [ ] Per-size price pages may show an approximate per sq ft figure only if labelled as your own arithmetic
- [ ] First H2 on each page is a content heading (use a paragraph for "Key takeaways" and for form titles)

## Phase 5. On-page SEO (every page)
- [ ] Title at most 60 characters: brand + locality first, price-from where it fits; unique
- [ ] Description at most 160 characters with price-from, sizes, developer; unique
- [ ] Exactly one H1 with brand + locality; no skipped heading levels
- [ ] Self-referencing canonical, `lang="en-IN"`, viewport, theme colour
- [ ] Open Graph and Twitter tags; 1200x630 share image that loads
- [ ] Every image has alt text containing the project name (also lightbox captions); decorative images `alt=""`
- [ ] Every image has width and height; `srcset` and `sizes`; lazy-load below the fold
- [ ] Descriptive internal link text, never "click here"; every page reachable within 2 to 3 clicks; HTML site map in the footer
- [ ] noindex only on thank-you, 404 and the HTML site map

## Phase 6. Structured data (JSON-LD)
- [ ] Home: Organization/RealEstateAgent, WebSite, WebPage/RealEstateListing, ApartmentComplex with amenities, Apartment per configuration, Product with price range per configuration, ImageObject, ItemList of project pages, BreadcrumbList, FAQPage
- [ ] Add when known: RERA identifier, street address, geo coordinates, `sameAs` (Google Business, YouTube, social)
- [ ] Guides: BlogPosting + BreadcrumbList; hubs: CollectionPage + ItemList
- [ ] Prices in schema equal prices on the page; FAQ schema equals the visible FAQ word for word
- [ ] Every block parses; no references to ids that do not exist

## Phase 7. Design and usability
- [ ] Pick a palette and fonts; if matching an existing site, copy its stylesheet instead of re-drawing
- [ ] Self-hosted WOFF2 fonts, at most 2 families, preloaded, `font-display: swap`
- [ ] Mobile first; no sideways scroll at 360, 390 and 1280 px; tap targets at least 44 px; body text at least 16 px (14 px compact on phones is accepted only where contrast and spacing hold)
- [ ] No popup on page load; the enquiry popup opens only after a click
- [ ] Styled dropdown that shows carpet area under each option; fire a `change` event whenever code sets the select value
- [ ] Form validation: errors appear only after the field was touched; every field has an error element
- [ ] Single-cell form header centred when only the project field is shown (no manager)
- [ ] Respect `prefers-reduced-motion`; visible focus; skip link with a real target

## Phase 8. Accessibility (run the axe scan; target zero violations)
- [ ] Text contrast at least 4.5:1. Gold or yellow text on white fails (2.35:1); use a darker gold (`#8a5800`) on light backgrounds and keep bright gold on dark bands
- [ ] Placeholder and muted text at least 4.5:1
- [ ] A `<main id="main">` landmark on every page, including guides, hub, site map, thank-you and 404
- [ ] Wide tables in a scroll container that can take keyboard focus (`tabindex="0"`, `role="region"`, label)
- [ ] Labels on every form field; buttons and links have names
- [ ] Do not use `content-visibility:auto` on sections: it confused the accessibility scan and gave false failures

## Phase 9. Performance
- [ ] Largest paint under 2.5 s, layout shift under 0.1, blocking time low; test on slow 4G with a 4x slower CPU
- [ ] Minify CSS and JS; ship a trimmed stylesheet to guide pages (ours fell from 65 KB to 24 KB)
- [ ] Load the form library (Supabase, 108 KB) on first touch of a form or when idle, never in the critical path
- [ ] Home HTML about 14 KB compressed; drop unused icons from the SVG sprite; compact JSON-LD
- [ ] Hero preloaded; below-the-fold images lazy; phone-sized image versions
- [ ] `?v=` version on every local CSS and JS link, bumped on every change; version constants set in the generator scripts so re-runs do not reset them
- [ ] Cache images and fonts for a year, CSS and JS for a day

## Phase 10. Technical files
- [ ] `sitemap.xml` with only indexable 200 URLs and `lastmod`
- [ ] `robots.txt` with the Sitemap line; do not Disallow noindex pages; never block CSS, JS or images
- [ ] `.htaccess`: https and non-www redirect, `/index.html` redirect to the folder, custom 404, gzip, directory listing off, deny `README`, `package.json`, `scripts/`, HSTS and nosniff headers
- [ ] Favicon set, apple-touch icon at the root, web manifest, share image, all generated from the logo
- [ ] Scripts and sources kept under `scripts/` (blocked by `.htaccess`)

## Phase 11. Lead capture
- [ ] All values live in `config.js`; phone behind Call and WhatsApp buttons, not printed
- [ ] Every form posts to the shared `enquiries` table with project, developer, manager fields, source and page URL
- [ ] `AUTO_POPUP_SECONDS` is 0
- [ ] Thank-you page (noindex) with next steps
- [ ] Submit one real test lead and confirm the row and the notification email (we skipped this to avoid a test row; do it once on the live site)

## Phase 12. QA before deploy (run these and fix every failure)
- [ ] `python3 qa.py <site> "<brand regex>"`: titles, descriptions, H1, alt text, links, JSON-LD, FAQ match, sitemap, balanced tags (0 problems)
- [ ] `node audit.js <url> / /blog/ <a guide>`: speed, overflow, console errors, accessibility (0 violations)
- [ ] Playwright at 360, 390 and 1280 px: no overflow, no console errors, no failed requests
- [ ] Popup stays closed after 18 seconds idle; opens on click; plan buttons preselect the dropdown
- [ ] Open the page on a real phone
- [ ] Re-count guide words on article text only

## Phase 13. Deploy and verify live
- [ ] Add the website in Hostinger, confirm DNS and SSL
- [ ] Deploy by Git (connect the repo, branch `main`) or by zip upload without `.git`, `scripts/` and `*.md`
- [ ] Check live: `/`, `/blog/`, `/sitemap.xml`, `/robots.txt`, `/favicon.ico` return 200; the live title matches the repo; http and www redirect in one hop where the platform allows
- [ ] Pushing to GitHub is not the same as live; confirm the live URL after every deploy
- [ ] Changed images are cached by the CDN for days: version the file URLs

## Phase 14. Launch (day 0 to week 1)
- [ ] Search Console Domain property verified with the DNS TXT record
- [ ] Submit `sitemap.xml`; request indexing for the home page and the key pages (about 10 a day)
- [ ] Rich Results Test on the home page and one guide; Lighthouse on mobile
- [ ] Bing Webmaster Tools, or IndexNow for updated URLs
- [ ] Add the live site to the reusable-JS and playbook notes if anything new was learnt

## Phase 15. Off-site (this is what moves rankings)
- [ ] Google Business Profile for the sales office, with the website link and photos; same name, address and phone everywhere
- [ ] A link from the developer's official website and social pages
- [ ] Listings on 99acres, Housing, Magicbricks, Square Yards that link to the site
- [ ] YouTube video and social profiles linking to the site; add them to `sameAs`
- [ ] Real reviews only
- [ ] Real photos or a walk-through video once available (renders alone rank less well)
- [ ] A new domain usually takes 4 to 8 weeks to climb

## Phase 16. Keep it ranking
- [ ] Weekly: one new guide; update guides when facts change
- [ ] After 1 week: Pages report in Search Console; fix "Crawled, not indexed", "Duplicate", "Soft 404", "Blocked by robots"
- [ ] After 4 weeks: queries, positions, Core Web Vitals; improve pages stuck at positions 8 to 20
- [ ] Monthly: re-run `qa.py` and `audit.js`; check prices, availability, RERA and manager details are current
- [ ] Redirect every duplicate or old domain to the main site (301); never leave two live copies

---

## Mistakes we actually hit (check each one)
1. Images 404 because file names did not match the HTML (`aerial-1..jpg` vs `aerial-1.jpg`). Test every image on the live site.
2. Icons that were one oversized JPEG renamed `.png` or `.ico`. Generate a real square icon set.
3. Two live domains with the same content. Redirect the extras.
4. FAQ schema that did not match the visible FAQ.
5. Old CSS and JS cached for weeks. Use `?v=` and short caching; keep the version in the generator script.
6. CDN kept old copies of changed images. Version image URLs.
7. A brand-name clash (United Athila vs United Athle). Put the locality in every title and H1.
8. Only a landing page and no project pages.
9. Pushing is not deploying. Check the live site.
10. A stray extra `</div>` closed the article early and pushed text outside it (our 2 BHK and 3 BHK pages). Run the tag-balance check.
11. Word counts that included page headers and cards overstated guide length. Count article text only.
12. Copied stylesheets kept references to the other project's images (a 404). Search copied CSS for `images/`.
13. Gold text on white failed contrast on all the older sites.
14. `content-visibility:auto` caused false accessibility failures. Leave it off.
15. Copied scripts must keep the plan-button and dropdown link: setting a select's value from code needs a `change` event.
16. A form validated on blur before anyone typed. Validate only after the field is touched.
17. A repo with a near-identical name already existed (`getwaytoeurope`). Check the repo list before creating or pushing.
18. A brochure marked "internal training" and captioned with another project's name: confirm permission before publishing.
19. Mis-typed upload tokens and stale upload links on Hostinger: copy the token exactly, regenerate the link on a 404.
20. Full-page screenshots show lazy-loaded images as blank. Scroll the page before judging.
