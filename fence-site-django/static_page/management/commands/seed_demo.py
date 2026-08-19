"""Seed demo marketing content: services, gallery, areas, testimonials, etc."""

from django.core.management.base import BaseCommand

from locations.models import Location
from projects.models import Project
from services.models import Service, ServiceCategory, ServiceFAQ
from static_page.models import AboutPage, ProcessStep, TeamMember, Testimonial, WhyChooseUs

# Parent categories (at least 3)
SERVICE_CATEGORIES = [
    {
        "slug": "residential-services",
        "name": "Residential Services",
        "short_description": (
            "Fence options for homes and yards across North Alabama — privacy, curb appeal, "
            "and HOA-friendly styles built for local weather."
        ),
        "sort_order": 10,
    },
    {
        "slug": "commercial-services",
        "name": "Commercial Services",
        "short_description": (
            "Durable perimeter systems for businesses, lots, and multi-unit properties — "
            "security, access control, and fast repairs."
        ),
        "sort_order": 20,
    },
    {
        "slug": "gate-services",
        "name": "Gate Services",
        "short_description": (
            "Walk gates, driveway gates, and custom entries matched to your fence — "
            "solid hardware, clean lines, and everyday reliability."
        ),
        "sort_order": 30,
    },
]

# Child services under each parent category
SERVICES = [
    # —— Residential ——
    {
        "category_slug": "residential-services",
        "slug": "wood-fencing",
        "name": "Wood Fencing",
        "badge": "Popular",
        "short_description": (
            "Privacy, picket, and post-and-rail styles with classic curb appeal "
            "for Alabama yards."
        ),
        "overview": (
            "Wood fencing is the classic choice for Alabama homes — warm, customizable, "
            "and built for real privacy. We install board-on-board, shadowbox, picket, "
            "and post-and-rail styles using quality lumber that stands up to humidity, "
            "heat, and seasonal storms.\n\n"
            "Whether you want a tall backyard screen, a picket front that fits the "
            "neighborhood, or a rustic rail along a property line, we help you pick "
            "height, board pattern, and stain. Posts are set true and the run is kept "
            "straight so it looks right from the street.\n\n"
            "Ask about staining or sealing at install. A good finish protects the wood "
            "and keeps color even through North Alabama summers."
        ),
        "best_for": "Backyard privacy · pets · property lines",
        "features": "High privacy\nCustom styles\nStain options",
        "form_service_key": "wood",
        "sort_order": 10,
        "show_on_home": True,
        "best_for_items": (
            "Backyard privacy | Secluded outdoor living and neighbor screening.\n"
            "Property boundaries | Clear lines for homes, driveways, and shared lots.\n"
            "Pets & kids | Safe, contained yards for everyday use."
        ),
        "body": "",  # long guide is set in admin / update_wood_article → Service.body
    },
    {
        "category_slug": "residential-services",
        "slug": "vinyl-fencing",
        "name": "Vinyl Fencing",
        "short_description": (
            "Clean modern look with minimal upkeep — resists fading and peeling. "
            "HOA-friendly styles available."
        ),
        "overview": (
            "Vinyl fencing delivers a clean, finished look without yearly staining. "
            "It resists fading, cracking, and peeling, which makes it a favorite for "
            "busy homeowners and HOA communities across Huntsville and Madison.\n\n"
            "We install privacy, semi-privacy, and picket vinyl in the colors and "
            "profiles that match your home. Panels stay bright with simple soap-and-water "
            "cleaning, and the lines stay sharp season after season.\n\n"
            "If you want curb appeal with almost no upkeep, vinyl is the low-maintenance "
            "upgrade that still feels custom once it is sized to your lot."
        ),
        "best_for": "Low maintenance · HOAs · long-term look",
        "features": "Low maintenance\nColor options\nLong lasting",
        "form_service_key": "vinyl",
        "sort_order": 20,
        "show_on_home": True,
        "body": """
<h2>Residential Vinyl Fencing</h2>
<p>Vinyl delivers a polished look without annual staining — ideal for busy homeowners and HOAs.</p>
""".strip(),
        "best_for_items": (
            "HOA communities | Clean profiles that meet common guidelines.\n"
            "Busy homeowners | Minimal yearly maintenance."
        ),
    },
    {
        "category_slug": "residential-services",
        "slug": "aluminum-ornamental",
        "name": "Aluminum & Ornamental",
        "short_description": (
            "Elegant, rust-resistant fencing that keeps views open while defining "
            "your property."
        ),
        "overview": (
            "Aluminum and ornamental fencing blend durability with a refined look. "
            "Powder-coated panels resist rust and stay sharp in Alabama weather, "
            "without the heavy maintenance of painted iron.\n\n"
            "These fences keep views open while clearly marking the property — ideal "
            "for front yards, pool perimeters, and decorative street-facing runs. "
            "We help you choose height, picket spacing, and color so it complements "
            "the house rather than competing with it.\n\n"
            "Pair aluminum with a matching walk or driveway gate for a finished "
            "entry that still feels light and welcoming."
        ),
        "best_for": "Front yards · decorative · curb appeal",
        "features": "Rust resistant\nPremium look\nLow maintenance",
        "form_service_key": "aluminum",
        "sort_order": 30,
        "show_on_home": True,
        "body": """
<h2>Residential Aluminum Fencing</h2>
<p>Aluminum brings curb appeal without heavy maintenance for front yards and open boundaries.</p>
""".strip(),
        "best_for_items": (
            "Front yards | Elegant street-facing style.\n"
            "Low upkeep | Powder-coated finishes that resist rust."
        ),
    },
    {
        "category_slug": "residential-services",
        "slug": "privacy-fencing",
        "name": "Privacy Fencing",
        "short_description": (
            "Full-height wood or vinyl to block neighbors and create private outdoor living space."
        ),
        "overview": (
            "Privacy fencing is built to screen the yard — neighbors, streets, and "
            "passersby stay out of view so patios, pools, and backyards feel like "
            "your own. We install full-height wood or vinyl in the style that fits "
            "your lot and any HOA rules.\n\n"
            "Board-on-board and solid vinyl give maximum screening. Shadowbox and "
            "spaced designs add airflow while still blocking most of the view. We "
            "set height, gates, and corners so the fence works with slope and "
            "existing landscaping.\n\n"
            "If seclusion is the goal, we will walk the line with you and recommend "
            "the material that lasts in North Alabama without looking like a stockade."
        ),
        "best_for": "Backyards · patios · pools · seclusion",
        "features": "Max privacy\nWood or vinyl\nCustom height",
        "form_service_key": "wood",
        "sort_order": 40,
        "show_on_home": False,
        "body": """
<h2>Residential Privacy Fencing</h2>
<p>Tall wood or vinyl systems for secluded backyards, patios, and pools.</p>
""".strip(),
        "best_for_items": (
            "Backyards | Full screening from neighbors.\n"
            "Pools & patios | Private outdoor living."
        ),
    },
    # —— Commercial ——
    {
        "category_slug": "commercial-services",
        "slug": "chain-link",
        "name": "Chain Link Fencing",
        "short_description": (
            "Cost-effective security for large areas. Galvanized or coated options "
            "for commercial sites."
        ),
        "overview": (
            "Chain link is the practical choice when you need to secure a lot without "
            "overspending. Galvanized or vinyl-coated mesh covers long runs quickly "
            "and stands up to daily use on homes, schools, lots, and commercial sites.\n\n"
            "It is a strong option for pets, play areas, and property lines where "
            "visibility matters. We can add privacy slats, gates, and coated finishes "
            "so the fence looks cleaner from the street.\n\n"
            "If you have a large perimeter to close in, chain link gives durable "
            "coverage and a straightforward install timeline."
        ),
        "best_for": "Budget · large lots · commercial · security",
        "features": "Budget friendly\nDurable\nFast install",
        "form_service_key": "chain_link",
        "sort_order": 10,
        "show_on_home": True,
        "body": """
<h2>Commercial Chain Link</h2>
<p>Practical perimeter fencing for lots, facilities, and multi-unit properties.</p>
""".strip(),
        "best_for_items": (
            "Large lots | Cost-effective coverage for long runs.\n"
            "Commercial sites | Secure boundaries that install quickly."
        ),
    },
    {
        "category_slug": "commercial-services",
        "slug": "commercial-security",
        "name": "Commercial & Security Fencing",
        "short_description": (
            "Secure businesses and facilities with durable systems built for access control "
            "and large sites."
        ),
        "overview": (
            "Commercial and security fencing protects warehouses, retail lots, "
            "multi-unit properties, and job sites. We design perimeters around "
            "access points, vehicle traffic, and how your team actually uses the yard.\n\n"
            "Options range from coated chain link to taller security systems and "
            "matched gates. The goal is a fence that deters trespass, holds up to "
            "weather, and still looks professional from the road.\n\n"
            "Tell us the site constraints — slope, utilities, hours of operation — "
            "and we will spec a system that installs cleanly and is easy to maintain."
        ),
        "best_for": "Warehouses · retail · multi-unit · lots",
        "features": "Security focus\nLarge sites\nAccess gates",
        "form_service_key": "other",
        "sort_order": 20,
        "show_on_home": True,
        "body": """
<h2>Commercial &amp; Security Fencing</h2>
<p>Perimeter systems for warehouses, retail, and multi-unit properties with clear access planning.</p>
""".strip(),
        "best_for_items": (
            "Warehouses | Strong perimeters and controlled access.\n"
            "Multi-unit sites | Durable fencing at scale."
        ),
    },
    {
        "category_slug": "commercial-services",
        "slug": "fence-repair",
        "name": "Fence Repair",
        "short_description": (
            "Fix leaning posts, broken panels, and storm damage — or get honest advice "
            "on full replacement."
        ),
        "overview": (
            "A damaged fence should not sit through another storm. We repair leaning "
            "posts, broken panels, sagging gates, and storm damage on wood, vinyl, "
            "aluminum, and chain link — residential and commercial.\n\n"
            "Sometimes a targeted repair is all you need. If replacement is the "
            "smarter spend, we will say so plainly and quote both options. Fast "
            "response keeps pets in, neighbors happy, and the property looking cared for.\n\n"
            "Call after high winds or a failed section and we will assess on site "
            "before you commit to a full rebuild."
        ),
        "best_for": "Storm damage · sagging gates · sections",
        "features": "Fast response\nCost effective\nAll materials",
        "form_service_key": "repair",
        "sort_order": 30,
        "show_on_home": True,
        "body": """
<h2>Fence Repair</h2>
<p>We repair storm damage and worn sections for residential and commercial fences.</p>
""".strip(),
        "best_for_items": (
            "Storm damage | Fast repairs after high winds.\n"
            "Sagging sections | Posts, rails, and panels brought back in line."
        ),
    },
    # —— Gates ——
    {
        "category_slug": "gate-services",
        "slug": "walk-gates",
        "name": "Walk Gates",
        "short_description": (
            "Pedestrian gates matched to wood, vinyl, aluminum, or chain link fencing."
        ),
        "overview": (
            "Walk gates are the everyday entrance — side yards, gardens, and paths "
            "that need a latch you can trust. We match wood, vinyl, aluminum, or "
            "chain link so the gate looks like part of the fence, not an afterthought.\n\n"
            "Hardware is sized for daily use: hinges that do not sag, latches that "
            "close cleanly, and openings that fit how you actually move through the yard. "
            "Custom widths are available when a stock size will not do.\n\n"
            "Add a walk gate to a new install or retrofit one on an existing run "
            "without rebuilding the whole line."
        ),
        "best_for": "Yard access · side entries · daily use",
        "features": "Matched materials\nSolid hardware\nCustom sizes",
        "form_service_key": "gates",
        "sort_order": 10,
        "show_on_home": True,
        "body": """
<h2>Walk Gates</h2>
<p>Daily-use walk gates designed to match your fence style and hardware needs.</p>
""".strip(),
        "best_for_items": (
            "Side entries | Convenient access without opening a driveway gate.\n"
            "Matched styles | Same material as your fence line."
        ),
    },
    {
        "category_slug": "gate-services",
        "slug": "driveway-gates",
        "name": "Driveway Gates",
        "short_description": (
            "Wider driveway openings with strong posts and hardware for vehicles."
        ),
        "overview": (
            "Driveway gates make the first impression and control vehicle access. "
            "We build wider openings with heavy posts and hardware that can take "
            "the swing of cars and trucks without dropping.\n\n"
            "Styles follow your fence — wood privacy, vinyl, aluminum, or mixed "
            "materials — with the clearance and latch setup your driveway needs. "
            "Manual operation is standard; we can discuss automation on the estimate.\n\n"
            "A well-set driveway gate finishes the street view and keeps the "
            "property looking intentional from the curb."
        ),
        "best_for": "Driveway access · privacy · curb appeal",
        "features": "Wide openings\nHeavy hardware\nCustom design",
        "form_service_key": "gates",
        "sort_order": 20,
        "show_on_home": True,
        "body": """
<h2>Driveway Gates</h2>
<p>Vehicle-width gates with proper swing clearance and durable hardware.</p>
""".strip(),
        "best_for_items": (
            "Vehicle access | Sized for cars and trucks.\n"
            "Curb appeal | Strong first impression at the street."
        ),
    },
    {
        "category_slug": "gate-services",
        "slug": "custom-entry-gates",
        "name": "Custom Entry Gates",
        "short_description": (
            "Custom entry solutions designed around your layout, materials, and access needs."
        ),
        "overview": (
            "Custom entry gates are designed around your layout, not a catalog size. "
            "We plan posts, swing, materials, and hardware to fit unique openings, "
            "estate drives, and homes that need something more than a standard gate.\n\n"
            "You choose the look — matching the fence line or standing as a feature "
            "at the street — and we handle structure so it operates smoothly for years. "
            "Every project starts with a site look at slope, clearance, and how you enter.\n\n"
            "If the opening is unusual or the design has to feel one-of-a-kind, "
            "this is the gate we build with you from the ground up."
        ),
        "best_for": "Custom homes · estates · unique openings",
        "features": "Custom design\nMaterial match\nPro install",
        "form_service_key": "gates",
        "sort_order": 30,
        "show_on_home": False,
        "body": """
<h2>Custom Entry Gates</h2>
<p>We design entry gates around your property layout, style, and access requirements.</p>
""".strip(),
        "best_for_items": (
            "Custom homes | Unique openings and materials.\n"
            "Layout-first design | Planned with your fence line and posts."
        ),
    },
]

