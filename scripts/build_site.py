# -*- coding: utf-8 -*-
"""Builds every page of gatewaytoeurope.com from scripts/content.py.   Run:  python3 scripts/build_site.py"""
import json, os, re, html, shutil
from PIL import Image
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
OG = DOMAIN + "/images/og-image.jpg"


def w(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)


_dim = {}
def dims(src):
    if src not in _dim:
        _dim[src] = Image.open(os.path.join(ROOT, src.lstrip("/"))).size
    return _dim[src]


def img(src, alt, cls="", sizes="100vw", eager=False, extra=""):
    """src like /images/gallery/name.webp ; picks -480 / -800 variants if they exist."""
    base = src[:-5]
    full_w, h = dims(src)
    ss = []
    for v in (480, 800):
        if os.path.exists(os.path.join(ROOT, f"{base}-{v}.webp".lstrip("/"))) and v < full_w:
            ss.append(f"{base}-{v}.webp {v}w")
    ss.append(f"{src} {full_w}w")
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" srcset="{", ".join(ss)}" sizes="{sizes}" width="{full_w}" height="{h}" alt="{E(alt, True)}" {load} {extra}>'.replace("  ", " ")


def A(desc):  # standard alt text
    return f"{SHORT}: {desc}"


LOGO = '<svg class="logo-mark" viewBox="0 0 64 64" width="38" height="38" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#a34f3c"/><path d="M16 50V32h5v-6h5v-6h4v-5h4v5h4v6h5v6h5v18z" fill="#fbf8ec"/><rect x="28" y="35" width="8" height="15" rx="4" fill="#a34f3c"/><rect x="21" y="36" width="4" height="6" fill="#a34f3c"/><rect x="39" y="36" width="4" height="6" fill="#a34f3c"/></svg>'


def head(title, desc, path, jsonld, robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", og_image=OG, og_alt=None, type_="website", css="style"):
    url = DOMAIN + path
    og_alt = og_alt or f"{SHORT}: European-inspired homes by {DEV}"
    assert len(title) <= 60, (len(title), title)
    assert len(desc) <= 160, (len(desc), desc)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False, indent=2)}</script>' for j in jsonld)
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, True)}">
<meta name="author" content="{DEV}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#a34f3c">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Charholi, Pune, Maharashtra">
<meta property="og:type" content="{type_}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{SHORT}">
<meta property="og:title" content="{E(title, True)}">
<meta property="og:description" content="{E(desc, True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:secure_url" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(og_alt, True)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title, True)}">
<meta name="twitter:description" content="{E(desc, True)}">
<meta name="twitter:image" content="{og_image}">
<meta name="twitter:image:alt" content="{E(og_alt, True)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/images/logo/favicon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://rgzpytocxhjzxsopkrmu.supabase.co" crossorigin>
<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/cormorant-garamond-latin-1.woff2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/montserrat-variable.woff2">
@@PRELOAD@@
<link rel="stylesheet" href="/css/{css}.css?v={VER}">
<script>document.documentElement.classList.add("js");</script>
{ld}
</head>
"""


ORG_ID = DOMAIN + "/#organization"
def org():
    return {"@type": ["RealEstateAgent", "Organization"], "@id": ORG_ID, "name": f"{NAME} by {DEV}", "url": DOMAIN + "/",
            "logo": DOMAIN + "/images/icon-512.png", "image": OG,
            "address": {"@type": "PostalAddress", "streetAddress": "Pathare Chowk, Charholi", "addressLocality": "Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "areaServed": {"@type": "City", "name": "Pune"},
            "contactPoint": [{"@type": "ContactPoint", "url": DOMAIN + "/#contact", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Marathi"]}]}


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(items)]}


NAV = [("Overview", "/#overview"), ("Homes", "/#homes"), ("Floor Plans", "/#plans"), ("Amenities", "/#amenities"), ("Location", "/#location"), ("Guides", "/blog/")]


def header(active=""):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if n == active else ""}>{n}</a>' for n, h in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<div id="progress" aria-hidden="true"></div>
<header class="nav" id="top">
  <a class="brand" href="/" aria-label="{NAME} Charholi home">{LOGO}<span class="brand-t"><b>{NAME}</b><small>Charholi, Pune</small></span></a>
  <button class="burger" id="navToggle" aria-expanded="false" aria-controls="mainNav" aria-label="Menu"><span></span><span></span><span></span></button>
  <nav id="mainNav" aria-label="Main">{links}
    <a class="btn btn-sm" href="#contact" data-open-modal data-intent="enquire">Enquire</a>
  </nav>
</header>"""


def interest_select(sid):
    opts = '<option value="">Select home type</option>' + "".join(f'<option value="{c["type"]}" data-sub="{c["sub"]}">{c["type"]}</option>' for c in CONFIGS) + '<option value="Not sure yet" data-sub="We will help you choose">Not sure yet</option>'
    return f'<select id="{sid}" name="interest" required>{opts}</select>'


