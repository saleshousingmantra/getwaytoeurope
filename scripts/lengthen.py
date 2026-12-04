#!/usr/bin/env python3
"""Adds fact-bound sections to pages that were under 500 words (checklist threshold). Idempotent: the block is wrapped in
<!--ext-->...<!--/ext--> and replaced on each run. retrofit.py calls it LAST so regenerated pages keep it.
Rules: no price, date, review, RERA number or distance that is not already on the site. Figures marked 'our arithmetic' are computed from listed prices."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = {}
P = "/blog/gateway-to-europe/gateway-to-europe-"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


EXTRA["blog/gateway-to-europe/gateway-to-europe-price-list"] = f"""
<h2 id="step-up">What each step up in size costs</h2>
<p>Our arithmetic on the listed prices: the 715 sq ft 2 BHK costs about ₹15 lakh more than the 566 sq ft one for 149 sq ft more carpet area, the 892 sq ft 3 BHK about ₹19 lakh more than the 715 sq ft 2 BHK, the 1,003 sq ft 3 BHK about ₹12 lakh more than the 892 sq ft, and the 1,098 sq ft about ₹10 lakh more again. Because the rate per sq ft of carpet area stays close to ₹10,650 to ₹10,780 across sizes, you pay roughly in proportion to the space you get.</p>
<h2 id="to-ask">Ask what is inside the all-inclusive price</h2>
{ul(["Does it include parking, and how many spaces?", "Are GST, stamp duty and registration included, and at what rates?", "Are the maintenance deposit and club charges included?", "Does the launch offer reduce the price, and until when?", "Which floors and towers carry a premium?"])}
<h2 id="plan-pay">Plan the payment</h2>
<p>Ask for the payment schedule and what each stage is linked to. Test the monthly instalment on the <a href="/home-loan-emi-calculator/">EMI calculator</a>, and add the costs after possession, such as interiors and moving, using the <a href="/total-flat-cost-calculator/">total cost calculator</a>.</p>"""

EXTRA["blog/gateway-to-europe/gateway-to-europe-amenities"] = f"""
<h2 id="priorities">Pick the amenities you will use</h2>
<p>With more than 50 listed, no household uses them all. Choose the five you expect to use most, such as the pool, the gym, the children's play areas, the senior zone or the mini theatre, and ask about those first: where they are, when they open and what they cost to use.</p>
<h2 id="by-household">By household</h2>
{ul(["Families with young children: the crèche, the treehouse play zone, the bridge and play area and the kids' pool.", "Senior residents: the senior lounge and zone, the temple, the seating and pergola area and the fountain area.", "Fitness-minded residents: the gym zones, yoga and Zumba room, sauna and steam, and the courts.", "Pet owners: the pet park, so ask about rules for pets in lifts and common areas.", "Working residents: the business centre and the guest suites."])}
<h2 id="costs">Who pays for the running</h2>
<p>A four-level clubhouse with a pool, sauna and gaming areas needs staff, power and cleaning. These costs normally return to residents as maintenance, so ask for the expected charge per sq ft and what it covers before you compare projects on the length of the list.</p>
<h2 id="ready">When they will be ready</h2>
<p>Renders show a finished project. Ask which amenities, and which levels of The Club, will be ready at possession, and read the <a href="{P}floor-plans/">floor plans</a> and the <a href="{P}pune-overview/">overview</a> for the layout.</p>"""

EXTRA["blog/gateway-to-europe/gateway-to-europe-floor-plans"] = f"""
<h2 id="read-plan">Reading a plan in five steps</h2>
{ol(["Find the tower group and floor so you know which plan applies.", "Read the carpet area and compare it with the price list.", "Walk in from the entrance and note what you meet first.", "Check door and window positions, and how the bedrooms and bathrooms relate.", "Place your largest furniture on the plan at the same scale."])}
<h2 id="which-size">Which size suits whom</h2>
<p>The 566 sq ft 2 BHK suits a first home or a couple, and the 715 sq ft gives more living space. The 892 sq ft 3 BHK suits a growing family, and the 1,003 and 1,098 sq ft plans add the walk-in wardrobe and longer bedrooms listed by the developer. See the <a href="/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK against 3 BHK guide</a>.</p>
<h2 id="tower-groups">Ask about your tower group</h2>
<p>With three typical floor plans for eight towers, ask which plan your tower uses, how many homes share each lift lobby and which way your living room and bedrooms face. Ask for the plan of the exact unit with its flat number and keep it with your booking papers.</p>"""

EXTRA["blog/gateway-to-europe/gateway-to-europe-rera-details"] = f"""
<h2 id="until">Until the number is confirmed</h2>
<p>We do not print a registration number that the developer has not confirmed to us. Ask the sales team for it in writing, then check it on the MahaRERA website yourself, and match the promoter name, the address and the declared completion date with what you were told. Do not pay a booking amount until you have verified it.</p>
<h2 id="read">What to read on the project page</h2>
{ol(["The promoter's name, which should be Jhamtani Group or its registered entity.", "The location, which should match Pathare Chowk, Charholi.", "The number of towers and units registered, compared with the eight towers A to H.", "The declared completion date and any extension.", "The designated bank account for buyers' payments.", "Any complaints or orders recorded."])}
<h2 id="phases">Phases and towers</h2>
<p>Large projects are sometimes registered in phases. Ask whether the number covers the tower you are considering, and if not, ask for the number that does. Read the <a href="/gateway-to-europe-possession-date/">possession date guide</a> next.</p>"""

EXTRA["blog/gateway-to-europe/gateway-to-europe-pune-overview"] = f"""
<h2 id="use">How to use this overview</h2>
<p>Read the snapshot, then pick the three things that matter most to your household, such as the commute, the budget and the home type. Use the <a href="{P}price-list/">price list</a> for the budget, the <a href="{P}floor-plans/">floor plans</a> for the home and the <a href="/blog/locality/living-in-charholi-pune/">locality guide</a> for the area.</p>
<h2 id="status">A newly launched project</h2>
<p>The project is newly launched and its registration number is not yet published here, so plans and prices are indicative and may change. Read the <a href="/blog/buying-guides/newly-launched-flat-buying-checklist/">launch checklist</a> before you pay anything.</p>
<h2 id="questions">Questions for the sales team</h2>
{ul(["Which tower and floor are the units I am considering on?", "Which amenities are ready at possession?", "What is the declared possession date for my tower?", "What is the payment schedule and what does the token adjust against?"])}"""

EXTRA["blog/gateway-to-europe/2-bhk-flats-in-charholi-pune"] = f"""
<h2 id="choose">Choosing between the two</h2>
<p>The 566 sq ft plan keeps the entry price lowest at ₹61 lakh and suits a couple or a first purchase. The 715 sq ft plan, at ₹76 lakh, adds living space for a small family or a work-from-home corner. Our arithmetic shows the rate per sq ft of carpet area is close between them, so decide by space and budget, not by rate.</p>
<h2 id="checks">Before you decide</h2>
{ul(["Ask for the plan of the exact unit and compare room sizes with your furniture.", "Check the total payable, not only the listed price.", "Test the EMI on the <a href='/home-loan-emi-calculator/'>calculator</a>.", "Read the <a href='/blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/'>2 BHK against 3 BHK guide</a> if you are unsure."])}"""

EXTRA["blog/gateway-to-europe/3-bhk-flats-in-charholi-pune"] = f"""
<h2 id="choose">Choosing among the three</h2>
<p>The 892 sq ft plan, at ₹95 lakh, is the entry to the 3 BHK range. The 1,003 sq ft and 1,098 sq ft plans add the features the developer notes for the larger layouts: two-sided open flats, a parallel kitchen, an L-shaped living and dining area, a walk-in wardrobe and bedrooms longer than 13 ft. Decide whether those features are worth the extra ₹12 lakh and ₹22 lakh over the smallest plan (our arithmetic).</p>
<h2 id="family">Think about the household</h2>
{ul(["A child's room and a room for a visiting parent or a study.", "Storage, since a walk-in wardrobe changes how bedrooms are used.", "Light and ventilation in a two-sided open layout.", "The monthly cost: test it on the <a href='/home-loan-emi-calculator/'>EMI calculator</a>."])}"""

EXTRA["blog/locality/schools-and-colleges-near-charholi"] = """
<h2 id="shortlist">Build a shortlist in three steps</h2>
""" + ol(["Decide the board and the grades you need.", "Mark each school on a map and test the route at school-run hours.", "Call or visit and ask about fees, admission, the bus and any waiting list."]) + """
<h2 id="admission-timing">Admission timing</h2>
<p>Admission dates, age cut-offs and fees change every year and differ between schools, so ask each school office for the current rules. Living nearby does not guarantee a seat, so do this before you book if schooling drives your move.</p>
<h2 id="visit">What to see on a visit</h2>
""" + ul(["Classrooms, playground and sports facilities.", "How children are dropped and collected, and how safe that area is.", "School bus routes and timings from Charholi, and the cost.", "How the school communicates with parents."]) + """
<p>The names come from the developer's location map, so confirm the board and details with each school.</p>"""