SERVICE_FAQS = {
    "wood-fencing": [
        (
            "How long does a wood fence last in Alabama?",
            "With solid posts, decent lumber, and a stain or sealer, most wood fences last 12–20 years here. Heat, humidity, and storms matter more than the calendar — we can walk you through a finish that slows rot and fading.",
        ),
        (
            "Do I need to stain a new wood fence?",
            "It is not required on day one, but staining or sealing in the first season protects the boards and evens out color. We can include it with the install or come back once the wood has dried.",
        ),
        (
            "What wood fence styles do you install?",
            "Board-on-board and shadowbox for privacy, picket for a classic front yard, and post-and-rail for open property lines. Height, cap, and stain are chosen to fit your lot and any HOA rules.",
        ),
        (
            "Can you match my existing wood fence?",
            "Often yes. We match board pattern, height, and as close a stain as the current wood allows. Bring a photo or we will look at the existing run on the estimate visit.",
        ),
    ],
    "vinyl-fencing": [
        (
            "Does vinyl fencing fade in the Alabama sun?",
            "Quality vinyl is made to resist fading, cracking, and peeling. Color stays even far longer than paint on wood. Occasional soap-and-water cleaning is usually all the upkeep it needs.",
        ),
        (
            "Is vinyl fencing allowed in HOAs?",
            "Many North Alabama HOAs prefer vinyl because it stays clean and consistent. We help you pick a profile and color that typically pass architectural review — always check your covenants first.",
        ),
        (
            "Can a damaged vinyl panel be replaced?",
            "Yes. Individual panels and rails can usually be swapped without rebuilding the whole line. That is one reason vinyl is easy to live with after a storm or a vehicle bump.",
        ),
        (
            "How do I clean vinyl fencing?",
            "A garden hose and mild soap handle most dirt and pollen. Avoid harsh solvents. We can point out any spots that need extra attention at the walkthrough.",
        ),
    ],
    "aluminum-ornamental": [
        (
            "Will aluminum fencing rust?",
            "Powder-coated aluminum does not rust the way steel or iron can. It holds up well in Alabama humidity and around irrigation. Scratches can be touched up so bare metal is not left exposed.",
        ),
        (
            "Is aluminum a good pool fence?",
            "Yes. It keeps a clean look, does not rot, and we can set height and spacing to meet typical pool-barrier rules. Always confirm local code before we lock the design.",
        ),
        (
            "Can I keep the view and still have a fence?",
            "That is what ornamental aluminum is for — it marks the line and adds curb appeal without a solid wall. Pickets and colors are chosen to complement the house.",
        ),
        (
            "Does aluminum need much maintenance?",
            "Very little. Rinse off pollen and check gates once in a while. No staining or painting like wood.",
        ),
    ],
    "privacy-fencing": [
        (
            "How much privacy will I actually get?",
            "Full-height board-on-board or solid vinyl blocks most views from neighbors and the street. Shadowbox still screens well but lets a bit more air and light through.",
        ),
        (
            "Should I choose wood or vinyl for privacy?",
            "Wood feels traditional and can be stained to match the house. Vinyl stays cleaner with less work. We will compare both on your lot — slope, HOA, and budget usually decide it.",
        ),
        (
            "How tall can a privacy fence be?",
            "Most residential privacy fences are 6 feet. Taller runs are possible where code and HOAs allow. We confirm limits for your city during the estimate.",
        ),
        (
            "Can you add a gate to a privacy fence?",
            "Yes. Walk gates and driveway gates are built to match the same boards or panels so the opening does not look like an afterthought.",
        ),
    ],
    "chain-link": [
        (
            "Is chain link only for commercial lots?",
            "No. It is a strong, affordable option for homes too — pets, side yards, and long property lines. Coated finishes look cleaner than bare galvanized if the fence faces the street.",
        ),
        (
            "Can I add privacy slats later?",
            "Yes. Slats slide into the mesh to cut the view. We can install them with a new fence or add them to an existing chain link run.",
        ),
        (
            "How long does chain link last?",
            "Galvanized and coated systems routinely last decades with little upkeep. Posts and tension are what keep it looking tight — we set those carefully at install.",
        ),
        (
            "Is chain link good for dogs?",
            "It is one of the most common pet fences. Height and gate latches are sized so dogs stay in. Tell us the breed and we will recommend a height.",
        ),
    ],
    "commercial-security": [
        (
            "Do you fence warehouses, lots, and multi-unit sites?",
            "Yes. We plan perimeters around truck traffic, employee access, and how the yard is used. Gates and openings are part of the design, not an add-on at the end.",
        ),
        (
            "What height do you recommend for security?",
            "It depends on the site. Many commercial runs are 6–8 feet; some need more. We look at lighting, neighboring properties, and what you are protecting before we spec height.",
        ),
        (
            "Can you work around business hours?",
            "We schedule around your operation when we can so access stays open. That is part of the estimate conversation, not a surprise on install day.",
        ),
        (
            "Do commercial jobs include gates?",
            "Usually yes — walk gates, vehicle gates, or both. Hardware is sized for daily traffic so the opening does not sag after a season.",
        ),
    ],
    "fence-repair": [
        (
            "Can you repair storm damage?",
            "Yes. Leaning posts, blown panels, and twisted gates are common after Alabama storms. We stabilize what we can and quote replacement only where it is the better spend.",
        ),
        (
            "Is it cheaper to repair or replace?",
            "If posts are sound and damage is in a few sections, repair wins. If the line is failing along the whole run, a new fence is often cheaper over a few years. We will show both options when it is close.",
        ),
        (
            "Do you repair every material?",
            "Wood, vinyl, aluminum, chain link, and gates. Bring photos if you can — we can often tell from the estimate visit what hardware or boards we need.",
        ),
        (
            "How soon can you get out after a fence fails?",
            "We prioritize open or unsafe lines — pets out, a fallen section on a neighbor. Call and we will give a realistic window, not a vague 'soon'.",
        ),
    ],
    "walk-gates": [
        (
            "Can you add a walk gate to an existing fence?",
            "Usually yes. We cut a clean opening, set posts if needed, and hang a gate that matches the fence material. The latch and swing are set for daily use.",
        ),
        (
            "What hardware do you use?",
            "Heavy hinges and latches sized for the gate weight — wood needs different hardware than vinyl or aluminum. We do not use light decorative hardware on a working gate.",
        ),
        (
            "Can the gate match my fence exactly?",
            "That is the goal. Same boards, panels, or mesh, same height, and a latch that sits where your hand expects it.",
        ),
        (
            "Do walk gates sag over time?",
            "They sag when posts or hinges are undersized. We set posts deep enough and use hardware that holds the swing so you are not lifting the gate in a year.",
        ),
    ],
    "driveway-gates": [
        (
            "How wide can a driveway gate be?",
            "Wide enough for your vehicles and the swing or slide your driveway allows. We measure clearance, slope, and where the gate will rest when open before we build.",
        ),
        (
            "Manual or automatic?",
            "Manual is standard. Automation can be discussed on the estimate if you want a keypad or remote. The posts and structure have to be built for the operator either way.",
        ),
        (
            "Will a driveway gate match my fence?",
            "Yes. We carry the same material and style across the opening so the street view looks finished.",
        ),
        (
            "What if my driveway is sloped?",
            "Slope changes how the gate swings or slides. We plan that on site so the gate does not scrape or hang in the air. Some lots need a custom solution.",
        ),
    ],
    "custom-entry-gates": [
        (
            "When do I need a custom entry gate?",
            "When a catalog size will not fit — odd openings, estate drives, mixed materials, or a design that has to feel like part of the house. We design around the opening, not the other way around.",
        ),
        (
            "How does the design process work?",
            "We visit the site, talk through look and access, then spec posts, swing, and materials. You approve the plan before we build. No surprise silhouette on install day.",
        ),
        (
            "Can it match stone, brick, or an existing fence?",
            "We can design to complement those materials — matching wood or metal, or a mixed look. Photos of the house and current fence help a lot.",
        ),
        (
            "How long does a custom gate take?",
            "Longer than a stock walk gate because it is built to the opening. Timeline is on your estimate and depends on materials and hardware. We keep you posted if anything shifts.",
        ),
    ],
}

