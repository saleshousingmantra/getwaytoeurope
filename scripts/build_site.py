# -*- coding: utf-8 -*-
"""Builds every page of getwaytoeurope.com from scripts/content.py, using the United Athila layout and styles.
Run:  python3 scripts/build_site.py"""
import json, os, re, html
from PIL import Image
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
OG = DOMAIN + "/images/og-image.jpg"
SPRITE = open(os.path.join(ROOT, "scripts", "sprite.html"), encoding="utf8").read()
PHONE = "7264011256"
TEL = "tel:+91" + PHONE


def slim(text):
    """Drop unused sprite icons and indentation (HTML here has no <pre> or <textarea>)."""
    used = set(re.findall(r'href="#(i-[a-z0-9-]+)"', text))
    def keep(m):
        return m.group(0) if m.group(1) in used else ""
    text = re.sub(r'<symbol id="(i-[a-z0-9-]+)".*?</symbol>\s*', keep, text, flags=re.S)
    text = re.sub(r"\n[ \t]+", "\n", text)
    return re.sub(r"\n{2,}", "\n", text)


def w(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(slim(text) if path.endswith(".html") else text)


_dim = {}
def dims(src):
    if src not in _dim:
        _dim[src] = Image.open(os.path.join(ROOT, src.lstrip("/"))).size
    return _dim[src]


def img(src, alt, cls="", sizes="100vw", eager=False, extra=""):
    base = src[:-5]
    fw, h = dims(src)
    ss = [f"{base}-{v}.webp {v}w" for v in (480, 800) if v < fw and os.path.exists(os.path.join(ROOT, f"{base}-{v}.webp".lstrip("/")))]
    ss.append(f"{src} {fw}w")
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" srcset="{", ".join(ss)}" sizes="{sizes}" width="{fw}" height="{h}" alt="{E(alt, True)}" {load} {extra}>'.replace("  ", " ")


def A(desc):
    return f"{SHORT}: {desc}"


def ic(n, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'


EMBLEM = ('<svg class="emblem" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="15" fill="#0d4a42"/>'
          '<path d="M14 51V33h5v-6h5v-6h4v-6h8v6h4v6h5v6h5v18z" fill="#f2b632"/><rect x="28" y="37" width="8" height="14" rx="4" fill="#0d4a42"/>'
          '<rect x="19" y="38" width="4" height="6" fill="#0d4a42"/><rect x="41" y="38" width="4" height="6" fill="#0d4a42"/></svg>')


def emblem(cls):
    return EMBLEM.replace('class="emblem"', f'class="{cls}"')


def brand(cls="brand", href="/"):
    return f'<a href="{href}" class="{cls}" aria-label="{NAME} Charholi home">{EMBLEM}<span class="bt"><small>Gateway to</small><b>Europe</b></span></a>'


# ------------------------------------------------------------------ head
def head(title, desc, path, jsonld, robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", og_image=OG, type_="website", blog=False, preload=""):
    url = DOMAIN + path
    og_alt = f"{SHORT}: European-inspired homes by {DEV}"
    assert len(title) <= 60, (len(title), title)
    assert len(desc) <= 160, (len(desc), desc)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False, separators=(",", ":"))}</script>' for j in jsonld)
    cssfile = "blog" if blog else "style"
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, True)}">
<meta name="author" content="{DEV}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0d4a42">
<meta name="format-detection" content="telephone=yes">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Charholi, Pune, Maharashtra">
<meta property="og:type" content="{type_}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{NAME}">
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
{preload}<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/montserrat-variable.woff2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/inter-variable.woff2">
<link rel="stylesheet" href="/css/{cssfile}.css?v={VER}">
<script>document.documentElement.classList.add("js");</script>
{ld}
</head>
"""


ORG_ID = DOMAIN + "/#organization"
def org():
    return {"@type": ["RealEstateAgent", "Organization"], "@id": ORG_ID, "name": f"{NAME} by {DEV}", "alternateName": ["Getway to Europe by Jhamtani Group"], "url": DOMAIN + "/",
            "logo": DOMAIN + "/images/icon-512.png", "image": OG, "priceRange": "₹61 Lakh - ₹1.17 Cr",
            "address": {"@type": "PostalAddress", "streetAddress": "Pathare Chowk, Charholi", "addressLocality": "Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "areaServed": {"@type": "City", "name": "Pune"},
            "contactPoint": [{"@type": "ContactPoint", "url": DOMAIN + "/#contact", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Marathi"]}]}


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(items)]}


# ------------------------------------------------------------------ shared blocks
def header(blog=False):
    if blog:
        items = [("Home", "/"), ("Guides", "/blog/"), ("Pricing", "/#configurations"), ("Floor Plans", "/#floor-plans"), ("Location", "/#location"), ("Contact", "/#contact")]
    else:
        items = [("Overview", "#overview"), ("Pricing", "#configurations"), ("Gallery", "#gallery"), ("Floor Plans", "#floor-plans"), ("Amenities", "#amenities"), ("Location", "#location"), ("Guides", "/blog/"), ("Contact", "#contact")]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{h}"{cur if (blog and n == "Guides") else ""}>{n}</a></li>' for n, h in items)
    return f"""{SPRITE if blog else ""}<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header nav" id="top">
  <div class="container header-inner">
    {brand("brand", "/" if blog else "#top")}
    <nav class="main-nav" id="mainNav" aria-label="Primary"><ul>{lis}</ul></nav>
    <a href="{TEL}" data-config-phone data-open-modal data-intent="call" class="call-btn" aria-label="Call now">{ic("phone")}<span>Call Now</span></a>
    <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false" aria-controls="mainNav"><span></span><span></span><span></span></button>
  </div>