def form(p, cta="Get Price & Brochure"):
    return f"""<form class="enq" id="{p}-form" novalidate>
  <div class="fld"><label for="{p}-name">Full name</label><input id="{p}-name" name="name" type="text" autocomplete="name" placeholder="Your name" required><p class="field-error" id="{p}-name-error"></p></div>
  <div class="fld"><label for="{p}-phone">Mobile number</label><input id="{p}-phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="10-digit mobile" maxlength="10" required><p class="field-error" id="{p}-phone-error"></p></div>
  <div class="fld"><label for="{p}-email">Email</label><input id="{p}-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required><p class="field-error" id="{p}-email-error"></p></div>
  <div class="fld"><label for="{p}-interest">Interested in</label>{interest_select(p + "-interest")}<p class="field-error" id="{p}-interest-error"></p></div>
  <input type="hidden" name="project" value="{SHORT}"><input type="hidden" name="developer" value="{DEV}"><input type="hidden" name="manager_name" value=""><input type="hidden" name="manager_email" value=""><input type="hidden" name="source" value=""><input type="hidden" name="source_link" value="">
  <button class="btn btn-block" type="submit">{cta}</button>
  <p class="fine">By submitting you agree to be contacted about {NAME}. We never share your details.</p>
</form>
<p class="success-message" role="status"></p>"""


def modal():
    return f"""<div class="overlay" id="modalOverlay" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal"><button class="x" id="modalClose" aria-label="Close">&times;</button>
  <p class="ct" id="modalTitle">Get Price &amp; Brochure</p><p class="sub">Tell us where to send the details for {SHORT}.</p>
  {form("modal").replace('id="modal-form"', 'id="modalForm"')}
  </div></div>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer"><img id="lbImg" alt=""><p id="lbCap"></p></div>
<a class="to-top" id="toTop" href="#top" aria-label="Back to top">&uarr;</a>"""


def footer(depth_note=""):
    return f"""<footer class="foot">
  <div class="wrap fgrid">
    <div><a class="brand brand-f" href="/">{LOGO}<span class="brand-t"><b>{NAME}</b><small>Charholi, Pune</small></span></a>
    <p>European-inspired 2 and 3 BHK homes by {DEV} at Pathare Chowk, Charholi, Pune.</p></div>
    <div><p class="fh">Explore</p><ul><li><a href="/">Home</a></li><li><a href="/blog/">Guides</a></li><li><a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">Price list</a></li><li><a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">Floor plans</a></li><li><a href="/sitemap/">Site map</a></li></ul></div>
    <div><p class="fh">Contact</p><ul><li><a data-config-phone href="tel:+917250159172" data-open-modal data-intent="call">Call the sales team</a></li><li><a href="#contact" data-open-modal data-intent="whatsapp">Chat on WhatsApp</a></li><li><a href="/#contact">Send an enquiry</a></li></ul></div>
  </div>
  <div class="wrap legal"><p><b>RERA:</b> the registration number will be published here once confirmed by the developer. Verify any project on <a href="https://maharera.maharashtra.gov.in" rel="noopener" target="_blank">maharera.maharashtra.gov.in</a> before booking.</p>
  <p>Images are artist's impressions and are for representation only. Prices, specifications and offers are subject to change as per approvals. This is the marketing website of an authorised channel partner and not the developer's official site. &copy; <span id="year">2026</span> {NAME}.</p></div>
</footer>"""


def scripts(home=True):
    base = '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js" defer></script>'
    v = f"?v={VER}"
    if home:
        return base + "".join(f'<script src="/js/{f}.js{v}" defer></script>' for f in ("config", "form", "dropdown", "app", "extras"))
    return f'<script src="/js/config.js{v}" defer></script><script src="/js/blog.js{v}" defer></script>'