GALLERY = [
    ("Privacy fence install", "Huntsville, AL · Wood privacy"),
    ("Vinyl backyard fence", "Madison, AL · Vinyl"),
    ("Chain link perimeter", "Decatur, AL · Chain link"),
    ("Aluminum front yard", "Athens, AL · Aluminum"),
    ("Driveway gate", "Harvest, AL · Custom gate"),
    ("Commercial security fence", "Huntsville, AL · Commercial"),
    ("Board-on-board privacy", "Madison, AL · Wood"),
    ("Pool enclosure fence", "Huntsville, AL · Safety"),
    ("Ornamental front fence", "Athens, AL · Aluminum"),
]

AREAS = [
    {
        "slug": "huntsville",
        "name": "Huntsville",
        "subtitle": "Madison County & surrounding neighborhoods",
        "short_description": (
            "Fence install & repair for homes and businesses across the Rocket City."
        ),
        "is_featured": True,
        "sort_order": 10,
        "body": """
<h2>Your Local Fence Company in Huntsville</h2>
<p>Alabama Fence Company provides professional fence installation and repair throughout
<strong>Huntsville, AL</strong>. Privacy wood, vinyl, chain link, aluminum, gates, and repairs.</p>
<ul>
<li>Free on-site estimates</li>
<li>Residential and commercial</li>
<li>Clean crews and clear schedules</li>
</ul>
""".strip(),
    },
    {
        "slug": "madison",
        "name": "Madison",
        "subtitle": "Madison County neighborhoods",
        "short_description": (
            "Privacy, vinyl, and custom fences for Madison County neighborhoods."
        ),
        "is_featured": True,
        "sort_order": 20,
        "body": """
<h2>Fence Installation in Madison, AL</h2>
<p>We serve Madison homeowners with privacy fencing, HOA-friendly vinyl, and custom gates.</p>
""".strip(),
    },
    {
        "slug": "decatur",
        "name": "Decatur",
        "subtitle": "Morgan County",
        "short_description": "Residential and commercial fencing for Decatur and nearby.",
        "is_featured": True,
        "sort_order": 30,
        "body": """
<h2>Fence Services in Decatur</h2>
<p>Install and repair services for Decatur properties — free estimates available.</p>
""".strip(),
    },
    {
        "slug": "athens",
        "name": "Athens",
        "subtitle": "Limestone County",
        "short_description": "Quality fence installs for Athens homes and acreage.",
        "is_featured": True,
        "sort_order": 40,
        "body": """
<h2>Fence Installation in Athens, AL</h2>
<p>Local installs for Athens and Limestone County — wood, vinyl, chain link, and more.</p>
""".strip(),
    },
    {
        "slug": "cullman",
        "name": "Cullman",
        "short_description": "Fence install and repair serving Cullman and nearby towns.",
        "is_featured": False,
        "sort_order": 50,
        "body": "<p>Serving Cullman with free estimates and professional installs.</p>",
    },
    {
        "slug": "florence",
        "name": "Florence",
        "short_description": "North Alabama fencing for Florence-area properties.",
        "is_featured": False,
        "sort_order": 60,
        "body": "<p>Florence and surrounding communities — call for coverage confirmation.</p>",
    },
    {
        "slug": "harvest",
        "name": "Harvest",
        "short_description": "Privacy and residential fencing in Harvest and nearby.",
        "is_featured": False,
        "sort_order": 70,
        "body": "<p>Harvest area fence installs with free on-site quotes.</p>",
    },
    {
        "slug": "owens-cross-roads",
        "name": "Owens Cross Roads",
        "short_description": "Fence services for Owens Cross Roads homeowners.",
        "is_featured": False,
        "sort_order": 80,
        "body": "<p>Local fence installation and repair in Owens Cross Roads.</p>",
    },
]