EXTRA["blog/locality/hospitals-and-shopping-near-charholi"] = """
<h2 id="levels">Plan for two levels of care</h2>
<p>Separate everyday care from emergencies. The nearby hospitals listed within about 2 km suit routine visits, and the ones further out suit serious events. Decide which hospital your family would go to in an emergency before you need it, and check the route at different hours.</p>
<h2 id="paperwork">Keep the paperwork ready</h2>
""" + ul(["Check which hospitals accept your health insurance for cashless claims.", "Save the hospital, ambulance and family doctor numbers on every phone at home.", "Keep medical records and insurance cards together.", "Ask the society how an ambulance gets access to the tower at night."]) + """
<h2 id="shopping">Shopping routine</h2>
<p>Daily needs are best found within a few minutes of home, while a mall is a weekend trip. Check which store is on your route home from work, and which apps deliver to the address at the time you visit.</p>"""

EXTRA["blog/locality/living-in-charholi-pune"] = """
<h2 id="who">Who the location suits</h2>
<p>The brochure marks Charholi between Dhanori, Wagholi, Dighi and Pimpri Chinchwad, so it may suit households whose work or family is in those areas. If your commute is to the west of Pune, test it carefully, because distances in Pune do not reflect travel times.</p>
<h2 id="locality-visit">What to do on a locality visit</h2>
""" + ul(["Drive from Pathare Chowk to your workplace at your usual hour.", "Visit a school, a clinic and a grocery shop you would use.", "Ask residents about water supply and power cuts.", "Check the area at night and on a weekend."]) + """
<h2 id="more">More about the area</h2>
<p>Read the guides to <a href="/blog/locality/schools-and-colleges-near-charholi/">schools</a>, <a href="/blog/locality/hospitals-and-shopping-near-charholi/">hospitals and shopping</a> and <a href="/blog/locality/charholi-connectivity-airport-ring-road-metro/">connectivity</a>.</p>"""

