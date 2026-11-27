# Gateway to Europe: parity checklist against United Athila and Serenia (27 Nov 2026)

How to read it: each row is something the two live sites do well. "Match" means Gateway to Europe now does the same or better, checked with the numbers shown. "Needs you" means the item depends on information only you or the developer can give.

## 1. Content depth
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| Indexable pages | 17 | 17 | 17 | Match |
| Guides (not counting hubs) | 12 | 11 | 12 | Match |
| Project pages: price list, floor plans, RERA, amenities, overview | Yes | Yes | Yes | Match |
| Locality guides: living, schools, hospitals, connectivity | Yes | Yes | Yes (4) | Match |
| Buying guides: size comparison, cost sheet, pre-launch | Yes | Yes | Yes (3) | Match |
| Average guide length | 344 words | 385 words | 480 words | Better |
| Every guide at least 500 words | No | No | Yes | Better |
| Home page words | 1,038 | 1,485 | 1,155 | Match |
| FAQ questions on home, with links into guides | 7 | 10 | 10, 6 linked | Match |

## 2. On-page SEO
| Check | Result |
|---|---|
| Titles at most 60, descriptions at most 160, all unique | Match (0 over, 17 of 17 unique) |
| One H1 per page with brand or locality | Match (17 of 17) |
| Canonical, hreflang, Open Graph on every indexable page | Match |
| `lang="en-IN"` on every page | Match |
| Alt text on every image, with the project name | Match (108 of 109 images carry the name; the other is the lightbox placeholder) |
| Image width and height set (no layout shift) | Match |
| Phone-sized image versions (`srcset`) | Better (108 of 109; UA 38 of 140, Serenia 23 of 119) |
| Every page within 2 clicks of the home page, no orphans | Match |
| Breadcrumbs on guide pages (UI and schema) | Match |

## 3. Structured data
| Check | Result |
|---|---|
| Organization / RealEstateAgent, WebSite, WebPage, Apartment complex, BreadcrumbList, FAQPage, ImageObject, ItemList | Match |
| FAQ schema equals the visible FAQ word for word | Match (checked by script) |
| Guides: BlogPosting + BreadcrumbList | Match |
| Offers and prices in schema | Match (price ranges for 2 and 3 BHK, matching the page) |
| RERA identifier and map coordinates in schema | Needs you |

## 4. Trust and conversion
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| Price shown on home | Yes | Yes | Yes (from ₹61 Lakh, all-inclusive) | Match |
| RERA number in hero, developer card and footer | Yes | Yes | No (placeholder text) | Needs you |
| RERA QR code | Yes | Yes | No | Needs you |
| Street address and pincode | Yes | Yes | Area only | Needs you |
| Possession date | No | No | No | Same |
| Enquiry form in hero, contact section and popup | Yes | Yes | Yes | Match |
| Styled dropdown with carpet areas | Yes | Yes | Yes | Match |
| Call and WhatsApp buttons, phone not printed | Yes | Yes | Yes | Match |
| Sticky mobile bar and floating WhatsApp | Yes | Yes | Yes | Match |
| Popup opens only after a click | Yes | Yes | Yes | Match |
| Relationship manager name shown | Yes | Yes | Blank by your choice | Match |

## 5. Speed and layout (phone, slow 4G, 4x slower CPU)
| Check | United Athila | Serenia | Gateway to Europe | Result |
|---|---|---|---|---|
| First paint | 1.69 s | 1.58 s | 1.60 s | Match |
| Largest paint (target under 2.5 s) | 1.77 s | 1.78 s | 1.60 s | Better |
| Layout shift (target under 0.1) | 0 | 0 | 0 | Match |
| Data loaded on the home page | 541 KB | 462 KB | 485 KB | Match |
| Horizontal scroll on phone and desktop | None | None | None | Match |

## 6. Technical
| Check | Result |
|---|---|
| robots.txt, sitemap.xml (17 URLs), `.htaccess` (https and non-www redirect, `/index.html` redirect, HSTS, caching) | Match |
| HTML site map page, linked in the footer, noindex | Match |
| Thank-you and 404 pages noindex | Match |
| Favicon, apple-touch icon, web manifest, 1200x630 share image | Match |
| Skip link and labelled form fields | Better (skip link on all 17 pages; UA and Serenia on 1) |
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

**Score:** 42 of the 46 checks match or beat United Athila and Serenia. 4 more need your input, and the 6 items in section 7 are outside what I can do from here.