TESTIMONIALS = [
    {
        "quote": (
            "Great communication and a beautiful privacy fence. Highly recommend "
            "Alabama Fence Company."
        ),
        "author_name": "Jamie R.",
        "author_location": "Huntsville",
        "sort_order": 10,
    },
    {
        "quote": (
            "On time, clean job site, fair price. Our vinyl fence looks perfect."
        ),
        "author_name": "Carlos M.",
        "author_location": "Madison",
        "sort_order": 20,
    },
    {
        "quote": (
            "They repaired storm damage quickly. Professional from start to finish."
        ),
        "author_name": "Dana K.",
        "author_location": "Decatur",
        "sort_order": 30,
    },
    {
        "quote": (
            "Our aluminum fence looks sharp from the street. Crew was respectful "
            "of the yard and finished on schedule."
        ),
        "author_name": "Marcus T.",
        "author_location": "Athens",
        "sort_order": 40,
    },
    {
        "quote": (
            "We needed a driveway gate that matched the wood fence. They nailed "
            "the design and the hardware feels solid."
        ),
        "author_name": "Priya S.",
        "author_location": "Madison",
        "sort_order": 50,
    },
    {
        "quote": (
            "Fair quote, clean install, and they walked us through stain options. "
            "Would hire again for the side yard."
        ),
        "author_name": "Elena P.",
        "author_location": "Huntsville",
        "sort_order": 60,
    },
]