EXTRA["blog/locality/charholi-connectivity-airport-ring-road-metro"] = """
<h2 id="test-times">Test the times yourself</h2>
<p>The brochure's times are approximate and vary with traffic. Open a live map at the hour you would travel, from Pathare Chowk to your workplace, and note the minutes on three different days. Include the return journey, which is often slower.</p>
<h2 id="upcoming">Upcoming items</h2>
<p>The Ring Road and the metro are described as proposed or upcoming. Rely on announcements from the official authorities for what is open today, because only what is operating counts when you move in.</p>
<h2 id="questions">Questions to settle on site</h2>
""" + ul(["How does the project entrance connect to the main road?", "What is the traffic at the nearest junction at 9 am and 6 pm?", "Which bus routes serve the area, and how often do they run?", "Where do autos and shared vehicles wait?"])

EXTRA["blog/buying-guides/2-bhk-vs-3-bhk-in-charholi"] = """
<h2 id="five-years">Think five years ahead</h2>
<p>List who will live in the home in five years. If a child may need a room or a parent may move in, a 3 BHK avoids a second move. If the household is stable, a 2 BHK keeps the loan and the EMI lower. Compare per sq ft of carpet area as well as the total.</p>
<h2 id="afford">Test affordability, not eligibility</h2>
<p>A bank may offer more than you can repay comfortably. Use the <a href="/home-loan-emi-calculator/">EMI calculator</a> for each option and see what share of your income the EMI takes. Keep a reserve for maintenance and a gap in income.</p>
<h2 id="visit">Look at both</h2>
<p>Read the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans</a>, stand in the rooms if a sample is available and picture your routine.</p>"""

