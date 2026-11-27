# -*- coding: utf-8 -*-
"""All facts and long-form copy for Gateway to Europe, Charholi.
Facts come only from the developer brochure and the sales write-up. Anything unknown is a TODO (see README)."""

DOMAIN = "https://getwaytoeurope.com"
NAME = "Gateway to Europe"
BRAND = "Gateway to Europe Charholi"
SHORT = "Gateway to Europe, Charholi"
DEV = "Jhamtani Group"
VER = "20261128f"
TODAY = "2026-11-27"
MAPQ = "Pathare+Chowk,+Charholi,+Pune"
MAPLINK = "https://www.google.com/maps/search/?api=1&query=Pathare+Chowk+Charholi+Pune"

CONFIGS = [
    {"type": "2 BHK", "range": "566–715 sq ft", "sizes": ["566", "715"], "sub": "Carpet 566–715 sq ft", "from": "₹61 Lakh", "low": 6100000, "high": 7600000},
    {"type": "3 BHK", "range": "892–1,098 sq ft", "sizes": ["892", "1,003", "1,098"], "sub": "Carpet 892–1,098 sq ft", "from": "₹95 Lakh", "low": 9500000, "high": 11700000},
]
# All-inclusive prices per size, from the developer's brochure (terms and conditions apply; subject to change)
PRICES = [("2 BHK", "566", "₹61 Lakh"), ("2 BHK", "715", "₹76 Lakh"), ("3 BHK", "892", "₹95 Lakh"), ("3 BHK", "1,003", "₹1.07 Cr"), ("3 BHK", "1,098", "₹1.17 Cr")]

FAQ = [
    ("Where is Gateway to Europe located?",
     "Gateway to Europe is at Pathare Chowk, Charholi, Pune, near Pride World City, with quick access to the proposed Pune Ring Road.",
     "/blog/locality/living-in-charholi-pune/", "Read about living in Charholi."),
    ("Is it Gateway to Europe or Getway to Europe?",
     "The project is named Gateway to Europe. Many people search for it as Getway to Europe, and this website is at getwaytoeurope.com, so both spellings lead to the same project and the same sales team."),
    ("Who is the developer of Gateway to Europe?",
     "The developer is Jhamtani Group."),
    ("What home sizes are available at Gateway to Europe?",
     "2 BHK homes of 566 and 715 sq ft carpet area, and 3 BHK homes of 892, 1,003 and 1,098 sq ft carpet area.",
     "/blog/gateway-to-europe/gateway-to-europe-floor-plans/", "See all floor plans."),
    ("How big is the project?",
     "The project sits on a 10-acre land parcel with 8 residential towers and 2.6 acres of green space."),
    ("What amenities does Gateway to Europe offer?",
     "More than 50 lifestyle amenities, including a swimming pool, a clubhouse with over 15,000 sq ft of enclosed amenities, a mini theatre, sports courts, a pet park, a children's play area and a senior zone.",
     "/blog/gateway-to-europe/gateway-to-europe-amenities/", "See every amenity."),
    ("What is the price of a 2 BHK or 3 BHK at Gateway to Europe?",
     "All-inclusive prices start at ₹61 lakh for the 566 sq ft 2 BHK and ₹95 lakh for the 892 sq ft 3 BHK, and go up to ₹1.17 crore for the 1,098 sq ft 3 BHK. Terms and conditions apply and prices are subject to change, so ask for the current cost sheet and launch offers using the enquiry form or the Call and WhatsApp buttons.",
     "/blog/gateway-to-europe/gateway-to-europe-price-list/", "How the price list works."),
    ("Is Gateway to Europe RERA registered?",
     "The project's RERA registration number will be published on this site as soon as the developer confirms it. Before booking any home, verify the registration on the MahaRERA website.",
     "/blog/gateway-to-europe/gateway-to-europe-rera-details/", "How to verify a project on MahaRERA."),
    ("How well connected is Charholi?",
     "As per the developer's brochure, Pune International Airport is about 12 km away and the proposed Pune Ring Road is a few minutes from the project. The brochure also lists the Mumbai–Pune Expressway, Nashik Phata, Kharadi and Viman Nagar within roughly 20 to 40 minutes. Timings are approximate and vary with traffic.",
     "/blog/locality/charholi-connectivity-airport-ring-road-metro/", "Read the connectivity guide."),
    ("When will possession be given?",
     "A possession date has not been confirmed on this site. Ask the sales team for the date declared in the RERA registration once it is published."),
]

AMENITY_GROUPS = [
    ("Outdoors and play", ["Bridge and play area", "Children's play area", "Treehouse play zone", "Open chess", "Pet park", "Fountain area", "Seating and pergola area", "Podium landscape"]),
    ("Sports", ["Basketball court", "Multipurpose court", "Play courts on the podium", "Badminton court", "Table tennis", "Mini bowling alley"]),
    ("Leisure and wellness", ["Swimming pool and kids' pool", "Jacuzzi", "Sauna and steam", "Gym, cardio and weight-training zones", "Yoga and Zumba room", "Deck with sunbeds"]),
    ("Community and care", ["Mini theatre", "Open theatre", "Crèche", "Senior lounge and senior zone", "Temple", "Business centre", "Guest suites", "Multipurpose hall"]),
]