</header>"""


def interest_select(sid):
    opts = '<option value="">Select type</option>' + "".join(f'<option value="{c["type"]}" data-sub="{c["sub"]}">{c["type"]}</option>' for c in CONFIGS) + '<option value="Not sure yet" data-sub="We will help you choose">Not sure yet</option>'
    return f'<select id="{sid}" name="interest" required>{opts}</select>'


def form(p, form_id, button, title=None, consent="By submitting you agree to be contacted."):
    t = f'<p class="ct" id="{p}FormTitle">{title}</p>' if title else ""
    meta = (f'<div class="form-meta"><span>{ic("building")}<span><small>Project</small><b data-config-text="PROJECT_NAME">{SHORT}</b></span></span>'
            f'<span>{ic("user")}<span><small>Relationship Manager</small><b data-config-text="DEFAULT_MANAGER_NAME">Manik Monga</b></span></span></div>')
    fields = ""
    for nm, lab, extra in (("name", "Full name", 'type="text" autocomplete="name" required minlength="3" placeholder="Your full name"'),
                           ("phone", "Mobile number", 'type="tel" inputmode="numeric" autocomplete="tel" required maxlength="10" placeholder="10-digit mobile"'),
                           ("email", "Email", 'type="email" autocomplete="email" required placeholder="you@mail.com"')):
        fields += f'<div class="field"><label for="{p}-{nm}">{lab}</label><input id="{p}-{nm}" name="{nm}" {extra}><span class="field-error" id="{p}-{nm}-error" aria-live="polite"></span></div>'
    fields += f'<div class="field"><label for="{p}-interest">Interested in</label>{interest_select(p + "-interest")}<span class="field-error" id="{p}-interest-error" aria-live="polite"></span></div>'
    return (f'<form class="lead-form" id="{form_id}" novalidate>{t}{meta}<div class="field-grid">{fields}</div>'
            '<input type="hidden" name="project"><input type="hidden" name="developer"><input type="hidden" name="manager_name"><input type="hidden" name="manager_email">'
            '<input type="hidden" name="source"><input type="hidden" name="source_link">'
            f'<button type="submit" class="btn btn-gold btn-block">{button}{ic("arrow")}</button><p class="consent">{consent}</p></form>'
            '<div class="success-message" role="status"><strong>Thank you!</strong> Our sales team will call you shortly.</div>')


def footer(blog=False):
    nav = [("Home", "/"), ("Guides", "/blog/"), ("Site map", "/sitemap/"), ("Pricing", "/#configurations"), ("Floor Plans", "/#floor-plans"), ("Location", "/#location"), ("Contact", "/#contact")]
    links = "".join(f'<a href="{h}">{n}</a>' for n, h in nav)
    cta = ""
    if not blog:
        cta = f'''<div class="footer-cta"><a href="{TEL}" data-config-phone data-open-modal data-intent="call" class="btn btn-gold btn-sm">{ic("phone")}Call Now</a>
<button type="button" class="btn btn-outline-light btn-sm" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button>
<button type="button" class="btn btn-outline-light btn-sm" data-open-modal>{ic("file")}Brochure</button></div>'''
    disc = ("Images are artist's impressions and are for representation only. Plans, specifications, amenities and prices are indicative and subject to change as per approvals. "
            "Map links, distances and travel times are approximate. This is the marketing website of an authorised channel partner and not the developer's official site." if not blog else
            "Information in these guides is indicative and for general guidance only. Plans, specifications, amenities and prices are subject to change as per approvals. Map links and distances are approximate.")
    return f"""<footer class="site-footer"><div class="container footer-inner">
{brand("footer-brand")}
<p class="footer-tag">by {DEV}</p>
<p class="footer-loc">{ic("pin")}Pathare Chowk, Charholi, Pune</p>
<span class="footer-rule" aria-hidden="true"></span>
<nav class="footer-links" aria-label="Footer">{links}</nav>
{cta}
<a class="footer-rera txt" href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener"><span><small>{ic("shield")}MahaRERA Reg. No.</small><strong>To be published once confirmed</strong><small class="rera-site">maharera.maharashtra.gov.in</small></span></a>
<p class="disclaimer"><strong>Disclaimer:</strong> {disc}</p>
<p class="copy">&copy; <span id="year">2026</span> {NAME}. All rights reserved.</p>
</div></footer>"""


def modal_block():
    return f"""<nav class="mobile-bar" aria-label="Quick actions">
  <a href="{TEL}" data-config-phone data-open-modal data-intent="call">{ic("phone")}Call</a>
  <button type="button" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button>
  <button type="button" class="primary" data-open-modal>{ic("edit")}Enquire</button>
</nav>
<button type="button" class="float-wa" data-open-modal data-intent="whatsapp" aria-label="Chat on WhatsApp">{ic("whatsapp")}</button>
<button class="to-top" id="toTop" aria-label="Back to top">{ic("up")}</button>
<div class="modal-overlay" id="modalOverlay" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal-box">
    <button class="modal-close" id="modalClose" type="button" aria-label="Close">&times;</button>
    <div class="modal-head">{emblem("modal-logo")}<div><p class="eyebrow">Newly launched</p><p class="ct" id="modalTitle">Get Price &amp; Brochure</p></div></div>
    {form("modal", "modalForm", "Get Details")}
  </div>
</div>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer"><figure><img id="lbImg" alt=""><figcaption><span id="lbCap"></span><small>Tap anywhere to close</small></figcaption></figure></div>"""


def scripts_home():
    v = f"?v={VER}"
    return ("".join(f'<script src="/js/{f}.js{v}" defer></script>' for f in ("config", "form", "dropdown", "app", "extras")))


# ------------------------------------------------------------------ HOME
GALLERY3 = [("amenity-podium-landscape", "Podium landscape"), ("clubhouse-exterior", "The Club"), ("amenity-open-theatre", "Open theatre")]
AMEN_ICONS = [("club", "Clubhouse (The Club)"), ("pool", "Swimming Pool"), ("hall", "Mini Theatre"), ("run", "Sports Courts"), ("gym", "Gym &amp; Cardio"), ("kids", "Children's Play Area"),
              ("tree", "Pet Park"), ("senior", "Senior Zone"), ("game", "Indoor Games"), ("yoga", "Yoga &amp; Zumba"), ("sparkle", "Open Theatre"), ("shield", "Crèche")]
CONN_ICON = {"Pune International Airport": "plane", "Pune Railway Station": "train", "Pune Ring Road (proposed)": "road", "Upcoming metro (Dapodi–Charholi)": "metro",
             "Mumbai–Pune Expressway": "road", "Nashik Phata": "road", "Kharadi IT Hub": "briefcase", "Viman Nagar": "pin", "Magarpatta": "briefcase", "Hinjawadi IT Park": "briefcase"}
LANDMARKS = ["Pride World City", "Pathare Chowk", "GIIS Charholi", "Goodwill Square", "Town Plaza", "Atlantis City", "Anandvan Gokhale Mala", "Pune Ring Road (proposed)"]