EXTRA["blog/buying-guides/how-to-read-a-flat-cost-sheet"] = """
<h2 id="record">Keep a record</h2>
<p>Take a photograph of every page of the cost sheet you are shown and note who gave it to you and on what date. If a figure changes later, you can show which line moved, and ask the sales team to explain it in writing.</p>
<h2 id="compare-sheets">Comparing two sheets</h2>
<p>Put the two sheets side by side, list each line and divide each total by the carpet area. The lower figure gives more space for the money. Ask each sales team to explain any line the other sheet does not have.</p>
<h2 id="missing">Lines that may be missing</h2>
""" + ul(["Maintenance deposit and the first year's maintenance.", "Parking, which may be a separate charge.", "Club and amenity membership.", "Legal and documentation fees.", "Loan processing fees if you borrow."]) + """
<p>Use the <a href="/total-flat-cost-calculator/">total cost calculator</a> to add the lines yourself.</p>"""

EXTRA["blog/buying-guides/newly-launched-flat-buying-checklist"] = """
<h2 id="after">After you tick the boxes</h2>
<p>Keep a folder with the brochure, the cost sheet, the draft agreement and every receipt. Before you sign, ask a property lawyer to read the agreement, and compare the area, price, payment schedule and possession date in it with what you were told. If anything differs, ask for a corrected copy.</p>
<h2 id="mistakes">Common mistakes</h2>
""" + ul(["Paying a booking amount before verifying the registration.", "Comparing on a rate per sq ft of a larger area rather than carpet area.", "Forgetting costs after possession, such as interiors and maintenance.", "Not asking for refund terms in writing."])

