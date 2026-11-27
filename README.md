# Gateway to Europe, Charholi (https://gatewaytoeurope.com)

Static HTML/CSS/JS site, styled to match United Athila (green and gold, Montserrat and Inter, same section layout and guide pages). Every page is generated from `scripts/content.py` (facts and copy) and `scripts/build_site.py` (layout):

```bash
python3 scripts/build_site.py   # rebuilds index.html, /blog/**, /sitemap/, sitemap.xml, robots.txt, .htaccess
python3 scripts/qa.py           # SEO and integrity checks (alt text, H1, titles, links, JSON-LD, FAQ match)
```

After any change to CSS or JS, bump `VER` in `scripts/content.py` and rebuild, so visitors get the new files.

## Settings
`js/config.js` holds the project name, developer, relationship manager (name and email are blank), phone and the shared Supabase keys. The phone is never printed as text; it sits behind Call and WhatsApp buttons.

## TODO: facts we do not have yet (nothing was invented)
| Item | Where to add it |
|---|---|
| MahaRERA registration number | `FAQ`, RERA page copy and footer text; add `identifier` to the ApartmentComplex schema in `build_site.py` |
| Full cost sheet (stamp duty, registration, GST) and launch offers | The all-inclusive prices in `PRICES` and `CONFIGS` come from the brochure (terms and conditions apply); extend the price-list guide when the cost sheet arrives |
| Possession date | FAQ |
| Street address, pincode, map coordinates | `org()` and `home()` in `build_site.py` |
| Manager name and email | `js/config.js` |
| Developer website and social profiles | add `sameAs` in `org()` |
| 3 BHK largest plan is labelled 1,099 sq ft in the brochure drawing and 1,098 in the price table and sales write-up; the site says 1,098 | confirm with developer |
| 2 BHK second size is 714 in the price table and 715 in the write-up; the site says 715 | confirm with developer |
| Permission to use the brochure renders publicly; all are labelled artist's impression | confirm with developer |

## Deploy (Hostinger static hosting)
1. Add the website for gatewaytoeurope.com in Hostinger and confirm DNS and SSL.
2. Deploy by Git (connect the repo, branch `main`) or upload a zip of the site without `.git`, `scripts/` and `*.md`.
3. Check `/`, `/blog/`, `/sitemap.xml`, `/favicon.ico` return 200.
4. Search Console: add the Domain property (DNS TXT), submit `sitemap.xml`, request indexing for the home page and the five project pages.

## Off-site tasks (these move rankings)
Google Business Profile with the website link; listings on 99acres, Housing, Magicbricks, Square Yards; a link from the developer's website; YouTube and social profiles linking here. A new domain usually takes 4 to 8 weeks to climb.