def home():
    hero = "/images/gallery/amenity-podium-landscape.webp"
    pre = f'<link rel="preload" as="image" href="/images/gallery/amenity-podium-landscape-800.webp" imagesrcset="/images/gallery/amenity-podium-landscape-480.webp 480w, /images/gallery/amenity-podium-landscape-800.webp 800w, {hero} 1600w" imagesizes="100vw" fetchpriority="high" type="image/webp">\n'
    title = f"{BRAND} | 2 & 3 BHK from ₹61 Lakh"
    desc = "Gateway to Europe by Jhamtani Group, Charholi, Pune: 2 & 3 BHK flats from ₹61 Lakh, 566–1,098 sq ft carpet, 8 towers, 50+ amenities."
    faq_ld = {"@type": "FAQPage", "@id": DOMAIN + "/#faq", "mainEntity": [{"@type": "Question", "name": f[0], "acceptedAnswer": {"@type": "Answer", "text": f[1] + (" " + f[3] if len(f) > 2 else "")}} for f in FAQ]}
    proj = DOMAIN + "/#residence"
    amen = ["Swimming pool", "Clubhouse", "Mini theatre", "Sports courts", "Pet park", "Children's play area", "Senior zone", "Crèche", "Open theatre", "Gymnasium"]
    apts = [{"@type": "Apartment", "@id": DOMAIN + "/#apt-" + c["type"].split()[0].lower() + "-bhk", "name": f'{c["type"]} Apartment at {SHORT}', "numberOfBedrooms": int(c["type"][0]),
             "floorSize": {"@type": "QuantitativeValue", "minValue": int(c["sizes"][0].replace(",", "")), "maxValue": int(c["sizes"][-1].replace(",", "")), "unitCode": "FTK", "unitText": "sq ft (carpet area)"}} for c in CONFIGS]
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": NAME, "alternateName": [SHORT, "Getway to Europe"], "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}},
        {"@type": ["WebPage", "RealEstateListing"], "@id": DOMAIN + "/#webpage", "url": DOMAIN + "/", "name": title, "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": proj},
         "primaryImageOfPage": {"@id": DOMAIN + "/#img-hero"}, "inLanguage": "en-IN", "datePosted": TODAY},
        {"@type": ["ApartmentComplex", "Residence"], "@id": proj, "name": SHORT, "alternateName": [NAME, "Getway to Europe", "Getway to Europe Charholi", "Gateway to Europe Pune", "Getway to Europe Pune", "Gateway to Europe Pathare Chowk"],
         "description": f"{NAME} by {DEV}: a European-inspired residential project on a 10-acre land parcel at Pathare Chowk, Charholi, Pune, with 8 residential towers, 2 and 3 BHK homes and 50+ lifestyle amenities.",
         "url": DOMAIN + "/", "image": [OG, DOMAIN + hero, DOMAIN + "/images/plans/master-plan-site-layout.webp"],
         "address": {"@type": "PostalAddress", "streetAddress": "Pathare Chowk, Charholi", "addressLocality": "Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
         "hasMap": MAPLINK, "containedInPlace": {"@type": "Place", "name": "Charholi, Pune"}, "tourBookingPage": DOMAIN + "/#contact",
         "keywords": "Gateway to Europe Charholi, Getway to Europe Charholi, Gateway to Europe Pune, flats in Charholi, 2 BHK Charholi, 3 BHK Charholi, Jhamtani Group Charholi, flats near Pride World City Pune",
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amen],
         "containsPlace": [{"@id": a["@id"]} for a in apts], "brand": {"@type": "Brand", "name": NAME}},
        *apts,
        *[{"@type": "Product", "@id": DOMAIN + "/#offer-" + c["type"].split()[0] + "-bhk", "name": f'{c["type"]} Apartment at {SHORT}', "description": f'{c["type"]} homes of {c["range"]} carpet area at {SHORT}.',
           "image": OG, "brand": {"@id": ORG_ID},
           "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": c["low"], "highPrice": c["high"], "offerCount": len(c["sizes"]), "seller": {"@id": ORG_ID}}} for c in CONFIGS],
        {"@type": "ImageObject", "@id": DOMAIN + "/#img-hero", "contentUrl": DOMAIN + hero, "url": DOMAIN + hero, "caption": A("podium landscape (artist's impression)"), "width": 1600, "height": 842},
        {"@type": "ItemList", "name": f"{NAME} project pages", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g_["title"], "url": DOMAIN + guide_path(g_)} for i, g_ in enumerate([x for x in GUIDES if x["cat"] == "project"])]},
        crumbs([("Pune Real Estate", "/"), ("Charholi", "/"), (NAME, "/")]),
        faq_ld]}]
    h = head(title, desc, "/", ld, preload=pre)
    art = "(artist's impression)"
    chev = ic("chevron", "ic chev")

    cfg = "".join(f"""<button type="button" class="price-card rv" data-open-modal data-plan="{c["type"]}"><span class="pc-ic">{ic("bed")}</span>
<span class="pc-body"><strong>{c["type"]}</strong><span>{c["range"].replace("–", " – ").replace("sq ft", "sq.ft.")} carpet</span><em>₹ {c["from"].replace("₹", "").strip()}*<small> Onwards</small></em></span><span class="pc-go">{ic("arrow")}</span></button>""" for c in CONFIGS)
    cfg += f"""<button type="button" class="price-card rv" data-open-modal data-plan="Not sure yet"><span class="pc-ic">{ic("tag")}</span>
<span class="pc-body"><strong>Launch offers</strong><span>Current cost sheet and offers</span><em>On enquiry</em></span><span class="pc-go">{ic("arrow")}</span></button>"""

    g3 = "".join(f'<button type="button" class="g-item zoom" data-zoom="/images/gallery/{f}.webp" data-alt="{E(A(d + " " + art), True)}" aria-label="Enlarge {E(d, True)}">'
                 f'{img(f"/images/gallery/{f}.webp", A(d + " " + art), sizes="(min-width: 1024px) 33vw, (min-width: 768px) 45vw, 86vw")}<span class="g-cap">{d}</span></button>' for f, d in GALLERY3)

    tabs = ('<div class="tabs rv" role="tablist" aria-label="Filter floor plans"><button role="tab" class="tab active" aria-selected="true" data-filter="all">All</button>'
            '<button role="tab" class="tab" aria-selected="false" data-filter="2">2 BHK</button><button role="tab" class="tab" aria-selected="false" data-filter="3">3 BHK</button>'
            '<button role="tab" class="tab" aria-selected="false" data-filter="t">Tower floors</button><button role="tab" class="tab" aria-selected="false" data-filter="m">Master plan</button></div>')
    plan_items = list(PLANS) + [("master-plan-site-layout", "m", "Master plan", "master plan showing Towers A to H, the podium and amenity zones")]
    pc = "".join(f'<figure class="plan" data-cat="{cat}"><button type="button" class="zoom" data-zoom="/images/plans/{f}.webp" data-alt="{E(A(cap), True)}" aria-label="Enlarge {E(t, True)}">'
                 f'{img(f"/images/plans/{f}.webp", A(cap), sizes="(min-width: 1024px) 25vw, (min-width: 768px) 33vw, 72vw")}<span class="zoom-hint">{ic("zoom")}View plan</span></button><figcaption>{t}</figcaption></figure>' for f, cat, t, cap in plan_items)

    ap = [("amenity-open-theatre", "Open theatre", "sparkle"), ("amenity-childrens-play-area", "Children's play area", "kids")]
    amp = "".join(f'<button type="button" class="amen-photo zoom" data-zoom="/images/gallery/{f}.webp" data-alt="{E(A(d + " " + art), True)}" aria-label="Enlarge {E(d, True)}">'
                  f'{img(f"/images/gallery/{f}.webp", A(d + " " + art), sizes="(min-width: 1024px) 40vw, 78vw")}<span>{ic(i)}{d}</span></button>' for f, d, i in ap)
    amg = "".join(f'<li>{ic(i)}{t}</li>' for i, t in AMEN_ICONS)
    skip = ("amenity-open-theatre", "amenity-childrens-play-area", "amenity-podium-landscape", "clubhouse-exterior")
    mini = "".join(f'<button type="button" class="gi zoom" data-zoom="/images/gallery/{f}.webp" data-alt="{E(A(d + " " + art), True)}" aria-label="Enlarge {E(d, True)}">{img(f"/images/gallery/{f}.webp", A(d + " " + art), sizes="(min-width:900px) 22vw, 46vw")}<span>{E(d[0].upper() + d[1:])}</span></button>'
                   for f, d in GALLERY if f not in skip)
    club = "".join(f"<li><b>{l}</b><span>{t}</span></li>" for l, t in CLUB_LEVELS)
    conn = "".join(f'<li><span class="ic-badge">{ic(CONN_ICON[a])}</span><div><strong>{a}</strong><small>Approximate</small></div><span class="tag">{b}</span></li>' for a, b in CONNECT)
    faq = "".join(f'<details><summary>{E(f[0])}{chev}</summary><p>{E(f[1])}' + (f' <a href="{f[2]}">{E(f[3])}</a>' if len(f) > 2 else "") + '</p></details>' for f in FAQ)
    gl = [x for x in GUIDES if x["slug"] in ("living-in-charholi-pune", "2-bhk-vs-3-bhk-in-charholi", "charholi-connectivity-airport-ring-road-metro")]
    glc = "".join(f'<li class="gl-card"><a href="{guide_path(x)}"><span class="gl-im">{img(GUIDE_IMG[x["slug"]], A(GUIDE_ALT[x["slug"]]), sizes="(min-width: 1024px) 33vw, (min-width: 768px) 45vw, 78vw")}<em>{CAT_LABEL[x["cat"]]}</em></span>'
                  f'<span class="gl-tx"><strong>{E(x["title"])}</strong><span>{E(x["desc"])}</span><span class="gl-foot"><small>{read_min(x)} min read</small><b>Read guide {ic("arrow")}</b></span></span></a></li>' for x in gl)
    quick = "".join(f'<a href="{guide_path(x)}">{n}</a>' for n, x in [("Price list", GUIDES[0]), ("Floor plans", GUIDES[1]), ("RERA details", GUIDES[2]), ("Amenities", GUIDES[3]), ("Overview", GUIDES[4])])
    banners = [("gateway-to-europe-banner-european-homes", "banner: European-inspired homes in Charholi, 10 acres, 8 towers, 50+ amenities " + art),
               ("gateway-to-europe-banner-price-from", "banner: 2 and 3 BHK homes from ₹61 Lakh, 566 to 1,098 sq ft carpet area " + art),
               ("gateway-to-europe-banner-the-club", "banner: The Club, four levels of living " + art)]
    ad_row = "".join(f'<li><button type="button" class="ad-b" data-open-modal aria-label="Enquire about {NAME}: {E(d.split(":")[1].strip().split(" (")[0], True)}">{img("/images/brand/" + f + ".webp", A(d), sizes="(min-width: 1024px) 320px, 80vw")}</button></li>' for f, d in banners)
    hero_alt = A("podium landscape with lawns, a pool deck and towers " + art)
    mp_alt = A("master plan showing Towers A to H, the podium and amenity zones")

    body = f"""<body>
{SPRITE}
{header()}
<div class="progress" id="progress" aria-hidden="true"></div>
<main id="main">
<section class="hero" aria-labelledby="heroTitle">
  <div class="hero-bg" role="img" aria-label="{E(hero_alt, True)}">
    {img(hero, hero_alt, "hero-slide s1", "100vw", eager=True)}
  </div>
  <div class="container hero-grid">
    <div class="hero-copy rv">
      <p class="badge-pill"><span class="pulse" aria-hidden="true"></span>Newly Launched in Charholi, Pune</p>
      <h1 id="heroTitle"><span class="h1-a">Gateway to</span> <span class="h1-b">Europe Charholi</span> <span class="h1-c">European-inspired 2 &amp; 3 BHK Flats in Pune</span></h1>
      <p class="tagline">at Pathare Chowk, near Pride World City, by {DEV}</p>
      <ul class="hero-points">
        <li>{ic("building")}<span>2 &amp; 3 BHK<br>Apartments</span></li>
        <li>{ic("sparkle")}<span>50+ Lifestyle<br>Amenities</span></li>
        <li>{ic("land")}<span>10 Acres<br>8 Towers</span></li>
      </ul>
      <div class="price-box"><small>All-inclusive from</small><strong>₹ 61 Lakh*</strong></div>
      <div class="hero-actions">
        <button class="btn btn-gold" data-open-modal>Enquire Now{ic("arrow")}</button>
        <button class="btn btn-ghost" data-open-modal data-plan="2 BHK">{ic("file")}Get Cost Sheet</button>
      </div>
    </div>
    <div class="card form-card hero-form rv">{form("hero", "heroForm", "Request Call Back", title='Get <span class="hl">Price</span> &amp; Brochure')}</div>
  </div>
</section>

<div class="container"><ul class="trust-strip rv">
  <li>{ic("building")}<span><small>By</small>{DEV}</span></li>
  <li>{ic("pin")}<span><small>Location</small>Charholi, Pune</span></li>
  <li class="hl-cell">{ic("calendar")}<span><small>Status</small>Newly Launched</span></li>
</ul></div>

<section class="section tight dev-ad" id="developer-ad" aria-label="Developer advertisement"><div class="container">
  <figure class="ad rv">{img("/images/brand/jhamtani-legacy-advertisement.webp", A("Jhamtani Group advertisement: Some inherit legacy, we created our own. Jhamtani, the name is a promise."), sizes="(min-width: 1024px) 980px, 94vw")}<figcaption>Jhamtani Group, developer of {NAME}. Advertisement.</figcaption></figure>
  <ul class="ad-row rv" aria-label="{NAME} banners">{ad_row}</ul>
</div></section>

<section class="section tight" id="highlights" aria-labelledby="hlTitle"><div class="container">
  <h2 id="hlTitle" class="title-line rv"><span>Key <span class="hl">Highlights</span></span></h2>
  <ul class="stats rv">
    <li>{ic("land")}<strong data-count>10</strong><span>Acres</span></li>
    <li>{ic("towers")}<strong data-count>8</strong><span>Towers</span></li>
    <li>{ic("tree")}<strong data-count>2.6</strong><span>Acres Green Space</span></li>
    <li>{ic("sparkle")}<strong data-count>50+</strong><span>Amenities</span></li>
  </ul>
</div></section>

<section class="section band" id="configurations" aria-labelledby="configTitle"><div class="container">
  <h2 id="configTitle" class="section-title light rv">Configuration <span class="hl">&amp; Pricing in Charholi</span></h2>
  <p class="lead light rv">All-inclusive prices from ₹61 Lakh. Current cost sheet and launch offers are shared on enquiry.</p>
  <div class="price-list">{cfg}</div>
  <details class="cost-table rv"><summary>{ic("file")}View all sizes and prices{chev}</summary>
  <div class="table-wrap"><table><caption class="sr-only">Carpet areas and all-inclusive prices of 2 and 3 BHK homes</caption><thead><tr><th scope="col">Type</th><th scope="col">Carpet area (sq.ft.)</th><th scope="col">All-inclusive price*</th></tr></thead><tbody>
  {"".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in PRICES)}</tbody></table></div>
  <p class="note">*All-inclusive prices and carpet areas as per the developer's brochure. Terms and conditions apply; prices and offers are subject to change as per approvals. <a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">How the price list works</a>. See <a href="/blog/gateway-to-europe/2-bhk-flats-in-charholi-pune/">2 BHK flats in Charholi</a> and <a href="/blog/gateway-to-europe/3-bhk-flats-in-charholi-pune/">3 BHK flats in Charholi</a>.</p></details>
</div></section>

<section class="section" id="overview" aria-labelledby="overviewTitle"><div class="container">
  <h2 id="overviewTitle" class="section-title rv">{NAME} <span class="hl">Project Overview</span></h2>
  <div class="overview rv">
    <div class="ov-text">
      <p>{NAME} is a European-inspired residential community by <strong>{DEV}</strong> at <strong>Pathare Chowk, Charholi, Pune</strong>, on a 10-acre land parcel with 8 residential towers, 2.6 acres of green space and more than 15,000 sq ft of enclosed amenities.</p>
      <p>The landscape borrows the spirit of Europe's gardens, windmills, bridges and meandering paths, reimagined as a contemporary, inclusive green space. Read the full <a href="/blog/gateway-to-europe/gateway-to-europe-pune-overview/">project overview</a>.</p>
    </div>
    <button type="button" class="ov-media zoom" data-zoom="/images/plans/master-plan-site-layout.webp" data-alt="{E(mp_alt, True)}" aria-label="Enlarge master plan">
      {img("/images/plans/master-plan-site-layout.webp", mp_alt, sizes="(min-width: 1024px) 33vw, (min-width: 768px) 45vw, 78vw")}<span class="zoom-hint">{ic("zoom")}Master plan</span>
    </button>
  </div>
  <ul class="feature-row rv">
    <li>{ic("land")}<strong>10 Acres</strong><span>Land Parcel</span></li>
    <li>{ic("towers")}<strong>8 Towers</strong><span>A to H</span></li>
    <li>{ic("tree")}<strong>2.6 Acres</strong><span>Green Space</span></li>
    <li>{ic("club")}<strong>15,000+ sq ft</strong><span>Enclosed Amenities</span></li>
  </ul>
</div></section>

<section class="section band" id="gallery" aria-labelledby="galleryTitle"><div class="container">
  <h2 id="galleryTitle" class="section-title light rv">Project <span class="hl">Gallery</span></h2>
  <div class="gallery-scroll rv">{g3}</div>
  <p class="note light rv">Artist's impression. Tap any image to enlarge.</p>
</div></section>

<section class="section" id="floor-plans" aria-labelledby="plansTitle"><div class="container">
  <h2 id="plansTitle" class="section-title rv">{NAME} <span class="hl">Floor Plans</span></h2>
  {tabs}<div class="plan-grid" id="planGrid">{pc}</div>
  <p class="note rv">Floor plans are indicative and subject to approvals. More detail on the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans page</a>.</p>
</div></section>

<section class="section alt" id="amenities" aria-labelledby="amenTitle"><div class="container">
  <h2 id="amenTitle" class="section-title rv"><span class="hl">50+</span> Amenities at {NAME}</h2>
  <div class="amen-photos rv">{amp}</div>
  <ul class="amenity-grid rv">{amg}</ul>
  <div class="club rv"><p class="club-t">The Club: four levels of indoor amenities</p><ul>{club}</ul></div>
  <div class="mini-gal rv">{mini}</div>
  <p class="note rv">Amenity list is indicative and subject to final sanctioned plans. See the <a href="/blog/gateway-to-europe/gateway-to-europe-amenities/">amenities page</a>.</p>
</div></section>

<section class="section" id="location" aria-labelledby="locTitle"><div class="container">
  <h2 id="locTitle" class="section-title rv">Location: <span class="hl">Charholi, Pune</span></h2>
  <div class="loc-grid">
    <div class="rv">
      <p class="loc-head">{ic("pin")}Pathare Chowk, Charholi</p>
      <address class="loc-addr">Near Pride World City, Charholi, Pune, Maharashtra</address>
      <ul class="connect-list">{conn}</ul>
      <p class="note">Approximate times from the developer's brochure; they vary with traffic. *Upcoming and proposed infrastructure is subject to official updates.</p>
      <p class="loc-sub">Nearby landmarks</p>
      <ul class="landmarks" aria-label="Nearby landmarks">{"".join(f"<li>{x}</li>" for x in LANDMARKS)}</ul>
      <a class="btn btn-outline btn-sm" href="{MAPLINK}" target="_blank" rel="noopener">{ic("map")}View on Google Maps</a>
    </div>
    <div class="map-wrap rv" id="mapWrap" data-src="https://www.google.com/maps?q={MAPQ}&amp;output=embed">
      <button class="map-placeholder" type="button" id="loadMap" aria-label="Load interactive map of Charholi, Pune"><span class="ic-badge lg">{ic("map")}</span><strong>Pathare Chowk, Charholi</strong><small>Tap to load the map</small></button>
    </div>
  </div>
  <figure class="mp rv">{img("/images/plans/neighbourhood-map-schools-hospitals.webp", A("neighbourhood map showing schools, hospitals and retail near Pathare Chowk, Charholi"), sizes="(min-width:900px) 80vw, 100vw")}<figcaption>Neighbourhood map from the developer's brochure. Representative only. Read: <a href="/blog/locality/schools-and-colleges-near-charholi/">schools and colleges</a>, <a href="/blog/locality/hospitals-and-shopping-near-charholi/">hospitals and shopping</a>, <a href="/blog/locality/charholi-connectivity-airport-ring-road-metro/">connectivity</a>.</figcaption></figure>
</div></section>

<section class="section tight" id="rera" aria-labelledby="devTitle"><div class="container">
  <h2 id="devTitle" class="section-title rv">About the <span class="hl">Developer</span></h2>
  <div class="dev-card rv">
    <div class="dev-brand">{emblem("emblem sm")}<strong>{DEV}</strong></div>
    <p>{NAME} is developed by {DEV} at Pathare Chowk, Charholi, Pune. Please ask the sales team for the project's RERA registration number in writing and verify it on the MahaRERA website before paying any booking amount.</p>
    <p class="dev-rera">{ic("shield")}<span><small>MahaRERA Reg. No.</small><strong>To be published once confirmed</strong></span><a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener">Verify{ic("arrow")}</a></p>
  </div>
</div></section>

<section class="section guides" id="guides" aria-labelledby="guidesTitle"><div class="container">
  <p class="gl-eyebrow rv">Free Buyer Guides</p>
  <h2 id="guidesTitle" class="section-title rv">Charholi <span class="hl">Buyer Guides</span></h2>
  <p class="gl-sub rv">Plain, practical reads on the locality, the home sizes and the pricing, so you can decide with confidence.</p>
  <ul class="guide-links rv">{glc}</ul>
  <p class="gl-quick rv">{quick}</p>
  <p class="guide-more rv"><a class="btn btn-gold" href="/blog/">Explore all guides {ic("arrow")}</a></p>
</div></section>

<section class="section tight" id="faq" aria-labelledby="faqTitle"><div class="container narrow">
  <h2 id="faqTitle" class="section-title rv">Frequently Asked <span class="hl">Questions</span></h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="cta" id="contact" aria-labelledby="contactTitle"><div class="container"><div class="cta-box rv"><div class="cta-bg" aria-hidden="true"></div><div class="cta-inner">
  <h2 id="contactTitle">Book a <span class="hl">Site Visit Today</span></h2>
  <p class="cta-sub">Get the current cost sheet and launch offers. Our sales team will call you back.</p>
  {form("contact", "contactForm", "Enquire Now")}
  <div class="cta-quick"><a href="{TEL}" data-config-phone data-open-modal data-intent="call">{ic("phone")}Call Now</a><button type="button" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button></div>
</div></div></div></section>
</main>
{footer()}
{modal_block()}
{scripts_home()}
</body></html>"""
    w("index.html", h + body)