EXTRA["total-flat-cost-calculator"] = """
<h2 id="steps">How to use the calculator step by step</h2>
""" + ol(["Get the cost sheet for the exact unit in writing.", "Type each line into its own field and leave a field empty if it does not apply.", "Enter the carpet area so that the per sq ft figure uses carpet area.", "Compare the total with your budget and with the loan you can raise."]) + """
<h2 id="why">Why the total matters more than the base price</h2>
<p>A lower base price can hide higher parking, club or deposit charges, while a higher one may include them. Adding every line gives a total payable that you can compare across projects, and dividing it by carpet area gives a rate that is easier to compare than a headline rate.</p>
<h2 id="after-possession">Costs after possession</h2>
<p>The calculator covers payments to the developer and the government. Plan separately for interiors, moving, furniture and monthly maintenance, and remember processing fees if you take a loan.</p>
<h2 id="compare-two">Comparing two projects</h2>
<p>Run the calculator once for each project using that project's own cost sheet and write down the total and the total per sq ft of carpet area. Ask each sales team why the numbers differ, which is often because one includes items that the other charges separately.</p>
<h2 id="record">Keep a record</h2>
<p>Take a screenshot with the date and keep it with your cost sheet. If a figure changes later you can see which line moved. Next, use the <a href="/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

EXTRA["home-loan-emi-calculator"] = """
<h2 id="example">A worked example</h2>
<p>As our own illustration, take a loan of ₹64 lakh at 9% a year for 20 years. The monthly rate is 0.75% and there are 240 instalments, which gives an EMI of about ₹57,580, a total repayment of about ₹1.38 crore and about ₹74 lakh of interest. This is an illustration, not an offer.</p>
<h2 id="tenure">What tenure does</h2>
<p>A longer tenure lowers the EMI and raises the total interest. Try 15, 20 and 25 years and find where the EMI is comfortable without making the total too large. Ask whether your bank charges for part prepayment.</p>
<h2 id="rate">What a rate change does</h2>
<p>On a floating-rate loan the rate can move. Test the EMI at a rate one or two points higher than today's and check that you can still pay it. If you cannot, borrow less or pay more upfront.</p>
<h2 id="beyond">Beyond the EMI</h2>
<p>Maintenance, parking and utilities come on top of the EMI. Read the <a href="/home-loan-checklist-for-new-flat/">home loan checklist</a> and the <a href="/total-flat-cost-calculator/">total cost calculator</a>.</p>"""

EXTRA["home-loan-checklist-for-new-flat"] = """
<h2 id="sequence">A sensible sequence</h2>
""" + ol(["Check your credit score and clear any overdue dues.", "Ask two or three banks for in-principle eligibility.", "Choose the home and confirm the project is approved by your bank.", "Pay the token only after you have the cost sheet and the refund terms.", "Sign the agreement after a lawyer has read it, then submit the loan papers.", "Track each disbursement against the construction stage."]) + """
<h2 id="mistakes">Common mistakes</h2>
""" + ul(["Taking the maximum loan offered rather than what you can service comfortably.", "Ignoring the processing fee and prepayment terms when comparing rates.", "Forgetting that rent and EMI may overlap if possession is delayed.", "Not reading the sanction letter before accepting it."]) + """
<h2 id="after">After the loan is sanctioned</h2>
<p>Keep copies of every sanction letter, receipt and statement, and set a reminder for the date the full EMI starts. Test your numbers on the <a href="/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

EXTRA["gateway-to-europe-site-visit-guide"] = """
<h2 id="after-visit">After the visit</h2>
<p>Within a day, write down what you saw, what you were told and what you still need. Compare the cost sheet with the <a href="/blog/gateway-to-europe/gateway-to-europe-price-list/">price list</a> and the plan with the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans</a>. Anything that does not match is a question for the sales team.</p>
<h2 id="carry">What to carry</h2>
""" + ul(["A notebook or phone for notes and photographs.", "Your budget and approximate loan eligibility.", "A measuring tape or the dimensions of your main furniture.", "A printed list of your questions."]) + """
<h2 id="second">Why a second visit helps</h2>
<p>A first visit is often guided and brief. A second visit at a different hour shows traffic, noise and light as you would live with them. Walk to the nearest bus stop or shop and stand at Pathare Chowk at rush hour.</p>
<h2 id="plan-with-family">Plan it with the family</h2>
<p>Agree beforehand on the three things that matter most, and decide that nobody signs or pays on the day.</p>"""

EXTRA["gateway-to-europe-location-map"] = """
<h2 id="route-test">A simple route test</h2>
<p>Pick the three places you will go most often, such as your workplace, a school or hospital and a market. Open each on the map from the project, set the departure time you would really leave, and note the journey time on a weekday morning, a weekday evening and a weekend. Do it again on the day you visit.</p>
<h2 id="walk">Walk the area</h2>
""" + ul(["Walk from the entrance to the nearest shop and bus stop.", "Note street lighting, footpaths and crossings.", "Look at what is being built on neighbouring plots.", "Stand at Pathare Chowk at rush hour and watch the traffic."]) + """
<h2 id="residents">Ask nearby residents</h2>
<p>People who already live nearby can tell you about water supply, power cuts, flooding in the monsoon and noise. Their answers are worth more than any map.</p>"""