# ============================================================= HOME
def home():
    hero = "/images/gallery/amenity-podium-landscape.webp"
    pre = f'<link rel="preload" as="image" href="/images/gallery/amenity-podium-landscape-800.webp" imagesrcset="/images/gallery/amenity-podium-landscape-480.webp 480w, /images/gallery/amenity-podium-landscape-800.webp 800w, {hero} 1600w" imagesizes="100vw" fetchpriority="high">'
    title = f"{BRAND} | 2 & 3 BHK Flats in Pune"
    desc = "Gateway to Europe by Jhamtani Group, Charholi, Pune: 2 & 3 BHK flats, 566–1,098 sq ft carpet, 10 acres, 8 towers, 50+ amenities. Enquire for price."
    faq_ld = {"@type": "FAQPage", "@id": DOMAIN + "/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    proj = DOMAIN + "/#residence"
    amen = ["Swimming pool", "Clubhouse", "Mini theatre", "Sports courts", "Pet park", "Children's play area", "Senior zone", "Crèche", "Open theatre", "Gymnasium"]
    apts = [{"@type": "Apartment", "@id": DOMAIN + "/#apt-" + c["type"].split()[0].lower() + "-bhk", "name": f'{c["type"]} Apartment at {SHORT}', "numberOfBedrooms": int(c["type"][0]),
             "floorSize": {"@type": "QuantitativeValue", "minValue": int(c["sizes"][0].replace(",", "")), "maxValue": int(c["sizes"][-1].replace(",", "")), "unitCode": "FTK", "unitText": "sq ft (carpet area)"}} for c in CONFIGS]
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": SHORT, "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}},
        {"@type": ["WebPage", "RealEstateListing"], "@id": DOMAIN + "/#webpage", "url": DOMAIN + "/", "name": title, "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": proj},
         "primaryImageOfPage": {"@id": DOMAIN + "/#img-hero"}, "inLanguage": "en-IN", "datePosted": TODAY},
        {"@type": ["ApartmentComplex", "Residence"], "@id": proj, "name": SHORT, "alternateName": [NAME, "Gateway to Europe Pune", "Gateway to Europe Pathare Chowk"],
         "description": f"{NAME} by {DEV}: a European-inspired residential project on a 10-acre land parcel at Pathare Chowk, Charholi, Pune, with 8 residential towers, 2 and 3 BHK homes and 50+ lifestyle amenities.",
         "url": DOMAIN + "/", "image": [OG, DOMAIN + hero, DOMAIN + "/images/plans/master-plan-site-layout.webp"],
         "address": {"@type": "PostalAddress", "streetAddress": "Pathare Chowk, Charholi", "addressLocality": "Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
         "hasMap": MAPLINK, "containedInPlace": {"@type": "Place", "name": "Charholi, Pune"}, "tourBookingPage": DOMAIN + "/#contact",
         "keywords": "Gateway to Europe Charholi, Gateway to Europe Pune, flats in Charholi, 2 BHK Charholi, 3 BHK Charholi, Jhamtani Group Charholi, flats near Pride World City Pune",
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amen],
         "containsPlace": [{"@id": a["@id"]} for a in apts], "brand": {"@type": "Brand", "name": NAME}},
        *apts,
        {"@type": "ImageObject", "@id": DOMAIN + "/#img-hero", "contentUrl": DOMAIN + hero, "url": DOMAIN + hero, "caption": A("podium landscape (artist's impression)"), "width": 1600, "height": 842},
        {"@type": "ItemList", "name": f"{NAME} project pages", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g_["title"], "url": DOMAIN + guide_path(g_)} for i, g_ in enumerate([x for x in GUIDES if x["cat"] == "project"])]},
        crumbs([("Pune Real Estate", "/"), ("Charholi", "/"), (NAME, "/")]),
        faq_ld]}]
    h = head(title, desc, "/", ld, og_alt=A("European-inspired podium landscape (artist's impression)")).replace("@@PRELOAD@@", pre)

    cfg_cards = "".join(f"""<article class="cfg rv"><p class="cfg-t">{c["type"]}</p><p class="cfg-r">{c["range"]}<small>carpet area</small></p>
      <ul>{"".join(f'<li>{s} sq ft</li>' for s in c["sizes"])}</ul>
      <a class="btn btn-o" href="#contact" data-open-modal data-intent="enquire" data-plan="{c["type"]}">Get {c["type"]} price</a></article>""" for c in CONFIGS)

    tabs = '<div class="tabs" role="tablist" aria-label="Floor plan type"><button class="tab active" role="tab" aria-selected="true" data-filter="all">All</button><button class="tab" role="tab" aria-selected="false" data-filter="2">2 BHK</button><button class="tab" role="tab" aria-selected="false" data-filter="3">3 BHK</button><button class="tab" role="tab" aria-selected="false" data-filter="t">Tower floors</button></div>'
    plan_cards = "".join(f'<figure class="plan" data-cat="{cat}"><button class="plan-b" data-zoom="/images/plans/{f}.webp" data-alt="{E(A(cap), True)}" aria-label="Open {E(t, True)}">{img(f"/images/plans/{f}.webp", A(cap), sizes="(min-width:900px) 30vw, 80vw")}</button><figcaption>{t}</figcaption></figure>' for f, cat, t, cap in PLANS)

    gal = "".join(f'<button class="gi" data-zoom="{s}" data-alt="{E(A(d + " (artist\'s impression)"), True)}" aria-label="Open image: {E(d, True)}">{img(s, A(d + " (artist\'s impression)"), sizes="(min-width:900px) 25vw, 70vw")}<span>{E(d[0].upper() + d[1:])}</span></button>'
                  for s, d in [(f"/images/gallery/{f}.webp", d) for f, d in GALLERY])

    am = "".join(f'<div class="ag rv"><p class="ag-t">{t}</p><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul></div>' for t, items in AMENITY_GROUPS)
    club = "".join(f"<li><b>{l}</b><span>{t}</span></li>" for l, t in CLUB_LEVELS)
    conn = "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b in CONNECT)
    faq = "".join(f'<details class="faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    cards = "".join(gcard(g_, True) for g_ in GUIDES if g_["slug"] in ("gateway-to-europe-price-list", "gateway-to-europe-floor-plans", "charholi-connectivity-airport-ring-road-metro", "2-bhk-vs-3-bhk-in-charholi", "gateway-to-europe-amenities", "gateway-to-europe-rera-details"))

    body = f"""<body class="home">
{header()}
<main id="main">
<section class="hero" aria-labelledby="h1">
  {img(hero, A("podium landscape with lawns, a pool deck and towers (artist's impression)"), "hero-img", "100vw", eager=True)}
  <div class="hero-shade"></div>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="badge">Newly launched &middot; Charholi, Pune</p>
      <h1 id="h1">{BRAND}</h1>
      <p class="lead">European-inspired 2 &amp; 3 BHK homes by {DEV}, near Pride World City at Pathare Chowk.</p>
      <ul class="chips"><li>10 acres</li><li>8 towers</li><li>50+ amenities</li><li>566–1,098 sq ft carpet</li></ul>
      <p class="hero-btns"><a class="btn" href="#contact" data-open-modal data-intent="enquire">Get Price &amp; Brochure</a><a class="btn btn-ghost" href="#plans">View floor plans</a></p>
    </div>
    <div class="hero-form card"><p class="ct">Get price &amp; brochure</p>{form("hero")}</div>
  </div>
</section>

<section class="strip" aria-label="Project facts"><div class="wrap strip-in"><p><b>Developer</b> {DEV}</p><p><b>Location</b> Pathare Chowk, Charholi, Pune</p><p><b>Homes</b> 2 &amp; 3 BHK</p><p><b>Status</b> Newly launched</p></div></section>

<section class="sec" id="overview" aria-labelledby="h-over"><div class="wrap">
  <p class="eyebrow">Europe finds a new gateway</p><h2 id="h-over" class="rv">A European-inspired community in Charholi</h2>
  <p class="intro rv">{NAME} brings the spirit of Europe's gardens, windmills, bridges and meandering paths to Charholi, reimagined as a contemporary, inclusive green space. The 10-acre land parcel holds 8 residential towers, 2.6 acres of green space and more than 15,000 sq ft of enclosed amenities.</p>
  <div class="facts">
    <div class="fact rv"><b data-count>10</b><span>acre land parcel</span></div>
    <div class="fact rv"><b data-count>8</b><span>residential towers</span></div>
    <div class="fact rv"><b data-count>2.6</b><span>acres of green space</span></div>
    <div class="fact rv"><b>15,000+</b><span>sq ft enclosed amenities</span></div>
    <div class="fact rv"><b data-count>50+</b><span>lifestyle amenities</span></div>
  </div>
  <div class="two">
    <figure class="mp">{img("/images/plans/master-plan-site-layout.webp", A("master plan showing Towers A to H, the podium and amenity zones"), sizes="(min-width:900px) 50vw, 100vw")}<figcaption>Master plan. Artistic rendition.</figcaption></figure>
    <div class="txt"><p>Towers A to D and E to H face each other across a landscaped podium with a central plaza, a clubhouse and sunken courtyards that bring natural light into the underground parking. The master plan marks a pool zone and commercial zones along the edges.</p>
    <p>Read the full story in the <a href="/blog/gateway-to-europe/gateway-to-europe-pune-overview/">project overview</a>, or check <a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA details</a> before you book.</p></div>
  </div>
</div></section>

<section class="sec alt" id="homes" aria-labelledby="h-homes"><div class="wrap">
  <p class="eyebrow">Configurations</p><h2 id="h-homes">2 &amp; 3 BHK homes in Charholi</h2>
  <p class="intro">Five layouts from 566 to 1,098 sq ft carpet area. The current price list and launch offers are shared on enquiry.</p>
  <div class="cfgs">{cfg_cards}</div>
  <p class="note">Areas are carpet areas as per the developer's brochure. Prices and offers change with availability: <a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">see how the price list works</a>.</p>
</div></section>

<section class="sec" id="plans" aria-labelledby="h-plans"><div class="wrap">
  <p class="eyebrow">Floor plans</p><h2 id="h-plans">Floor plans of {NAME}</h2>
  <p class="intro">Tap a plan to enlarge it. Filter by home type or see the typical tower floors.</p>
  {tabs}<div class="plans">{plan_cards}</div>
  <p class="note">Floor plans are indicative and subject to approvals. More detail on the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans page</a>.</p>
</div></section>

<section class="sec alt" id="gallery" aria-labelledby="h-gal"><div class="wrap">
  <p class="eyebrow">Gallery</p><h2 id="h-gal">Life at {NAME}</h2>
  <p class="intro">Bridges, plazas, courts and gardens. All images are artist's impressions.</p>
  <div class="gal">{gal}</div>
</div></section>

<section class="sec" id="amenities" aria-labelledby="h-am"><div class="wrap">
  <p class="eyebrow">Amenities</p><h2 id="h-am">50+ amenities for every age</h2>
  <div class="ags">{am}</div>
  <div class="club rv"><p class="club-t">The Club: four levels of indoor amenities</p><ul>{club}</ul></div>
  <p class="note">See every amenity on the <a href="/blog/gateway-to-europe/gateway-to-europe-amenities/">amenities page</a>.</p>
</div></section>

<section class="sec alt" id="location" aria-labelledby="h-loc"><div class="wrap">
  <p class="eyebrow">Location</p><h2 id="h-loc">Pathare Chowk, Charholi: connected to Pune</h2>
  <p class="intro">Near Pride World City, with the proposed Pune Ring Road close by. Times are approximate, from the developer's brochure, and vary with traffic.</p>
  <div class="two loc">
    <div><div class="map" id="mapWrap" data-src="https://www.google.com/maps?q={MAPQ}&amp;output=embed"><button class="btn btn-o" id="loadMap" type="button">Load map</button></div>
    <p class="note"><a href="{MAPLINK}" rel="noopener" target="_blank">Open in Google Maps</a></p></div>
    <ul class="conn">{conn}</ul>
  </div>
  <figure class="mp wide">{img("/images/plans/neighbourhood-map-schools-hospitals.webp", A("neighbourhood map showing schools, hospitals and retail near Pathare Chowk, Charholi"), sizes="(min-width:900px) 80vw, 100vw")}<figcaption>Neighbourhood map from the developer's brochure. Representative only.</figcaption></figure>
  <p class="note">*Upcoming and proposed infrastructure is subject to official updates. Read: <a href="/blog/locality/charholi-connectivity-airport-ring-road-metro/">Charholi connectivity</a>, <a href="/blog/locality/schools-and-colleges-near-charholi/">schools and colleges</a>, <a href="/blog/locality/hospitals-and-shopping-near-charholi/">hospitals and shopping</a>.</p>
</div></section>

<section class="sec" id="developer" aria-labelledby="h-dev"><div class="wrap two">
  <div><p class="eyebrow">Developer and RERA</p><h2 id="h-dev">Developed by {DEV}</h2>
  <p>{NAME} is developed by {DEV}. The project's RERA registration number will be published here once the developer confirms it. Please ask the sales team for the registration number in writing and verify it on the MahaRERA website before paying any booking amount.</p>
  <p><a class="btn btn-o" href="https://maharera.maharashtra.gov.in" rel="noopener" target="_blank">Verify on MahaRERA</a> <a class="btn btn-link" href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">How to verify</a></p></div>
  <aside class="card note-card"><p class="ct">Before you book</p><ul><li>Ask for the RERA number and check it online.</li><li>Get the cost sheet in writing.</li><li>Read the draft agreement fully.</li></ul></aside>
</div></section>

<section class="sec alt" id="guides" aria-labelledby="h-g"><div class="wrap">
  <p class="eyebrow">Guides</p><h2 id="h-g">Plan your purchase</h2>
  <div class="gcards snap">{cards}</div>
  <p class="center"><a class="btn btn-o" href="/blog/">Explore all guides</a></p>
</div></section>

<section class="sec" id="faq" aria-labelledby="h-faq"><div class="wrap narrow">
  <p class="eyebrow">FAQ</p><h2 id="h-faq">Questions about {NAME}</h2>{faq}
</div></section>

<section class="sec cta" id="contact" aria-labelledby="h-c"><div class="wrap two">
  <div><h2 id="h-c">Get the price list and brochure</h2><p>Share your details and the sales team will send the current cost sheet and offers for {NAME}, Charholi.</p>
  <p class="hero-btns"><a class="btn" href="#contact" data-open-modal data-intent="whatsapp">Chat on WhatsApp</a><a class="btn btn-ghost" href="tel:+917250159172" data-config-phone data-open-modal data-intent="call">Call now</a></p></div>
  <div class="card">{form("contact")}</div>
</div></section>
</main>
{footer()}
<div class="mbar"><a href="tel:+917250159172" data-config-phone data-open-modal data-intent="call">Call</a><a href="#contact" data-open-modal data-intent="whatsapp">WhatsApp</a><a class="on" href="#contact" data-open-modal data-intent="enquire">Enquire</a></div>
{modal()}
{scripts(True)}
</body></html>"""
    # intent=call links in footer/ctas must not duplicate hrefs weirdly; fine.
    w("index.html", h + body)


# ============================================================= GUIDES
def guide_path(g_):
    return f"/blog/{CATS[g_['cat']][0]}/{g_['slug']}/"


GUIDE_IMG = {
    "gateway-to-europe-price-list": "/images/plans/master-plan-site-layout.webp",
    "gateway-to-europe-floor-plans": "/images/plans/floor-plan-tower-a-c.webp",
    "gateway-to-europe-rera-details": "/images/gallery/clubhouse-exterior.webp",
    "gateway-to-europe-amenities": "/images/gallery/amenity-open-theatre.webp",
    "gateway-to-europe-pune-overview": "/images/gallery/amenity-podium-landscape.webp",
    "living-in-charholi-pune": "/images/gallery/amenity-bridge-play-area.webp",
    "charholi-connectivity-airport-ring-road-metro": "/images/plans/location-connectivity-map-charholi.webp",
    "schools-and-colleges-near-charholi": "/images/plans/neighbourhood-map-schools-hospitals.webp",
    "hospitals-and-shopping-near-charholi": "/images/plans/neighbourhood-map-schools-hospitals.webp",
    "2-bhk-vs-3-bhk-in-charholi": "/images/plans/floor-plan-3bhk-1003-sqft.webp",
    "how-to-read-a-flat-cost-sheet": "/images/gallery/amenity-seating-area-pergola.webp",
}
GUIDE_ALT = {
    "gateway-to-europe-price-list": "master plan of the project",
    "gateway-to-europe-floor-plans": "typical floor plan of Towers A and C",
    "gateway-to-europe-rera-details": "The Club, the European-style clubhouse (artist's impression)",
    "gateway-to-europe-amenities": "open theatre (artist's impression)",
    "gateway-to-europe-pune-overview": "podium landscape (artist's impression)",
    "living-in-charholi-pune": "bridge and play area (artist's impression)",
    "charholi-connectivity-airport-ring-road-metro": "connectivity map of Charholi, Pune",
    "schools-and-colleges-near-charholi": "neighbourhood map with schools and colleges",
    "hospitals-and-shopping-near-charholi": "neighbourhood map with hospitals and retail",
    "2-bhk-vs-3-bhk-in-charholi": "3 BHK 1,003 sq ft floor plan",
    "how-to-read-a-flat-cost-sheet": "pergola seating area (artist's impression)",
}
CAT_LABEL = {"project": "Project", "locality": "Locality", "buying": "Buying guide"}


def gcard(g_, home=False):
    im = GUIDE_IMG[g_["slug"]]
    return (f'<article class="gcard" data-title="{E(g_["title"], True)}" data-cat="{g_["cat"]}"><a href="{guide_path(g_)}">'
            f'{img(im, A(GUIDE_ALT[g_["slug"]]), sizes="(min-width:900px) 30vw, 80vw")}<span class="tag">{CAT_LABEL[g_["cat"]]}</span>'
            f'<span class="gt">{E(g_["title"])}</span><span class="gd">{E(g_["desc"])}</span></a></article>')


def body_plans():
    fig = "".join(f'<figure class="gfig"><a href="/images/plans/{f}.webp" target="_blank" rel="noopener">{img(f"/images/plans/{f}.webp", A(cap), sizes="(min-width:900px) 45vw, 90vw")}</a><figcaption>{E(t)}</figcaption></figure>' for f, cat, t, cap in PLANS)
    return f"""
<h2 id="units">Unit floor plans</h2>
<p>Gateway to Europe has five unit layouts. The two 2 BHK plans measure 566 sq ft and 715 sq ft carpet area, and the three 3 BHK plans measure 892 sq ft, 1,003 sq ft and 1,098 sq ft. Tap any drawing to open it full size.</p>
<div class="gfigs">{fig}</div>
<h2 id="features">Features noted by the developer</h2>
<ul>
<li>Minimum corridor area, so more of the carpet area is usable living space.</li>
<li>Two-sided open layouts in the larger 3 BHK plans, for light and cross-ventilation.</li>
<li>A parallel kitchen and an L-shaped living and dining area in the larger 3 BHK plans.</li>
<li>A walk-in wardrobe, and two bedrooms longer than 13 ft in the larger 3 BHK plans.</li>
<li>An L-shaped kitchen platform and an extra wardrobe niche in the 566 sq ft 2 BHK.</li>
</ul>
<h2 id="towers">Tower floor plans</h2>
<p>The project has eight towers, A to H. The brochure provides three typical floor plans: one for Towers A and C, one for Towers B and D, and one for Towers E, F, G and H. The tower plans show how the units are arranged around the cores and which homes get which orientation.</p>
<h2 id="look">What to look for in a plan</h2>
<ol>
<li>Count the walls of each room that touch the outside, because that decides light and air.</li>
<li>Check that a double bed and wardrobe fit in each bedroom with space to walk.</li>
<li>Look at where the kitchen sits relative to the entrance and the living room.</li>
<li>Check the balcony and dry-yard access.</li>
<li>Ask which tower and floor the plan applies to, because the same size can sit at different orientations.</li>
</ol>
<p>Floor plans are indicative and subject to approvals. Compare sizes in <a href="/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a>.</p>
""" + CTA


def body_amen():
    grp = "".join(f'<h3>{t}</h3><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>' for t, items in AMENITY_GROUPS)
    club = "".join(f"<tr><td>{l}</td><td>{t}</td></tr>" for l, t in CLUB_LEVELS)
    return f"""
<h2 id="overview">Amenities at a glance</h2>
<p>Gateway to Europe lists more than 50 lifestyle amenities, over 15,000 sq ft of enclosed amenity space and 2.6 acres of green space. The design draws on Europe's gardens, bridges, plazas and meandering paths. The brochure says the spaces are planned for every generation, so there are features for children, adults and seniors.</p>
{img("/images/gallery/amenity-bridge-play-area.webp", A("bridge and play area (artist's impression)"), "gimg", "(min-width:900px) 700px, 100vw")}
<h2 id="outdoors">Outdoor and podium amenities</h2>
{grp}
<h2 id="club">The Club: four levels</h2>
<p>The clubhouse, called The Club, spreads over four levels. This is what each level lists in the brochure.</p>
<table class="tbl"><thead><tr><th>Level</th><th>What is on it</th></tr></thead><tbody>{club}</tbody></table>
{img("/images/gallery/clubhouse-exterior.webp", A("The Club, the European-style clubhouse (artist's impression)"), "gimg", "(min-width:900px) 700px, 100vw")}
<h2 id="ask">Questions to ask before you book</h2>
<ul>
<li>Which amenities will be ready when the first towers are handed over?</li>
<li>Is use of the clubhouse included in the maintenance, or is there a membership fee?</li>
<li>Who will run and maintain the pool, gym and theatre, and what are the opening hours?</li>
<li>How many homes will share the amenities across the eight towers?</li>
</ul>
<p>All images are artist's impressions. Also see the <a href="/blog/gateway-to-europe/gateway-to-europe-pune-overview/">project overview</a>.</p>
""" + CTA


def body_over():
    rows = [("Project", SHORT), ("Developer", DEV), ("Location", "Pathare Chowk, Charholi, Pune (near Pride World City)"), ("Land parcel", "10 acres"), ("Towers", "8 residential towers (A to H)"),
            ("Green space", "2.6 acres"), ("Enclosed amenities", "15,000+ sq ft; 50+ lifestyle amenities"), ("Homes", "2 BHK (566, 715 sq ft) and 3 BHK (892, 1,003, 1,098 sq ft) carpet area"), ("Status", "Newly launched"), ("RERA", "To be published once confirmed by the developer")]
    t = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows)
    return f"""
<h2 id="snapshot">Project snapshot</h2>
<table class="tbl kv"><tbody>{t}</tbody></table>
<h2 id="idea">The European idea</h2>
<p>The developer describes Gateway to Europe as a European-inspired lifestyle community coming to Charholi, a landscape that borrows the spirit of Europe's gardens, windmills, bridges and meandering paths and reimagines them as a contemporary, inclusive green space. In the renders you will see canal-house inspired facades, a windmill motif on the play area, bridges over play surfaces, chess plazas and fountains.</p>
{img("/images/gallery/amenity-podium-landscape.webp", A("podium landscape with lawns and a pool deck (artist's impression)"), "gimg", "(min-width:900px) 700px, 100vw")}
<h2 id="plan">How the site is organised</h2>
<p>Eight towers, A to H, sit around a landscaped podium. A central plaza and clubhouse separate the two rows of towers. The master plan also marks a pool zone and commercial zones. The brochure adds that sunken courtyards let natural light into the underground parking.</p>
{img("/images/plans/master-plan-greyscale.webp", A("site layout showing the pool zone, club zones and commercial zones"), "gimg", "(min-width:900px) 700px, 100vw")}
<h2 id="loc">Location in short</h2>
<p>The project is at Pathare Chowk in Charholi, near Pride World City, close to the proposed Pune Ring Road. The brochure lists the airport at about 12 km and several IT hubs within roughly 25 to 50 minutes. Read the <a href="/blog/locality/charholi-connectivity-airport-ring-road-metro/">connectivity guide</a> for each figure.</p>
<h2 id="next">Where to go next</h2>
<ul>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">Price list and how the cost sheet works</a></li>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">Floor plans for 2 and 3 BHK</a></li>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA details and how to verify</a></li>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-amenities/">Amenities and the clubhouse</a></li>
</ul>
""" + CTA