# ------------------------------------------------------------------ GUIDES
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
    "newly-launched-flat-buying-checklist": "/images/gallery/clubhouse-exterior.webp",
    "2-bhk-flats-in-charholi-pune": "/images/plans/floor-plan-2bhk-566-sqft.webp",
    "3-bhk-flats-in-charholi-pune": "/images/plans/floor-plan-3bhk-1098-sqft.webp",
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
    "newly-launched-flat-buying-checklist": "The Club, the European-style clubhouse (artist's impression)",
    "2-bhk-flats-in-charholi-pune": "2 BHK, 566 sq ft carpet floor plan",
    "3-bhk-flats-in-charholi-pune": "3 BHK, 1,098 sq ft carpet floor plan",
}
CAT_LABEL = {"project": "Project page", "locality": "Locality guide", "buying": "Buying guide"}


def read_min(g_):
    b = g_["body"]
    n = 520 if b.startswith("@@") else len(re.sub(r"<[^>]+>", " ", b).split())
    return max(2, round(n / 200))


def gcard(g_, tag="h3"):
    return (f'<a class="gcard" href="{guide_path(g_)}" data-title="{E(g_["title"], True)}" data-cat="{g_["cat"]}"><div class="im">{img(GUIDE_IMG[g_["slug"]], A(GUIDE_ALT[g_["slug"]]), sizes="(min-width:900px) 30vw, 80vw")}</div>'
            f'<div class="tx"><small>{CAT_LABEL[g_["cat"]]}</small><{tag}>{E(g_["title"])}</{tag}><p>{E(g_["desc"])}</p><div class="ft"><span>{read_min(g_)} min read</span><em>Read guide &rarr;</em></div></div></a>')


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
<h2 id="furniture">Test the plan with your furniture</h2>
<p>Print the plan or open it on a large screen, then measure your bed, sofa and dining table and mark them to scale. Check door swings, the wall available for a television, and whether the kitchen has room for a refrigerator and a washing machine. A plan that looks generous can feel tight once furniture is placed, so do this for the specific size you are considering.</p>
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
<h2 id="ages">Amenities by age group</h2>
<ul>
<li><strong>Children:</strong> the bridge and play area, the treehouse play zone, the children's play area, the kids' pool, the crèche and the play courts.</li>
<li><strong>Teenagers and adults:</strong> the basketball and multipurpose courts, badminton, table tennis, the gym, cardio and weight-training zones, arcade and virtual gaming.</li>
<li><strong>Families:</strong> the mini theatre, the open theatre lawn, the pool deck, the pergola seating area and the podium landscape.</li>
<li><strong>Seniors:</strong> the senior zone and lounge, the temple, the fountain area and quiet seating along the garden paths.</li>
</ul>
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
<h2 id="suits">Who the project suits</h2>
<p>With 2 BHK homes from 566 sq ft and 3 BHK homes up to 1,098 sq ft, the project covers first-time buyers, growing families and those who want more room. The brochure's emphasis on a senior zone, a temple, a crèche and play areas suggests it is planned for several generations living together, but check the final amenity list against the sanctioned plans.</p>
<h2 id="asks">Questions to ask the sales team</h2>
<ul>
<li>Which towers and floors are available, and in what order will towers be built?</li>
<li>Which amenities will be handed over with each phase?</li>
<li>What is the RERA registration number and the declared completion date?</li>
<li>What is included in the quoted price, and what is charged extra?</li>
</ul>
<h2 id="next">Where to go next</h2>
<ul>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">Price list and how the cost sheet works</a></li>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">Floor plans for 2 and 3 BHK</a></li>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA details and how to verify</a></li>
<li><a href="/blog/gateway-to-europe/gateway-to-europe-amenities/">Amenities and the clubhouse</a></li>
</ul>
""" + CTA


def per_sqft(price, area):
    return f"₹{round(price / area, -1):,.0f}"


def body_size(kind):
    if kind == 2:
        rows = [("566", 61, 6100000, "floor-plan-2bhk-566-sqft"), ("715", 76, 7600000, "floor-plan-2bhk-715-sqft")]
        head_ = "2 BHK"
        intro = ("Gateway to Europe offers two 2 BHK layouts at Pathare Chowk, Charholi: a 566 sq ft home and a 715 sq ft home. The brochure lists all-inclusive prices of ₹61 lakh and ₹76 lakh respectively. "
                 "Terms and conditions apply, and prices are subject to change, so ask the sales team for the current cost sheet.")
        feat = ("<li><strong>566 sq ft:</strong> minimum corridor area, an L-shaped kitchen platform, a rectangular living and dining space and an extra wardrobe niche, as noted in the developer's plan.</li>"
                "<li><strong>715 sq ft:</strong> the larger 2 BHK, with more room for living and bedrooms. Open the plan below and measure your furniture against it.</li>")
        suits = ("A 2 BHK suits first-time buyers, couples and small families who want a project with a large amenity package without a 3 BHK budget. The smaller plan keeps the price lowest; the 715 sq ft plan adds room if a parent visits often or you work from home.")
        other = '<a href="/blog/locality/living-in-charholi-pune/">living in Charholi</a>'
        link = '<a href="/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a>'
    else:
        rows = [("892", 95, 9500000, "floor-plan-3bhk-892-sqft"), ("1,003", 107, 10700000, "floor-plan-3bhk-1003-sqft"), ("1,098", 117, 11700000, "floor-plan-3bhk-1098-sqft")]
        head_ = "3 BHK"
        intro = ("Gateway to Europe offers three 3 BHK layouts at Pathare Chowk, Charholi: 892 sq ft, 1,003 sq ft and 1,098 sq ft. The brochure lists all-inclusive prices of ₹95 lakh, ₹1.07 crore and ₹1.17 crore. "
                 "Terms and conditions apply, and prices are subject to change, so ask the sales team for the current cost sheet.")
        feat = ("<li><strong>892 sq ft:</strong> the entry 3 BHK for growing families.</li>"
                "<li><strong>1,003 sq ft and 1,098 sq ft:</strong> two-sided open flats with a parallel kitchen, an L-shaped living and dining area, a walk-in wardrobe and two bedrooms longer than 13 ft, as noted in the developer's plans.</li>")
        suits = ("A 3 BHK suits families with children or elders, households that need a study or a guest room, and buyers who plan to stay long term. The larger plans add the walk-in wardrobe and the two-sided openness that helps light and ventilation.")
        other = '<a href="/blog/gateway-to-europe/gateway-to-europe-amenities/">amenities</a>'
        link = '<a href="/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a>'
    trs = "".join(f"<tr><td>{head_}</td><td>{a} sq ft</td><td>{'₹' + str(p) + ' Lakh' if p < 100 else '₹' + format(p / 100, '.2f') + ' Cr'}</td><td>{per_sqft(v, float(a.replace(',', '')))}</td></tr>" for a, p, v, f in rows)
    figs = "".join(f'<figure class="gfig"><a href="/images/plans/{f}.webp" target="_blank" rel="noopener">{img(f"/images/plans/{f}.webp", A(head_ + ", " + a + " sq ft carpet floor plan"), sizes="(min-width:900px) 45vw, 90vw")}</a><figcaption>{head_}, {a} sq ft carpet</figcaption></figure>' for a, p, v, f in rows)
    return f"""