EXTRA["gateway-to-europe-brochure"] = """
<h2 id="order">Read the brochure in this order</h2>
""" + ol(["The disclaimer, to see what the developer does not promise.", "The area table, to see which areas are carpet and which are larger.", "The amenity list, to see which are marked as later phases.", "The specifications, to see brand names or only categories.", "The RERA number, which you should verify on the official site."]) + """
<h2 id="vs-agreement">Brochure versus agreement</h2>
<p>A brochure is marketing material. The agreement for sale is the document that binds both sides, so every figure you care about should appear in it. Compare the two line by line before signing.</p>
<h2 id="save">Keep a dated copy</h2>
<p>Save the version you received and note the date. If a later version changes a number, you can ask why.</p>"""

EXTRA["gateway-to-europe-possession-date"] = """
<h2 id="tower-wise">Tower-wise dates</h2>
<p>With eight towers, completion often happens tower by tower. Ask for the declared date for the tower you are considering, and which amenities and which levels of The Club will be ready then. A date for the first tower does not tell you when yours will be ready.</p>
<h2 id="request">What to request in writing</h2>
""" + ul(["The declared possession date and any extension recorded.", "The compensation clause for delay in the agreement.", "The expected date of the occupation certificate.", "The amenities that will be ready at handover."]) + """
<h2 id="buffer">Plan a buffer</h2>
<p>Plan finances as if possession could be later than declared, keep rent money for extra months and avoid ending your lease too early. See the <a href="/blog/gateway-to-europe/gateway-to-europe-rera-details/">RERA details</a>.</p>"""

EXTRA["gateway-to-europe-reviews-is-it-worth-buying"] = """
<h2 id="scorecard">Make a simple scorecard</h2>
<p>Score each project on the same points: a verifiable RERA registration, the total cost per sq ft of carpet area, the location for your commute, amenities ready at handover, the developer's record and the clarity of the agreement. Give each a score from 1 to 5 and add them up, adjusting the weights to your priorities.</p>
<h2 id="where">Where to look for information</h2>
""" + ul(["The MahaRERA website for registration, updates and complaints.", "Completed projects by Jhamtani Group, visited in person.", "Residents of nearby buildings and independent local brokers.", "Court and consumer forum records, which a lawyer can search for you."]) + """
<h2 id="no-verdict">We do not give a verdict</h2>
<p>Whether a project is worth buying depends on your budget, timeline and risk appetite. The <a href="/gateway-to-europe-possession-date/">possession date guide</a> helps you form your own view.</p>"""

EXTRA["carpet-area-vs-built-up-vs-super-built-up"] = """
<h2 id="method">A quick comparison method</h2>
<p>Take two offers and divide each total payable by the carpet area on the agreement. The lower figure gives more usable space for the money. Do not use the super built-up area, because its share of common areas differs between projects.</p>
<h2 id="rera-carpet">The RERA carpet area</h2>
<p>RERA defines carpet area as the net usable floor area, so a registered project should state the carpet area for each unit. Ask for the figure in the agreement and compare it with the brochure.</p>
<h2 id="next">Next steps</h2>
<p>See the <a href="/blog/gateway-to-europe/gateway-to-europe-floor-plans/">floor plans</a> and the <a href="/total-flat-cost-calculator/">total cost calculator</a>.</p>"""