def guide_page(g_):
    body = g_["body"]
    body = {"@@PLANS@@": body_plans, "@@AMENITIES@@": body_amen, "@@OVERVIEW@@": body_over}.get(body, lambda: body)()
    body = body.replace("@@CONNECT@@", "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in CONNECT))
    path = guide_path(g_)
    cat_slug, cat_name, _ = CATS[g_["cat"]]
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads)
    tk = "".join(f"<li>{E(x)}</li>" for x in g_["takeaways"])
    rel = [x for x in GUIDES if x["slug"] != g_["slug"]]
    same = [x for x in rel if x["cat"] == g_["cat"]]
    rel = (same + [x for x in rel if x["cat"] != g_["cat"]])[:3]
    relh = "".join(gcard(x) for x in rel)
    im = GUIDE_IMG[g_["slug"]]
    title = g_["title"]
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "BlogPosting", "@id": DOMAIN + path + "#article", "headline": title[:110], "description": g_["desc"], "image": DOMAIN + im, "datePublished": TODAY, "dateModified": TODAY,
         "inLanguage": "en-IN", "mainEntityOfPage": DOMAIN + path, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "about": {"@id": DOMAIN + "/#residence"}, "isPartOf": {"@id": DOMAIN + "/#website"}},
        crumbs([("Home", "/"), ("Guides", "/blog/"), (cat_name, f"/blog/{cat_slug}/"), (title, path)])]}]
    # title <= 60: guide titles are already short; brand is in the H1
    h1 = title if "Gateway to Europe" in title or "Charholi" in title else None
    h1html = f'<span class="h1-brand">{NAME} &middot; Charholi</span>{E(title)}' if h1 is None else E(title)
    if "Charholi" not in title and "Gateway to Europe" not in title:
        pass
    ttl = title if len(title) <= 60 else title[:57] + "…"
    h = head(ttl, g_["desc"], path, ld, og_image=OG, type_="article").replace("@@PRELOAD@@", "")
    page = f"""<body class="blog">
{header("Guides")}
<div class="rp-wrap"><div id="rp"></div></div>
<main id="main"><div class="wrap post">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> &rsaquo; <a href="/blog/">Guides</a> &rsaquo; <a href="/blog/{cat_slug}/">{cat_name}</a></nav>
  <article>
  <p class="tag">{CAT_LABEL[g_["cat"]]}</p>
  <h1>{h1html}</h1>
  <p class="meta">Updated {TODAY} &middot; {NAME} by {DEV} &middot; <button class="link" data-copy type="button">Copy link</button></p>
  {img(im, A(GUIDE_ALT[g_["slug"]]), "post-hero", "(min-width:900px) 800px, 100vw", eager=True)}
  <aside class="takeaways"><p class="ct">Key takeaways</p><ul>{tk}</ul></aside>
  <details class="toc"><summary>In this guide</summary><ol>{toc}</ol></details>
  <div class="post-body">{body}</div>
  </article>
  <section class="related" aria-labelledby="rel"><h2 id="rel" class="rel-h">Related guides</h2><div class="gcards">{relh}</div></section>
</div></main>
{footer()}
<div class="toast" id="toast" role="status"></div><a class="to-top" id="toTop" href="#top" aria-label="Back to top">&uarr;</a>
{scripts(False)}
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def listing(path, title, desc, h1, intro, items, cat_filter=False, crumb_name="Guides", parent=None):
    ld = [{"@context": "https://schema.org", "@graph": [org(), {"@type": "CollectionPage", "@id": DOMAIN + path + "#page", "url": DOMAIN + path, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": DOMAIN + "/#website"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": DOMAIN + guide_path(x), "name": x["title"]} for i, x in enumerate(items)]}},
          crumbs([("Home", "/")] + ([("Guides", "/blog/")] if parent else []) + [(crumb_name, path)])]}]
    chips = ""
    if cat_filter:
        chips = '<div class="chips2" role="group" aria-label="Filter guides"><button class="on" data-cat="all" type="button">All</button><button data-cat="project" type="button">Project pages</button><button data-cat="locality" type="button">Locality</button><button data-cat="buying" type="button">Buying guides</button></div>'
    search = '<div class="search"><label class="sr" for="q">Search guides</label><input id="q" type="search" placeholder="Search guides" autocomplete="off"><p class="count" aria-live="polite"></p></div>' if cat_filter else ""
    h = head(title, desc, path, ld).replace("@@PRELOAD@@", "")
    crumbs_html = '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>' + (' &rsaquo; <a href="/blog/">Guides</a>' if parent else "") + f' &rsaquo; {crumb_name}</nav>'
    page = f"""<body class="blog">
{header("Guides")}
<div class="rp-wrap"><div id="rp"></div></div>
<main id="main"><div class="wrap post">
  {crumbs_html}
  <h1>{h1}</h1><p class="intro">{intro}</p>
  {search}{chips}
  <div class="gcards grid">{"".join(gcard(x) for x in items)}</div>
  <p class="empty">No guides match your search.</p>
