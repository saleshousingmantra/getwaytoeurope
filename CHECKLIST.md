# Gateway to Europe: parity checklist against United Athila and Serenia (28 Nov 2026, v2)

How to read it: each row is something the two live sites do well, or something a deeper audit found. "Match" means Gateway to Europe does the same or better, checked with the numbers shown. "Needs you" means it depends on information only you or the developer can give. "After deploy" means it can only be measured on the live site.

**Correction to v1:** the first version said every guide had at least 500 words. That count included page headers, cards and the sidebar. Counting only the article body, the guides are shorter, for all three sites (section 1). The checklist below uses the fair count.

## 1. Content depth
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| Indexable pages | 17 | 17 | 19 | Better |
| Guides (not counting hubs) | 12 | 11 | 14 | Better |
| Project pages: price list, floor plans, RERA, amenities, overview | Yes | Yes | Yes | Match |
| Locality guides: living, schools, hospitals, connectivity | Yes | Yes | Yes (4) | Match |
| Buying guides: size comparison, cost sheet, launch checklist | Yes | Yes | Yes (3) | Match |
| Keyword pages for "2 BHK flats in Charholi" and "3 BHK flats in Charholi" | No | No | Yes | Better |
| Average guide body length (article text only) | 248 words | 288 words | 380 words | Better |
| Guides with at least 500 words of body text | 0 of 12 | 0 of 11 | 0 of 14 | Gap, all three sites |
| Home page words | 1,038 | 1,485 | 1,419 | Match |
| FAQ questions on home, with links into guides | 7 | 10 | 10, 6 linked | Match |

## 2. On-page SEO
| Check | Result |
|---|---|
| Titles at most 60, descriptions at most 160, all unique | Match (0 over, 19 of 19 unique) |
| One H1 per page with brand or locality | Match (19 of 19) |
| Canonical, hreflang, Open Graph on every indexable page | Match |
| `lang="en-IN"` on every page | Match |
| Alt text on every image, with the project name | Match |
| Image width and height set (no layout shift) | Match |
| Phone-sized image versions (`srcset`) | Better (123 of 124; UA 38 of 140, Serenia 23 of 119) |
| Every page within 2 clicks of the home page, no orphans | Match |
| Breadcrumbs on guide pages (UI and schema) | Match |

## 3. Structured data
| Check | Result |
|---|---|
| Organization / RealEstateAgent, WebSite, WebPage, Apartment complex, BreadcrumbList, FAQPage, ImageObject, ItemList | Match |
| FAQ schema equals the visible FAQ word for word | Match (checked by script) |
| Guides: BlogPosting + BreadcrumbList | Match |
| Offers and prices in schema (2 BHK ₹61–76 Lakh, 3 BHK ₹95 Lakh–1.17 Cr) | Match |
| RERA identifier, street address and map coordinates in schema | Needs you |

## 4. Trust and conversion
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| Price shown on home | Yes | Yes | Yes (from ₹61 Lakh) | Match |
| Price in the search-result title | No | No | Yes | Better |
| RERA number in hero, developer card and footer | Yes | Yes | No (placeholder) | Needs you |
| RERA QR code | Yes | Yes | No | Needs you |
| Street address and pincode | Yes | Yes | Area only | Needs you |
| Enquiry form in hero, contact section and popup | Yes | Yes | Yes | Match |
| Styled dropdown with carpet areas | Yes | Yes | Yes | Match |
| Call and WhatsApp buttons, phone not printed | Yes | Yes | Yes | Match |
| Sticky mobile bar and floating WhatsApp | Yes | Yes | Yes | Match |
| Popup opens only after a click | Yes | Yes | Yes | Match |
| Relationship manager name shown | Yes | Yes | Blank by your choice | Match |

## 5. Speed and layout (phone, slow 4G, 4x slower CPU, local test server)
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| First paint | 1.72 s | 1.62 s | 1.52 s | Better |
| Largest paint (target under 2.5 s) | 1.80 s | 1.77 s | 1.58 s | Better |
| Layout shift (target under 0.1) | 0 | 0 | 0 | Match |
| Data loaded on the home page (uncompressed) | 542 KB | 463 KB | 456 KB | Better |
| Horizontal scroll on phone and desktop | None | None | None | Match |

## 6. Technical
| Check | Result |
|---|---|
| robots.txt, sitemap.xml (19 URLs), `.htaccess` (https and non-www redirect, `/index.html` redirect, HSTS, caching) | Match |
| HTML site map page, linked in the footer, noindex | Match |
| Thank-you and 404 pages noindex | Match |
| Favicon, apple-touch icon, web manifest, 1200x630 share image | Match |
| CSS and JS carry `?v=` versions | Match |
| Self-hosted fonts, preloaded | Match |

## 7. Still open (cannot be matched from here)
| Item | Who |
|---|---|
| RERA number, address and pincode, possession date | You or the developer |
| Hosting: add gatewaytoeurope.com in Hostinger, deploy, confirm DNS and SSL | You (domain) and me (deploy) |
| Search Console Domain property, sitemap submission, request indexing | You |
| Google Business Profile, developer-site link, portal listings, YouTube and social profiles | You |
| Permission to use the brochure renders publicly | Developer |
| Size mismatches in the brochure (1,098 vs 1,099 sq ft; 715 vs 714 sq ft) | Developer |

## 8. Additional checkpoints (added after the deeper audit)
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| Accessibility scan (axe, WCAG A and AA plus best practice), home page | 1 rule, 15 elements | 4 rules, 7 elements | 0 | Better |
| Accessibility scan, a guide page | 3 rules, 31 elements | 1 rule, 6 elements | 0 | Better |
| Text colour contrast at least 4.5:1 (gold text on white was 2.35:1) | Fails | Not flagged on home | Passes everywhere | Better |
| `<main>` landmark on guide pages | No | Yes | Yes | Match |
| Skip link works (target exists) on every page | 1 of 17 | 1 of 17 | 19 of 19 | Better |
| First H2 on a guide is a content heading | No ("Key takeaways") | Yes | Yes | Match |
| Wide tables scrollable by keyboard | Not checked | Not checked | Yes | Match |
| HTML tags balanced on every page (new check in my script) | Not checked | Not checked | Yes (19 of 19) | Match |
| CSS sent to a guide page | 61 KB | 53 KB | 23 KB | Better |
| JavaScript sent to the home page, minified | 35 KB, no | 34 KB, no | 17 KB, yes | Better |
| Home page HTML, compressed | 15 KB | 10 KB | about 14 KB | Match |
| Form library (108 KB) kept out of the first paint | Loads with the page | Loads with the page | Loads after the page is idle or on first touch | Better |
| Security headers in `.htaccess` (HSTS, nosniff) | Yes | Yes | Yes | Match |
| Rich Results Test passes on home and one guide | Not run | Not run | After deploy | After deploy |
| Lighthouse mobile score (performance, SEO, accessibility) | Not run | Not run | After deploy | After deploy |
| Real-user speed data (Search Console Core Web Vitals, after about 28 days) | After deploy | After deploy | After deploy | After deploy |
| Server compression (Brotli or gzip) and cache headers confirmed on the live site | After deploy | After deploy | After deploy | After deploy |
| Guide body at least 500 words | No | No | No (avg 380) | Gap, all three sites |

**Score:** 54 of 64 checks match or beat United Athila and Serenia. 4 need your input, 4 can only be measured after deploy, and 2 are gaps shared by all three sites (guide length). The 6 items in section 7 are outside what I can do from here.