WHY_US = [
    ("Free Estimates", "Clear pricing with no-pressure quotes on every project.", 10),
    ("Local Crews", "Alabama-based team that knows local codes and HOA rules.", 20),
    ("Quality Materials", "Trusted suppliers and workmanship built to last.", 30),
    ("Warranty Backed", "1-year workmanship warranty on installs we complete.", 40),
]

PROCESS = [
    (1, "Request Estimate", "Call or fill out our free quote form."),
    (2, "Site Visit", "We measure, advise materials, and price the job."),
    (3, "Professional Install", "Clean install by experienced local crews."),
    (4, "Walkthrough", "Final check so you’re happy with the result."),
]

TEAM = [
    (
        "Owner / Lead",
        "Alex Morgan",
        "Oversees estimates, installs, and customer experience.",
        10,
    ),
    (
        "Install crew lead",
        "Jordan Hale",
        "Runs the crew and keeps every job site clean and on track.",
        20,
    ),
    (
        "Office / scheduling",
        "Sam Rivera",
        "Answers calls, schedules estimates, and keeps you updated.",
        30,
    ),
]


class Command(BaseCommand):
    help = "Seed demo services, gallery, service areas, testimonials, and home sections."

    def handle(self, *args, **options):
        cat_map = {}
        cat_created = 0
        for item in SERVICE_CATEGORIES:
            cat, created = ServiceCategory.objects.get_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "short_description": item.get("short_description", ""),
                    "sort_order": item["sort_order"],
                    "is_published": True,
                },
            )
            if not created and item.get("short_description"):
                cat.short_description = item["short_description"]
                cat.save(update_fields=["short_description"])
            cat_map[item["slug"]] = cat
            if created:
                cat_created += 1
                self.stdout.write(f"  + category: {item['name']}")

        s_count = 0
        for item in SERVICES:
            cat = cat_map[item["category_slug"]]
            obj, created = Service.objects.get_or_create(
                slug=item["slug"],
                defaults={
                    "category": cat,
                    "name": item["name"],
                    "short_description": item["short_description"],
                    "overview": item.get("overview", ""),
                    "best_for": item.get("best_for", ""),
                    "features": item.get("features", ""),
                    "badge": item.get("badge", ""),
                    "body": item.get("body", ""),
                    "best_for_items": item.get("best_for_items", ""),
                    "form_service_key": item.get("form_service_key", ""),
                    "is_published": True,
                    "show_on_home": item.get("show_on_home", True),
                    "sort_order": item["sort_order"],
                    "meta_title": item["name"],
                    "meta_description": item["short_description"][:320],
                },
            )
            if not created:
                fields = []
                if obj.category_id != cat.id:
                    obj.category = cat
                    fields.append("category")
                if item.get("overview"):
                    obj.overview = item["overview"]
                    fields.append("overview")
                if item.get("short_description"):
                    obj.short_description = item["short_description"]
                    fields.append("short_description")
                if item.get("best_for"):
                    obj.best_for = item["best_for"]
                    fields.append("best_for")
                if item.get("features"):
                    obj.features = item["features"]
                    fields.append("features")
                if fields:
                    obj.save(update_fields=fields)
            if created:
                s_count += 1
                self.stdout.write(f"  + service: {item['name']} → {cat.name}")

        faq_count = 0
        services_by_slug = {s.slug: s for s in Service.objects.all()}
        for slug, items in SERVICE_FAQS.items():
            service = services_by_slug.get(slug)
            if not service:
                continue
            for order, (question, answer) in enumerate(items, start=1):
                _, created = ServiceFAQ.objects.get_or_create(
                    service=service,
                    question=question,
                    defaults={
                        "answer": answer,
                        "sort_order": order * 10,
                        "is_published": True,
                        "open_by_default": order == 1,
                    },
                )
                if created:
                    faq_count += 1

        g_count = 0
        for i, (title, caption) in enumerate(GALLERY, start=1):
            _, created = Project.objects.get_or_create(
                title=title,
                defaults={
                    "caption": caption,
                    "is_published": True,
                    "show_on_home": i <= 6,
                    "sort_order": i * 10,
                },
            )
            if created:
                g_count += 1

        a_count = 0
        for item in AREAS:
            _, created = Location.objects.get_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "state": "Alabama",
                    "subtitle": item.get("subtitle", ""),
                    "short_description": item["short_description"],
                    "body": item.get("body", ""),
                    "is_featured": item.get("is_featured", False),
                    "is_published": True,
                    "sort_order": item["sort_order"],
                    "meta_title": f"Fence Installation in {item['name']}, AL",
                    "meta_description": item["short_description"][:320],
                },
            )
            if created:
                a_count += 1
                self.stdout.write(f"  + location: {item['name']}")

        t_count = 0
        for item in TESTIMONIALS:
            _, created = Testimonial.objects.get_or_create(
                author_name=item["author_name"],
                author_location=item["author_location"],
                defaults={
                    "quote": item["quote"],
                    "is_published": True,
                    "sort_order": item["sort_order"],
                },
            )
            if created:
                t_count += 1

        w_count = 0
        for title, desc, order in WHY_US:
            _, created = WhyChooseUs.objects.get_or_create(
                title=title,
                defaults={
                    "description": desc,
                    "sort_order": order,
                    "is_published": True,
                },
            )
            if created:
                w_count += 1

        p_count = 0
        for num, title, desc in PROCESS:
            _, created = ProcessStep.objects.get_or_create(
                step_number=num,
                defaults={
                    "title": title,
                    "description": desc,
                    "is_published": True,
                },
            )
            if created:
                p_count += 1

        AboutPage.get_solo()

        team_count = 0
        for role, name, bio, order in TEAM:
            _, created = TeamMember.objects.get_or_create(
                name=name,
                defaults={
                    "role": role,
                    "bio": bio,
                    "sort_order": order,
                    "is_published": True,
                },
            )
            if created:
                team_count += 1

        from locations.article_content import apply_location_articles

        art_updated, _ = apply_location_articles()

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo seed: {cat_created} categories, {s_count} services, "
                f"{faq_count} service FAQs, {g_count} gallery, {a_count} areas "
                f"({art_updated} city articles), "
                f"{t_count} testimonials, {w_count} why-us, {p_count} process steps, "
                f"{team_count} team."
            )
        )