</div></main>
{footer()}
<div class="toast" id="toast" role="status"></div><a class="to-top" id="toTop" href="#top" aria-label="Back to top">&uarr;</a>
{scripts(False)}
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def sitemap_html():
    path = "/sitemap/"
    sec = "".join(f'<h2>{CATS[c][1]}</h2><ul>' + "".join(f'<li><a href="{guide_path(x)}">{E(x["title"])}</a></li>' for x in GUIDES if x["cat"] == c) + "</ul>" for c in CATS)
    ld = [{"@context": "https://schema.org", "@graph": [org(), crumbs([("Home", "/"), ("Site map", path)])]}]
    h = head(f"Site Map | {NAME} Charholi", f"All pages of the {NAME} Charholi website: home, price list, floor plans, RERA details, amenities and locality guides.", path, ld, robots="noindex, follow").replace("@@PRELOAD@@", "")
    page = f"""<body class="blog">
{header()}
<div class="rp-wrap"><div id="rp"></div></div>
<main id="main"><div class="wrap post"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> &rsaquo; Site map</nav>
<h1>Site map: {BRAND}</h1><p class="intro">Every page on this website, in one place.</p>
<h2>Main pages</h2><ul><li><a href="/">{BRAND}, home</a></li><li><a href="/blog/">All guides</a></li><li><a href="/blog/gateway-to-europe/">Project pages</a></li><li><a href="/blog/locality/">Locality guides</a></li><li><a href="/blog/buying-guides/">Buying guides</a></li></ul>
{sec}</div></main>
{footer()}
<a class="to-top" id="toTop" href="#top" aria-label="Back to top">&uarr;</a>
{scripts(False)}
</body></html>"""
    w("sitemap/index.html", h + page)