<h2 id="overview">{head_} homes at a glance</h2>
<p>{intro}</p>
<table class="tbl"><thead><tr><th>Type</th><th>Carpet area</th><th>All-inclusive price*</th><th>Approx. per sq ft of carpet</th></tr></thead><tbody>{trs}</tbody></table>
<p class="note">*Prices as given in the developer's brochure; terms and conditions apply and prices are subject to change. The per sq ft figure is our own arithmetic on the listed price and carpet area, rounded, and is meant only for comparison.</p>
<h2 id="plans">Floor plans</h2>
<div class="gfigs">{figs}</div>
<ul>{feat}</ul>
<h2 id="who">Who it suits</h2>
<p>{suits}</p>
<h2 id="compare">How to compare with other projects</h2>
<p>Use carpet area, not saleable area, and compare the total payable rather than the base rate. Ask which charges sit outside the all-inclusive figure, and compare the promoter's delivery record and the declared completion date. Our {link} guide and the <a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">price list page</a> walk through the sizes and costs.</p>
<h2 id="next">Next steps</h2>
<p>Read about {other}, verify the registration on the <a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA page</a> and visit the site before you decide.</p>
""" + CTA


def tables(b):
    b = re.sub(r'<table class="tbl[^"]*">', '<div class="tw" tabindex="0" role="region" aria-label="Table, scrolls sideways on small screens"><table class="compare">', b)
    return b.replace("</table>", "</table></div>")


def guide_page(i, g_):
    body = g_["body"]
    body = {"@@PLANS@@": body_plans, "@@AMENITIES@@": body_amen, "@@OVERVIEW@@": body_over, "@@SIZE2@@": lambda: body_size(2), "@@SIZE3@@": lambda: body_size(3)}.get(body, lambda: body)()
    body = body.replace("@@CONNECT@@", "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in CONNECT))
    body = tables(body)
    path = guide_path(g_)
    cat_slug, cat_name, _ = CATS[g_["cat"]]
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in heads)
    tk = "".join(f"<li>{E(x)}</li>" for x in g_["takeaways"])
    others = [x for x in GUIDES if x["slug"] != g_["slug"]]
    rel = ([x for x in others if x["cat"] == g_["cat"]] + [x for x in others if x["cat"] != g_["cat"]])[:2]
    relh = "".join(gcard(x) for x in rel)
    prev = GUIDES[i - 1] if i > 0 else None
    nxt = GUIDES[i + 1] if i < len(GUIDES) - 1 else None
    pn = ""
    if prev:
        pn += f'<a class="prev" href="{guide_path(prev)}"><small>&larr; Previous guide</small><b>{E(prev["title"])}</b></a>'
    if nxt:
        pn += f'<a class="next" href="{guide_path(nxt)}"><small>Next guide &rarr;</small><b>{E(nxt["title"])}</b></a>'
    im = GUIDE_IMG[g_["slug"]]
    title = g_["title"]
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "BlogPosting", "@id": DOMAIN + path + "#article", "headline": title[:110], "description": g_["desc"], "image": DOMAIN + im, "datePublished": TODAY, "dateModified": TODAY,
         "inLanguage": "en-IN", "mainEntityOfPage": DOMAIN + path, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "about": {"@id": DOMAIN + "/#residence"}, "isPartOf": {"@id": DOMAIN + "/#website"}},
        crumbs([("Home", "/"), ("Guides", "/blog/"), (cat_name, f"/blog/{cat_slug}/"), (title, path)])]}]
    brandspan = "" if ("Gateway to Europe" in title) else f'<span class="h1-brand">{BRAND}</span> '
    h = head(title if len(title) <= 60 else title[:57] + "…", g_["desc"], path, ld, type_="article", blog=True)
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero">{img(im, A(GUIDE_ALT[g_["slug"]]), "", "100vw", eager=True)}
<div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/blog/">Guides</a> &rsaquo; <a href="/blog/{cat_slug}/">{cat_name}</a></p>
<span class="tag-pill">{CAT_LABEL[g_["cat"]]}</span><h1>{brandspan}{E(title)}</h1><p class="dek">{E(g_["desc"])}</p>
<div class="metarow"><span>{read_min(g_)} min read</span><span>Updated {TODAY}</span><span>{SHORT}</span><button type="button" class="copybtn" data-copy>Copy link</button></div></div></section>
<div class="post-layout container"><article class="post-body">
<div class="takeaways"><p class="kt">Key takeaways</p><ul>{tk}</ul></div>
{body}
<h2 class="relh">Related guides</h2><div class="gcards two">{relh}</div>
<div class="pn">{pn}</div>
</article>
<aside class="side"><details class="toc"><summary>On this page</summary><ol>{toc}</ol></details>
<div class="sidecta"><h3>Interested in {NAME}?</h3><p>Get the current price list, cost sheet and floor plans from the sales team.</p>
<a class="btn btn-gold" href="/#contact">Get price &amp; brochure</a><a class="btn btn-outline-light" href="{TEL}" data-config-phone>Call Now</a></div></aside></div>
</main>
<button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/config.js?v={VER}"></script><script defer src="/js/blog.js?v={VER}"></script>
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def listing(path, title, desc, h1, dek, items, filt=False, crumb_name="Guides", parent=False):
    ld = [{"@context": "https://schema.org", "@graph": [org(), {"@type": "CollectionPage", "@id": DOMAIN + path + "#page", "url": DOMAIN + path, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": DOMAIN + "/#website"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": DOMAIN + guide_path(x), "name": x["title"]} for i, x in enumerate(items)]}},
          crumbs([("Home", "/")] + ([("Guides", "/blog/")] if parent else []) + [(crumb_name, path)])]}]
    chips = ""
    if filt:
        chips = ('<div class="chips2" role="group" aria-label="Filter guides"><button type="button" class="on" data-cat="all">All guides</button><button type="button" data-cat="project">Project pages</button>'
                 '<button type="button" data-cat="locality">Locality guides</button><button type="button" data-cat="buying">Buying guides</button></div><p class="count" aria-live="polite"></p>')
    search = '<label class="search"><span class="sr-only">Search guides</span><input id="q" type="search" placeholder="Search guides, e.g. price, schools, metro" autocomplete="off"></label>' if filt else ""
    h = head(title, desc, path, ld, blog=True)
    crumbs_html = '<p class="crumbs"><a href="/">Home</a>' + (' &rsaquo; <a href="/blog/">Guides</a>' if parent else "") + f' &rsaquo; {crumb_name}</p>'
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero">{img("/images/gallery/amenity-podium-landscape.webp", A("podium landscape (artist's impression)"), "", "100vw", eager=True)}
<div class="container">{crumbs_html}<h1>{h1}</h1><p class="dek">{dek}</p>{search}</div></section>
<div class="container listing">
{chips}
<div class="gcards">{"".join(gcard(x, "h2") for x in items)}</div>
<div class="empty">No guides match your search. Try a different word.</div>
<div class="band"><div><h2>Interested in {NAME}?</h2><p>Get the current price list, cost sheet and floor plans.</p></div><div class="acts"><a class="btn btn-gold" href="/#contact">Get price &amp; brochure</a><a class="btn btn-outline-light" href="{TEL}" data-config-phone>Call Now</a></div></div>
</div></main><button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/config.js?v={VER}"></script><script defer src="/js/blog.js?v={VER}"></script>
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def sitemap_html():
    path = "/sitemap/"
    sec = "".join(f'<h2>{CATS[c][1]}</h2><ul>' + "".join(f'<li><a href="{guide_path(x)}">{E(x["title"])}</a></li>' for x in GUIDES if x["cat"] == c) + "</ul>" for c in CATS)
    ld = [{"@context": "https://schema.org", "@graph": [org(), crumbs([("Home", "/"), ("Site map", path)])]}]
    h = head(f"Site Map | {NAME} Charholi", f"All pages of the {NAME} Charholi website: home, price list, floor plans, RERA details, amenities and locality guides.", path, ld, robots="noindex, follow", blog=True)
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero"><div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; Site map</p><h1>Site map: {BRAND}</h1><p class="dek">Every page on this website, in one place.</p></div></section>
<div class="container listing"><div class="post-body">
<h2>Main pages</h2><ul><li><a href="/">{BRAND}, home</a></li><li><a href="/blog/">All guides</a></li><li><a href="/blog/gateway-to-europe/">Project pages</a></li><li><a href="/blog/locality/">Locality guides</a></li><li><a href="/blog/buying-guides/">Buying guides</a></li></ul>
{sec}</div></div></main>
<button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/blog.js?v={VER}"></script>
</body></html>"""
    w("sitemap/index.html", h + page)