CLUB_LEVELS = [
    ("Level 1", "Mini theatre, lobby, multipurpose hall, pantry"),
    ("Level 2", "Arcade and virtual gaming, mini bowling alley, chess, carrom, card, pool, poker and table-tennis tables, indoor games"),
    ("Level 3", "Gym, cardio zone, weight-training zone, change rooms with steam and sauna, multi-use room for Zumba and yoga"),
    ("Level 4", "Pool area, jacuzzi, kids' pool, deck with sunbeds, juice bar, badminton court, open-to-sky court, crèche, senior lounge, business centre, guest suites"),
]

PLANS = [
    # file, cat, title, caption, w/h filled by builder
    ("floor-plan-2bhk-566-sqft", "2", "2 BHK, 566 sq ft carpet", "2 BHK, 566 sq ft: L-shaped kitchen platform, rectangular living and dining, extra wardrobe niche"),
    ("floor-plan-2bhk-715-sqft", "2", "2 BHK, 715 sq ft carpet", "2 BHK, 715 sq ft carpet area floor plan"),
    ("floor-plan-3bhk-892-sqft", "3", "3 BHK, 892 sq ft carpet", "3 BHK, 892 sq ft carpet area floor plan"),
    ("floor-plan-3bhk-1003-sqft", "3", "3 BHK, 1,003 sq ft carpet", "3 BHK, 1,003 sq ft: two-sided open flat, parallel kitchen, L-shaped living and dining, walk-in wardrobe"),
    ("floor-plan-3bhk-1098-sqft", "3", "3 BHK, 1,098 sq ft carpet", "3 BHK, 1,098 sq ft: two-sided open flat, parallel kitchen, L-shaped living and dining, walk-in wardrobe"),
    ("floor-plan-tower-a-c", "t", "Towers A and C typical floor", "Towers A and C typical floor plan"),
    ("floor-plan-tower-b-d", "t", "Towers B and D typical floor", "Towers B and D typical floor plan"),
    ("floor-plan-tower-e-f-g-h", "t", "Towers E, F, G and H typical floor", "Towers E, F, G and H typical floor plan"),
]

GALLERY = [
    ("amenity-podium-landscape", "podium landscape with lawns and a pool deck"),
    ("clubhouse-exterior", "The Club, the European-style clubhouse"),
    ("amenity-open-theatre", "open theatre lawn and screening deck"),
    ("amenity-bridge-play-area", "bridge and play area"),
    ("amenity-seating-area-pergola", "pergola seating area"),
    ("amenity-fountain-area", "fountain area"),
    ("amenity-childrens-play-area", "children's play area"),
    ("amenity-pet-park", "pet park"),
    ("amenity-open-chess", "open chess plaza"),
    ("amenity-basketball-court", "basketball court"),
    ("amenity-multipurpose-court", "multipurpose court"),
    ("amenity-play-courts-on-podium", "play courts on the podium"),
    ("amenity-creche", "crèche"),
    ("amenity-senior-zone", "senior zone"),
    ("amenity-temple", "temple"),
    ("amenity-treehouse-play-aerial", "treehouse play area seen from above"),
]

# Connectivity, exactly as printed in the developer brochure (approximate, subject to traffic and project progress)
CONNECT = [
    ("Pune International Airport", "About 12 km, 15–25 min"),
    ("Pune Railway Station", "About 18 km, 30–35 min"),
    ("Pune Ring Road (proposed)", "About 5 min"),
    ("Upcoming metro (Dapodi–Charholi)", "About 10 min*"),
    ("Mumbai–Pune Expressway", "About 40 min"),
    ("Nashik Phata", "About 20 min"),
    ("Kharadi IT Hub", "About 25–30 min"),
    ("Viman Nagar", "About 25 min"),
    ("Magarpatta", "About 35 min"),
    ("Hinjawadi IT Park", "About 45–50 min"),
]

# (slug, category, title, h1-title, description, key points, body html)
GUIDES = []

def g(slug, cat, title, desc, takeaways, body, eyebrow=""):
    GUIDES.append(dict(slug=slug, cat=cat, title=title, desc=desc, takeaways=takeaways, body=body, eyebrow=eyebrow))

CTA = '<p class="soft-cta">Want the current cost sheet and brochure for Gateway to Europe, Charholi? <a href="/#contact">Send an enquiry</a> or use the Call and WhatsApp buttons on this page.</p>'