def utility_pages():
    ld = [{"@context": "https://schema.org", "@graph": [org()]}]
    h = head(f"Thank You | {NAME} Charholi", "Thank you for your enquiry about Gateway to Europe, Charholi.", "/thank-you/", ld, robots="noindex, nofollow").replace("@@PRELOAD@@", "")
    w("thank-you/index.html", h + f"""<body class="blog">{header()}<div class="rp-wrap"><div id="rp"></div></div><main id="main"><div class="wrap post center">
<h1>Thank you</h1><p class="intro">We have received your enquiry for {SHORT}. The sales team will contact you shortly with the price list and brochure.</p>
<p><a class="btn" href="/">Back to the home page</a> <a class="btn btn-o" href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">See floor plans</a></p></div></main>{footer()}{scripts(False)}</body></html>""")
    h = head(f"Page Not Found | {NAME} Charholi", "The page you are looking for could not be found.", "/404.html", ld, robots="noindex, follow").replace("@@PRELOAD@@", "")
    w("404.html", h + f"""<body class="blog">{header()}<div class="rp-wrap"><div id="rp"></div></div><main id="main"><div class="wrap post center">
<h1>Page not found</h1><p class="intro">This page does not exist or has moved.</p><p><a class="btn" href="/">Go to {BRAND}</a> <a class="btn btn-o" href="/blog/">Browse guides</a></p></div></main>{footer()}{scripts(False)}</body></html>""")