def utility_pages():
    ld = [{"@context": "https://schema.org", "@graph": [org()]}]
    for path, fn, t, d, h1, dek in (("/thank-you/", "thank-you/index.html", f"Thank You | {NAME} Charholi", "Thank you for your enquiry about Gateway to Europe, Charholi.", "Thank you", f"We have received your enquiry for {SHORT}. The sales team will contact you shortly with the price list and brochure."),
                                     ("/404.html", "404.html", f"Page Not Found | {NAME} Charholi", "The page you are looking for could not be found.", "Page not found", "This page does not exist or has moved.")):
        hh = head(t, d, path, ld, robots="noindex, nofollow" if "thank" in path else "noindex, follow", blog=True)
        w(fn, hh + f"""<body class="blog"><div id="rp" aria-hidden="true"></div>{header(True)}
<main id="main"><section class="bhero"><div class="container"><h1>{h1}</h1><p class="dek">{dek}</p><p><a class="btn btn-gold" href="/">Back to the home page</a> <a class="btn btn-outline-light" href="/blog/">Browse guides</a></p></div></section></main>
{footer(True)}<script defer src="/js/blog.js?v={VER}"></script></body></html>""")


def static_files():
    urls = ["/", "/blog/"] + [f"/blog/{CATS[c][0]}/" for c in CATS] + [guide_path(x) for x in GUIDES]
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    w("manifest.webmanifest", json.dumps({"name": SHORT, "short_name": NAME, "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#0d4a42",
                                          "icons": [{"src": "/images/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2))
    w(".htaccess", open(os.path.join(ROOT, "scripts", "htaccess.tpl")).read().replace("@@HOST@@", "getwaytoeurope.com"))
    return len(urls)


if __name__ == "__main__":
    home()
    for i, g_ in enumerate(GUIDES):
        guide_page(i, g_)
    listing("/blog/", f"{NAME} Guides | Charholi, Pune", f"Guides for {NAME}, Charholi: price list, floor plans, RERA, amenities, connectivity, schools, hospitals and buying advice.", f"{NAME} Charholi guides", "Project pages, locality guides and buying advice for homes at Pathare Chowk, Charholi, Pune. Search or filter by topic.", GUIDES, filt=True)
    for c, (slug, name, d) in CATS.items():
        listing(f"/blog/{slug}/", f"{name} | {NAME} Charholi", d[:160], f"{name}: {BRAND}", d, [x for x in GUIDES if x["cat"] == c], crumb_name=name, parent=True)
    sitemap_html()
    utility_pages()
    print("built; sitemap urls:", static_files())