# ---------------------------------------------------------------- project pages
g("gateway-to-europe-price-list", "project",
  "Gateway to Europe Price List, Charholi Pune",
  "Gateway to Europe price list, Charholi: 2 BHK from ₹61 lakh and 3 BHK from ₹95 lakh all-inclusive, with sizes and how to get the current cost sheet.",
  ["All-inclusive prices run from ₹61 lakh (566 sq ft 2 BHK) to ₹1.17 crore (1,098 sq ft 3 BHK).",
   "Terms and conditions apply and prices are subject to change; ask for the current cost sheet.",
   "Compare the all-inclusive total with other projects, not just the base rate."],
  """
<h2 id="sizes">Home sizes and unit mix</h2>
<p>Gateway to Europe by Jhamtani Group offers five home sizes in two configurations. The 2 BHK homes have a carpet area of 566 sq ft and 715 sq ft. The 3 BHK homes have a carpet area of 892 sq ft, 1,003 sq ft and 1,098 sq ft. Carpet area is the floor space inside your walls, so it is the fairest number for comparing one project with another.</p>
<table class="tbl"><thead><tr><th>Configuration</th><th>Carpet area</th><th>All-inclusive price*</th><th>Best for</th></tr></thead><tbody>
<tr><td>2 BHK</td><td>566 sq ft</td><td>₹61 Lakh</td><td>First homes and compact families</td></tr>
<tr><td>2 BHK</td><td>715 sq ft</td><td>₹76 Lakh</td><td>Couples or small families wanting more living space</td></tr>
<tr><td>3 BHK</td><td>892 sq ft</td><td>₹95 Lakh</td><td>Growing families</td></tr>
<tr><td>3 BHK</td><td>1,003 sq ft</td><td>₹1.07 Cr</td><td>Families who want a walk-in wardrobe and larger bedrooms</td></tr>
<tr><td>3 BHK</td><td>1,098 sq ft</td><td>₹1.17 Cr</td><td>The largest layout in the project</td></tr></tbody></table>
<p class="note">*All-inclusive prices as given in the developer's brochure. Terms and conditions apply, and prices and offers are subject to change as per approvals and availability.</p>
<h2 id="price">What the price depends on</h2>
<p>The figures above are the all-inclusive prices listed for each size. The final amount for your home can depend on the tower and floor, the launch offer running at the time and the payment plan you choose. Because availability and offers change, ask the sales team for the current cost sheet in writing before you pay anything. The enquiry form on every page sends your request straight to the sales desk.</p>
<h2 id="cost-sheet">How to read the cost sheet you receive</h2>
<p>Ask for an all-inclusive figure. A complete cost sheet normally separates the agreement value from stamp duty, registration charges, GST and any one-time charges such as maintenance deposits or club membership. Two projects can look very different on the basic rate and end up close once everything is added, so compare the final total payable.</p>
<ul>
<li>Check which items are inside the quoted rate and which are extra.</li>
<li>Ask what the parking charge covers and how many parking spaces come with each home.</li>
<li>Ask how many payments there are, when each falls due and what the schedule is linked to.</li>
<li>Ask whether the launch offer applies to every home or only to some sizes.</li>
</ul>
<p>Our <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">guide to reading a cost sheet</a> walks through each line.</p>
<h2 id="next">Next steps</h2>
<p>See the carpet-area drawings on the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans page</a>, then compare the sizes in <a href="/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a>. Verify the registration details using the <a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA page</a>.</p>
""" + CTA)

g("gateway-to-europe-floor-plans", "project",
  "Gateway to Europe Floor Plans, 2 and 3 BHK",
  "Gateway to Europe floor plans in Charholi, Pune: 2 BHK 566 and 715 sq ft, 3 BHK 892, 1,003 and 1,098 sq ft, plus typical tower plans for Towers A to H.",
  ["Five unit plans: 2 BHK at 566 and 715 sq ft, and 3 BHK at 892, 1,003 and 1,098 sq ft.",
   "Three typical floor plans cover Towers A and C, B and D, and E, F, G and H.",
   "The larger 3 BHK plans are two-sided open flats with a parallel kitchen and a walk-in wardrobe."],
  "@@PLANS@@")

g("gateway-to-europe-rera-details", "project",
  "Gateway to Europe RERA Details, Charholi",
  "Gateway to Europe RERA details: developer Jhamtani Group, location at Charholi, Pune, and how to verify any project on the MahaRERA website before booking.",
  ["Developer: Jhamtani Group. Location: Pathare Chowk, Charholi, Pune.",
   "The RERA registration number will be shown here once the developer confirms it.",
   "You can check any Maharashtra project on the MahaRERA website in about two minutes."],
  """
<h2 id="status">Registration status</h2>
<p>Gateway to Europe is developed by Jhamtani Group at Pathare Chowk, Charholi, Pune. The project's RERA registration number has not been confirmed to us yet, so we do not print one. As soon as the developer shares it, it will appear on this page, in the home page footer and in the project's structured data. Until then, please ask the sales team for the registration number in writing and check it yourself using the steps below.</p>
<h2 id="why">Why RERA matters to a buyer</h2>
<p>Under the Real Estate (Regulation and Development) Act, a project of this size must be registered with the state authority before it is advertised or sold. The registration page publishes the promoter's details, the approved plans, the declared completion date, the status of construction and the bank account in which buyers' payments are held. Checking it is the single most useful step before paying any booking amount.</p>
<h2 id="verify">How to verify a project on MahaRERA</h2>
<ol>
<li>Open the official MahaRERA website, maharera.maharashtra.gov.in, and choose the registered projects search.</li>
<li>Search by project name, by promoter name (Jhamtani Group) or by registration number.</li>
<li>Open the project page and confirm the promoter name, the location and the declared completion date.</li>
<li>Check the approved building plans and the carpet areas against what you were shown.</li>
<li>Compare the registered project name with the name on your booking form and agreement.</li>
</ol>
<h2 id="flags">Warning signs</h2>
<ul>
<li>A promoter who will not share the registration number in writing.</li>
<li>A project name, address or carpet area that differs between the brochure, the agreement and the RERA page.</li>
<li>Pressure to pay a large booking amount before you have seen the draft agreement.</li>
<li>Payments requested to an account other than the one named on the RERA page.</li>
</ul>
<h2 id="checks">Other documents to ask for</h2>
<ul>
<li>The title documents and the commencement certificate for the project.</li>
<li>The sanctioned plans for the tower and floor you are considering.</li>
<li>The draft agreement for sale, read fully before you sign.</li>
<li>The payment schedule and the bank account details named on the RERA page.</li>
</ul>
<p>Never rely on a brochure alone. A brochure is a marketing document; the RERA registration is the legal record. See the <a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">price list page</a> for how to compare total costs.</p>
""" + CTA)