def static_files():
    urls = ["/", "/blog/"] + [f"/blog/{CATS[c][0]}/" for c in CATS] + [guide_path(x) for x in GUIDES]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    w("sitemap.xml", xml)
    w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    w("manifest.webmanifest", json.dumps({"name": SHORT, "short_name": NAME, "start_url": "/", "display": "standalone", "background_color": "#fbf8ec", "theme_color": "#a34f3c", "icons": [{"src": "/images/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2))
    ht = open(os.path.join(ROOT, "scripts", "htaccess.tpl")).read().replace("@@HOST@@", "gatewaytoeurope.com")
    w(".htaccess", ht)
    return len(urls)


if __name__ == "__main__":
    home()
    for g_ in GUIDES:
        guide_page(g_)
    listing("/blog/", f"{NAME} Guides | Charholi, Pune", f"Guides for {NAME}, Charholi: price list, floor plans, RERA, amenities, connectivity, schools, hospitals and buying advice.", f"{NAME} Charholi guides", "Project pages, locality guides and buying advice for homes at Pathare Chowk, Charholi, Pune.", GUIDES, cat_filter=True)
    for c, (slug, name, d) in CATS.items():
        items = [x for x in GUIDES if x["cat"] == c]
        listing(f"/blog/{slug}/", f"{name} | {NAME} Charholi", d[:160], f"{name}: {BRAND}", d, items, crumb_name=name, parent=True)
    sitemap_html()
    utility_pages()
    n = static_files()
    print("built; sitemap urls:", n)