for _slug, _t in {"flats-in-charholi": "Charholi", "flats-in-pune": "Pune", "flats-under-80-lakh-in-charholi": "a budget under ₹80 lakh", "flats-under-1-2-crore-in-charholi": "a budget under ₹1.2 crore"}.items():
    EXTRA[_slug] = """
<h2 id="shortlist-method">A shortlist method for """ + _t + """</h2>
""" + ol(["Write your budget as a total payable figure, not a base price.", "List the carpet area you need and the bedrooms.", "Mark the three places you travel to most and test each route at your usual hour.", "Ask each project for a written cost sheet and compare the total per sq ft of carpet area.", "Visit your two best options twice, once with the sales team and once without."]) + """
<h2 id="before-paying">Before paying anything</h2>
<p>Verify the RERA registration, read the draft agreement and ask for refund terms in writing. A token paid in a hurry is the most common cause of regret. Use the <a href="/home-loan-emi-calculator/">EMI calculator</a> and the <a href="/gateway-to-europe-site-visit-guide/">site visit guide</a>.</p>"""

EXTRA["total-flat-cost-calculator"] += """
<h2 id="example-sheet">An example of how to fill it</h2>
<p>Suppose a cost sheet shows an agreement value, GST, stamp duty and registration. Type each into its own field exactly as printed. If a line has no field, such as a legal fee, add it to the nearest field and note it. The total updates as you type, and you can change one line at a time to see how much it matters.</p>"""
EXTRA["home-loan-emi-calculator"] += """
<h2 id="read-result">How to read the result</h2>
<p>The monthly EMI is what you would pay each month, the total interest is what the loan costs over its life, and the income figure shows the take-home pay a lender applying a common rule of thumb might look for. Use all three together, and remember that other loans and fixed commitments reduce what you can comfortably borrow.</p>"""
EXTRA["blog/gateway-to-europe/2-bhk-flats-in-charholi-pune"] += """
<h2 id="visit">On a visit</h2>
<p>Ask for the plan of the exact unit with its flat number, and check the tower group and floor. The developer notes an L-shaped kitchen platform and an extra wardrobe niche in the 566 sq ft plan, so look at how that works for your storage. Keep the plan with your booking papers.</p>"""
EXTRA["blog/gateway-to-europe/3-bhk-flats-in-charholi-pune"] += """
<h2 id="visit">On a visit</h2>
<p>Ask for the plan of the exact unit with its flat number, and check which direction the living room and bedrooms face. For the larger plans, ask how the two-sided openings work in your tower group, and keep the plan with your booking papers.</p>"""
EXTRA["home-loan-checklist-for-new-flat"] += """
<h2 id="copies">Keep copies together</h2>
<p>Make a folder with copies of identity, address and income documents, the cost sheet, the booking receipt and the agreement. Banks ask for them more than once, and having them ready speeds up the sanction.</p>"""
EXTRA["gateway-to-europe-location-map"] += """
<h2 id="record">Record your tests</h2>
<p>Write each journey time in a note with the date and hour. After a few trips you have a realistic picture that you can compare with another project on the same basis.</p>"""
EXTRA["gateway-to-europe-site-visit-guide"] += """
<h2 id="photos">Take photographs</h2>
<p>Photograph the model flat, the sales gallery boards and the site with the date, so you can compare them later with what is built. Note who told you what, and ask for any figure shown on a screen in writing.</p>"""


def apply(path, html):
    f = os.path.join(ROOT, path, "index.html")
    if not os.path.exists(f):
        print("missing", path)
        return False
    s = open(f, encoding="utf8").read()
    s = re.sub(r"\n?<!--ext-->.*?<!--/ext-->", "", s, flags=re.S)
    block = "\n<!--ext-->" + html + "<!--/ext-->\n"
    m = re.search(r'\n?<h2 class="relh">', s) or re.search(r'\n?<div class="helpful">', s)
    if not m:
        ms = list(re.finditer(r'<p class="soft-cta">', s))
        m = ms[-1] if ms else None
    if not m:
        print("no anchor", path)
        return False
    s = s[:m.start()] + block + s[m.start():]
    open(f, "w", encoding="utf8").write(s)
    return True


def main():
    n = sum(apply(p, h) for p, h in EXTRA.items())
    print("lengthened pages:", n, "of", len(EXTRA))


if __name__ == "__main__":
    main()