g("gateway-to-europe-amenities", "project",
  "Gateway to Europe Amenities, 50+ Lifestyle Features",
  "Gateway to Europe amenities in Charholi, Pune: 50+ features, a 15,000 sq ft clubhouse, pool, mini theatre, sports courts, pet park and 2.6 acres of green space.",
  ["More than 50 lifestyle amenities across the podium and a four-level clubhouse.",
   "Over 15,000 sq ft of enclosed amenities and 2.6 acres of green space.",
   "Features for every age, from a crèche to a senior zone and temple."],
  "@@AMENITIES@@")

g("gateway-to-europe-pune-overview", "project",
  "Gateway to Europe Charholi Pune, Project Overview",
  "Overview of Gateway to Europe by Jhamtani Group: 10 acres, 8 towers, 2 and 3 BHK homes, 50+ amenities and a European-inspired podium at Charholi, Pune.",
  ["10-acre land parcel, 8 residential towers (A to H) and 2.6 acres of green space.",
   "2 BHK and 3 BHK homes from 566 to 1,098 sq ft carpet area.",
   "A European-inspired design with bridges, windmill motifs, plazas and meandering paths."],
  "@@OVERVIEW@@")

# ---------------------------------------------------------------- locality guides
g("living-in-charholi-pune", "locality",
  "Living in Charholi, Pune: A Buyer's Guide",
  "A buyer's guide to living in Charholi, Pune: where Pathare Chowk is, nearby schools, hospitals, shopping and roads, and what to check on a site visit.",
  ["Charholi sits on the north-east edge of Pune, close to Dhanori, Lohegaon and the Alandi road.",
   "Schools, hospitals and daily shopping are listed by name in our other locality guides.",
   "Visit at peak hours before you decide: traffic is the real test of any location."],
  """
<h2 id="where">Where Charholi is</h2>
<p>Charholi, usually written Charholi Budruk, lies north-east of central Pune on the road towards Alandi and Moshi. The developer's brochure marks the area between Dhanori, Wagholi, Dighi and Pimpri Chinchwad, which is why it is often described as a junction between east Pune and the Pimpri Chinchwad belt. Gateway to Europe is located at Pathare Chowk in Charholi, near Pride World City.</p>
<h2 id="why-buyers">Why buyers look here</h2>
<p>Three reasons come up again and again in buyer conversations. First, the proposed Pune Ring Road runs close to the area. Second, the brochure lists several employment centres within reach: Kharadi, Viman Nagar, Magarpatta and Hinjawadi, along with industrial zones at Chakan and Talegaon. Third, the airport at Lohegaon is the nearest of the big city anchors. Travel times in the brochure are approximate and change with traffic, so treat them as a starting point.</p>
<h2 id="daily">Daily life</h2>
<p>The brochure names schools, hospitals and shopping within a few kilometres, which we list in the <a href="/blog/locality/schools-and-colleges-near-charholi/">schools and colleges guide</a> and the <a href="/blog/locality/hospitals-and-shopping-near-charholi/">hospitals and shopping guide</a>. For roads, the airport and the metro plan, read <a href="/blog/locality/charholi-connectivity-airport-ring-road-metro/">Charholi connectivity</a>.</p>
<h2 id="visit">What to check on a site visit</h2>
<ul>
<li>Drive from Pathare Chowk to your workplace at the hour you would normally travel, and note the real time.</li>
<li>Walk the approach road and look at its width, lighting and footpaths.</li>
<li>Look at what is under construction nearby, because that tells you what the area will be like in two or three years.</li>
<li>Ask the sales team which infrastructure items are operational today and which are only planned.</li>
</ul>
<h2 id="rhythm">What a normal day looks like</h2>
<p>Charholi is a mix of established village streets and new residential projects, so expect busy roads at school and office hours and quieter evenings inside the gated communities. Plan your errands around the nearby markets and the retail names listed in the brochure, and keep a note of the nearest pharmacy and hospital. Spend an evening and a weekend morning in the area before you decide.</p>
<h2 id="how">How this guide was compiled</h2>
<p>This guide uses the place names and approximate travel times printed in the developer's brochure and general knowledge of Pune's road layout. It does not state exact distances. Use the Google Maps link below to measure routes yourself.</p>
<p><a href="MAPLINK" rel="noopener">Open Pathare Chowk, Charholi in Google Maps</a></p>
""".replace("MAPLINK", MAPLINK) + CTA)

g("charholi-connectivity-airport-ring-road-metro", "locality",
  "Charholi Connectivity: Airport, Ring Road and Metro",
  "Charholi connectivity explained: Pune Airport, the proposed Ring Road, upcoming metro, Mumbai–Pune Expressway and IT hubs, as listed by the developer.",
  ["The brochure lists the airport at about 12 km and the proposed Ring Road at about 5 minutes.",
   "Metro and Ring Road items are described as upcoming or proposed, so confirm their status.",
   "All timings are approximate and depend on traffic."],
  """
<h2 id="table">Connectivity at a glance</h2>
<p>The table below reproduces the figures from the developer's brochure for Gateway to Europe at Charholi. They are approximate travel times and distances, not guarantees, and they vary with traffic and project progress.</p>
<table class="tbl"><thead><tr><th>Destination</th><th>Approximate time or distance</th></tr></thead><tbody>
@@CONNECT@@
</tbody></table>
<p class="note">*Upcoming metro and the Ring Road are infrastructure items described as planned or proposed in the brochure. Check their current status with official sources.</p>
<h2 id="air-rail">Airport and railway</h2>
<p>The brochure places Pune International Airport at Lohegaon at about 12 km, with a 15 to 25 minute drive depending on the page and the traffic. Pune Railway Station is shown at about 18 km and 30 to 35 minutes.</p>
<h2 id="roads">Roads and the Ring Road</h2>
<p>The proposed Pune Ring Road is the main infrastructure story for Charholi. The brochure map shows the ring passing close to the project and describes it as a regional connector that can reduce pressure on the city's inner roads. Because it is a proposed project, buyers should treat it as potential rather than a fact and watch for official progress announcements.</p>
<h2 id="metro">Metro</h2>
<p>The brochure mentions an upcoming metro line (Dapodi to Charholi) at about 10 minutes from the project, marked with an asterisk. It also shows Pune's existing and approved metro lines on its index map. Metro plans change, so confirm the alignment and the opening date before treating any station as a reason to buy.</p>
<h2 id="test">Test your own commute</h2>
<p>The brochure times are a guide. Before you decide, drive from Pathare Chowk to your workplace at the hour you would normally travel, on a weekday and again on a weekend, and note the time. Repeat after rain, because Pune's roads slow down sharply. If you plan to use the metro or the Ring Road, check its current status first.</p>
<h2 id="jobs">Reaching jobs</h2>
<p>Kharadi, Viman Nagar and Magarpatta are shown at roughly 25 to 35 minutes, and Hinjawadi at 45 to 50 minutes. For those commuting to Chakan or Talegaon MIDC, the brochure shows industrial zones to the north-west. Always test your own commute at peak hours.</p>
<p>Next, read about <a href="/blog/locality/living-in-charholi-pune/">daily life in Charholi</a> or the <a href="/blog/gateway-to-europe/gateway-to-europe-pune-overview/">project overview</a>.</p>
""" + CTA)

g("schools-and-colleges-near-charholi", "locality",
  "Schools and Colleges Near Charholi, Pune",
  "Schools and colleges near Charholi, Pune, grouped by distance band from Pathare Chowk as listed in the developer's brochure, with a guide to choosing.",
  ["Pune International School, GIIS Charholi and Apex International School are listed within about 2 km.",
   "RKL Galaxy, Oracle International, Sparkles and Radcliffe schools appear in the 2 to 4 km band.",
   "Colleges include Ajeenkya D.Y. Patil University, D.Y. Patil Technical Campus and MIT Arts, Commerce and Science."],
  """
<h2 id="within-2">Within about 2 km</h2>
<p>The developer's brochure lists Pune International School, GIIS Charholi and Apex International School within roughly 2 km of Pathare Chowk. For colleges it lists the Ajeenkya D.Y. Patil University School of Film and Media and the D.Y. Patil International College.</p>
<h2 id="two-four">2 to 4 km</h2>
<p>Schools named in this band are RKL Galaxy International School, Oracle International School, Sparkles International School and Radcliffe School. The colleges listed are MIT Arts, Commerce and Science College and the D.Y. Patil Technical Campus.</p>
<h2 id="four-six">4 to 6 km</h2>
<p>Further out, the brochure names Master Mind Global School, Pragatti International School and Little Sprouts Preschool, along with the Army Institute of Technology (AIT), Marathwada Mitra Mandal's Institute of Technology and MMIED's College of Architecture.</p>
<h2 id="timing">Transport and timing</h2>
<p>A school that looks close on the map can be a long ride at 7 a.m. on a school day. Ask each school whether it runs a bus to Charholi and where the nearest stop is, and drive the route yourself at the hour your child would travel. Check the school's timings against your own work hours, and find out what happens on days with no bus.</p>
<h2 id="admission">When to start</h2>
<p>Admissions at popular schools open many months before the academic year, and some keep waiting lists. Start by listing three schools, visit each campus, and ask for the admission calendar, the age cut-off and the documents needed. Ask about the fee structure and any one-time admission charges at the same visit. Keep a copy of your address proof ready, because some schools give weight to nearby residents and your agreement for sale may be needed.</p>
<h2 id="choose">How to choose a school</h2>
<ul>
<li>Check the board (CBSE, ICSE, IB or state) and whether it runs up to Class 12.</li>
<li>Ask about the school bus route to Charholi and the pick-up time.</li>
<li>Visit the campus and speak to current parents.</li>
<li>Confirm admission availability, because popular schools fill early.</li>
</ul>
<p class="note">Distances are approximate and taken from the developer's brochure. Names are listed for information only and do not imply any tie-up with Gateway to Europe. Confirm details directly with each institution.</p>
<p>More on the area: <a href="/blog/locality/living-in-charholi-pune/">living in Charholi</a> and <a href="/blog/locality/hospitals-and-shopping-near-charholi/">hospitals and shopping</a>.</p>
""" + CTA)

g("hospitals-and-shopping-near-charholi", "locality",
  "Hospitals and Shopping Near Charholi, Pune",
  "Hospitals, malls and daily shopping near Charholi, Pune, by distance band from Pathare Chowk, as listed in the developer's brochure for Gateway to Europe.",
  ["K.K. Care, Deokar and Rahane hospitals are listed within about 2 km.",
   "Amrut, Shree Multispeciality and Pushpa hospitals are listed in the 2 to 4 km band.",
   "Retail names include Town Plaza, Atlantis City, Goodwill Square and Reliance SMART."],
  """
<h2 id="hospitals">Hospitals and clinics</h2>
<p><strong>Within about 2 km:</strong> Deokar Hospital, Rahane Hospital and K.K. Care Hospital. <strong>2 to 4 km:</strong> K.K. Multispeciality Hospital, Amrut Hospital, Shree Multispeciality Hospital and Pushpa Hospital. <strong>4 to 6 km:</strong> Orchid Speciality Hospital, Shreekalyani Hospital, Sparsh Hospital and Dighi Multispeciality Hospital.</p>
<p>These names come from the developer's location map. Capabilities, specialities and emergency facilities differ, so call a hospital to confirm what it offers before you rely on it.</p>
<h2 id="daily">Daily needs</h2>
<p>Within about 2 km the brochure lists local markets, grocery stores, pharmacies, banking and ATMs. In the 2 to 4 km band it names Town Plaza, Atlantis City, Gaurav Fresh Mart (Qualitatt) and the Charholi and Wadmukhwadi markets, plus Anandvan Gokhale Mala for recreation. Between 4 and 6 km it names Goodwill Square, Reliance SMART, Smart Bazaar, Morya Mart and the Bhaji Mandai at Lohegaon.</p>
<h2 id="banks">Banks</h2>
<p>The brochure lists SBI, HDFC Bank, ICICI Bank, Axis Bank and Bank of Maharashtra in the wider catchment.</p>
<h2 id="emergency">Plan for emergencies before you move in</h2>
<p>Know which hospital you would go to at night, and test the route once. Save the numbers of two hospitals and an ambulance service, and ask neighbours which one they actually use. A large multispeciality hospital may be a few minutes further than a small clinic but can treat more cases without a transfer. Ask your family doctor which nearby hospitals accept your health insurance for cashless treatment, because the network list differs by insurer.</p>
<h2 id="compare">How to compare two hospitals</h2>
<ul>
<li>Is there a 24-hour emergency department, and is a doctor on duty at night?</li>
<li>Are an intensive care unit, a blood bank and a pharmacy on the premises?</li>
<li>Which specialities are available, and which doctors are visiting rather than permanent?</li>
<li>How does the road to it behave at peak hours, on a rainy day and late at night?</li>
</ul>
<h2 id="tips">Questions to ask on a visit</h2>
<ul>
<li>Which hospital has a 24-hour emergency department and an ambulance service?</li>
<li>Where does the nearest large grocery chain deliver?</li>
<li>How long does the drive to the closest hospital take at night and at peak hours?</li>
</ul>
<p class="note">Distances and names are taken from the developer's brochure. Listing does not imply any tie-up with the project.</p>
<p>Continue with <a href="/blog/locality/schools-and-colleges-near-charholi/">schools and colleges</a> or the <a href="/blog/locality/charholi-connectivity-airport-ring-road-metro/">connectivity guide</a>.</p>
""" + CTA)

# ---------------------------------------------------------------- buying guides
g("2-bhk-vs-3-bhk-in-charholi", "buying",
  "2 BHK vs 3 BHK in Charholi: Which Should You Buy?",
  "2 BHK vs 3 BHK at Gateway to Europe, Charholi: carpet areas, who each suits, and how to decide using budget, family size and resale.",
  ["Gateway to Europe 2 BHK: 566 and 715 sq ft. 3 BHK: 892, 1,003 and 1,098 sq ft carpet.",
   "Choose by how long you plan to stay, not only by the budget today.",
   "Compare the all-inclusive total, not just the base rate."],
  """
<h2 id="sizes">The sizes on offer</h2>
<p>Gateway to Europe offers 2 BHK homes with a carpet area of 566 sq ft or 715 sq ft, and 3 BHK homes with 892, 1,003 or 1,098 sq ft. The gap between the largest 2 BHK and the smallest 3 BHK is only 177 sq ft, so the decision is often about layout and future needs rather than raw size. The brochure's all-inclusive prices run from ₹61 lakh for the 566 sq ft 2 BHK to ₹76 lakh for the 715 sq ft 2 BHK, and from ₹95 lakh for the 892 sq ft 3 BHK to ₹1.17 crore for the 1,098 sq ft 3 BHK (terms and conditions apply).</p>
<h2 id="two">When a 2 BHK fits</h2>
<ul>
<li>A couple or a small family living in the home themselves.</li>
<li>A first purchase where the monthly instalment matters most.</li>
<li>Buyers who want the shortest route to a ready-to-live-in flat.</li>
</ul>
<h2 id="three">When a 3 BHK fits</h2>
<ul>
<li>A family with children or elders who each need a room.</li>
<li>Households that work from home and need a dedicated study.</li>
<li>Buyers planning to stay long term, since moving later costs money and time.</li>
</ul>
<h2 id="layout">What the plans show</h2>
<p>According to the developer's plan notes, the 3 BHK layouts at 1,003 and 1,098 sq ft are two-sided open flats with a parallel kitchen, an L-shaped living and dining area and a walk-in wardrobe. The smallest 2 BHK has an L-shaped kitchen platform, a rectangular living and dining space and an extra wardrobe niche. Open each drawing on the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans page</a> and judge the furniture fit yourself.</p>
<h2 id="long">Think five years ahead</h2>
<p>A home is easiest to live in when it fits the household you will have, not only the one you have today. If a parent may move in, if you expect a child, or if you will work from home, the extra bedroom of a 3 BHK is used every day. If you are likely to move within a few years, a compact 2 BHK may be simpler to sell or rent out. Neither is automatically the better investment, so decide on how you will live in it.</p>
<h2 id="decide">How to decide</h2>
<ol>
<li>Write down the number of people who will live there in five years.</li>
<li>Get the all-inclusive cost for the two sizes you are comparing.</li>
<li>Divide the extra cost by the extra carpet area to see what each additional sq ft costs.</li>
<li>Visit the sample flat or study the plan with measuring tape in hand.</li>
</ol>
<p>Ask the sales team for the current figures through the enquiry form below.</p>
""" + CTA)

g("how-to-read-a-flat-cost-sheet", "buying",
  "How to Read a Flat Cost Sheet in Pune",
  "How to read a flat cost sheet in Pune: agreement value, stamp duty, registration, GST, parking and other charges, and the questions to ask before you pay.",
  ["The cost sheet lists the agreement value and every extra on top of it.",
   "Compare the final total payable, not the rate per sq ft.",
   "Ask for the cost sheet in writing and keep it with your booking form."],
  """
<h2 id="what">What a cost sheet is</h2>
<p>A cost sheet is the developer's statement of what you will pay for a particular home. It starts with a basic price, adds the items that make up the agreement value and then adds government charges. Because projects present these lines in different orders, two cost sheets can look unlike each other even when the total is close.</p>
<h2 id="lines">The usual lines</h2>
<ul>
<li><strong>Agreement value.</strong> The price of the home as written in the agreement for sale. Check whether parking, development charges and floor-rise are inside it.</li>
<li><strong>GST.</strong> Charged on under-construction homes at the rate applicable on the date of payment.</li>
<li><strong>Stamp duty.</strong> A state charge calculated on the agreement value.</li>
<li><strong>Registration fee.</strong> A fixed charge paid when the agreement is registered.</li>
<li><strong>Other one-time charges.</strong> These may include maintenance deposits, a share or membership fee or legal charges.</li>
</ul>
<p>Percentages and limits change from time to time, so ask for the current rates and verify them with official sources.</p>
<h2 id="compare">Comparing two projects</h2>
<p>Add every line to reach a single total payable, then divide by the carpet area to get a cost per sq ft. Use carpet area for both projects, because some projects quote on saleable or built-up area, which is larger.</p>
<h2 id="mistakes">Common mistakes</h2>
<ul>
<li>Comparing a rate per sq ft that is quoted on different areas. Always ask which area the rate applies to.</li>
<li>Forgetting one-time charges that are not in the agreement value, such as deposits and membership fees.</li>
<li>Assuming a verbal discount will appear in the agreement. If it is not written, it is not guaranteed.</li>
<li>Paying a booking amount before reading the payment schedule and the cancellation terms.</li>
</ul>
<h2 id="ask">Questions to ask</h2>
<ol>
<li>What is the all-inclusive price for my chosen unit and floor?</li>
<li>Is the parking price included, and how many spaces do I get?</li>
<li>What is the payment schedule and is it linked to construction stages?</li>
<li>Which launch offers apply, and are they in writing?</li>
</ol>
<p>For Gateway to Europe, ask for the cost sheet using the form on the <a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">price list page</a>. Keep the sheet with your booking form and compare it line by line with the final agreement, because any difference should be explained before you pay.</p>
""" + CTA)

g("newly-launched-flat-buying-checklist", "buying",
  "Buying a Newly Launched Flat: Checklist",
  "A practical checklist for buying a newly launched flat in Pune: RERA, approvals, the agreement, payments and site visit, with what to ask the sales team.",
  ["Verify the RERA registration and the approvals before paying any booking amount.",
   "Read the draft agreement and the payment schedule in full.",
   "Visit the site, ask about phases and compare the all-inclusive cost."],
  """
<h2 id="why">Why launch-stage buying needs extra care</h2>
<p>When a project is newly launched, the building is mostly a plan. You are buying on the strength of drawings, a brochure and the promoter's record, so the paperwork matters more than it does for a ready home. The upside can be a wider choice of floors and units and early offers; the risk is that you are relying on promises. A short, disciplined checklist protects you, and it takes less than an afternoon to complete. Treat any item you cannot tick as a reason to pause, not as a detail to settle later.</p>
<h2 id="before">Before you pay anything</h2>
<ol>
<li>Ask for the RERA registration number in writing and check it on the MahaRERA website. Our <a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA guide</a> lists the steps.</li>
<li>Confirm the promoter's name on the RERA page matches the name on the booking form.</li>
<li>Ask for the sanctioned plans and check that the carpet area of your unit matches the brochure.</li>
<li>Ask for the all-inclusive cost sheet and keep a copy. See <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a cost sheet</a>.</li>
</ol>
<h2 id="agreement">The agreement for sale</h2>
<p>Read every clause before you sign. Look for the declared completion date, the delay terms, the payment schedule, what happens if you cancel, and the list of amenities and specifications. If a verbal promise matters to you, such as a parking space or a discount, make sure it is written into the agreement.</p>
<h2 id="payments">Payments</h2>
<ul>
<li>Pay only to the account named in the agreement and on the RERA page.</li>
<li>Prefer payments linked to construction stages over large upfront amounts.</li>
<li>Keep receipts for every payment, and check that each one shows your unit number.</li>
</ul>
<h2 id="visit">Your site visit</h2>
<p>Visit the location and the sales office. Walk around the neighbourhood at different hours and read <a href="/blog/locality/living-in-charholi-pune/">our guide to living in Charholi</a> before you go. Ask which towers are being built first, which amenities arrive with each phase, and how the sales team handles changes to plans.</p>
<h2 id="compare">Comparing with other projects</h2>
<p>Compare homes on carpet area, total payable, the promoter's delivery record and the stage of approvals. A lower price with a weaker track record or a later completion date may cost more in the long run. For the home sizes at Gateway to Europe, see <a href="/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a>.</p>
""" + CTA)

g("2-bhk-flats-in-charholi-pune", "project",
  "2 BHK Flats in Charholi, Pune: Sizes and Prices",
  "2 BHK flats at Gateway to Europe, Charholi: 566 and 715 sq ft carpet, all-inclusive from ₹61 lakh, floor plans, who they suit and how to compare.",
  ["Two 2 BHK layouts: 566 sq ft (₹61 lakh) and 715 sq ft (₹76 lakh), all-inclusive.",
   "Terms and conditions apply and prices are subject to change.",
   "Compare carpet area and total payable, not just the headline price."],
  "@@SIZE2@@")

g("3-bhk-flats-in-charholi-pune", "project",
  "3 BHK Flats in Charholi, Pune: Sizes and Prices",
  "3 BHK flats at Gateway to Europe, Charholi: 892, 1,003 and 1,098 sq ft carpet, all-inclusive from ₹95 lakh, floor plans and how to compare.",
  ["Three 3 BHK layouts: 892 sq ft (₹95 lakh), 1,003 sq ft (₹1.07 crore) and 1,098 sq ft (₹1.17 crore).",
   "The larger plans are two-sided open flats with a walk-in wardrobe.",
   "Terms and conditions apply and prices are subject to change."],
  "@@SIZE3@@")


CATS = {
    "project": ("gateway-to-europe", "Project pages", "Price list, floor plans, RERA details, amenities and overview for Gateway to Europe, Charholi."),
    "locality": ("locality", "Locality guides", "Connectivity, schools, hospitals and daily life around Charholi, Pune."),
    "buying": ("buying-guides", "Buying guides", "How to compare homes, read a cost sheet and decide between 2 BHK and 3 BHK."),
}
