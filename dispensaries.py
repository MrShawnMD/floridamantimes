"""Florida Dispensary Guide data. Florida is MEDICAL-ONLY (recreational failed to make the 2026 ballot).
Keep it factual: no dosing advice, no made-up reviews or ratings. Ratings change daily, so we link out to them.
"""

BRANDS = [
    {"name": "Trulieve", "emoji": "🌴", "tag": "The Florida giant",
     "blurb": "Born in Florida and the biggest name in the state. You're rarely far from one, which makes it the default stop for a lot of new card holders.",
     "url": "https://www.trulieve.com/dispensaries/florida"},
    {"name": "Curaleaf", "emoji": "🍃", "tag": "National chain",
     "blurb": "One of the largest cannabis companies in the country, with stores up and down both Florida coasts. Patients often mention the deals.",
     "url": "https://curaleaf.com/locations/florida"},
    {"name": "Sunnyside", "emoji": "☀️", "tag": "Bright and beachy",
     "blurb": "Clean, friendly stores with a big Florida footprint, from the Panhandle to the Keys area.",
     "url": "https://www.sunnyside.shop/"},
    {"name": "MÜV", "emoji": "💜", "tag": "Everywhere, quietly",
     "blurb": "Lots of small, neighborhood-style locations, including Bradenton, Venice and Pinellas Park. Fan reviews tend to praise the staff.",
     "url": "https://muvfl.com/"},
    {"name": "Fluent", "emoji": "🌊", "tag": "Easygoing",
     "blurb": "A Florida operator with a relaxed vibe and stores across the Gulf Coast and Atlantic side.",
     "url": "https://getfluent.com/"},
    {"name": "Rise", "emoji": "🌅", "tag": "Smaller footprint",
     "blurb": "Fewer Florida locations than the big chains, but a loyal following among patients who've tried around.",
     "url": "https://risecannabis.com/dispensaries/florida/"},
    {"name": "Green Dragon", "emoji": "🐉", "tag": "Best name in the game",
     "blurb": "A Florida-born chain with stores in places like Englewood, Fort Myers, Ocala and St. Petersburg. Points for the name alone.",
     "url": "https://www.greendragon.com/"},
    {"name": "Planet 13", "emoji": "🪐", "tag": "Vegas comes to Florida",
     "blurb": "The company behind the famous Las Vegas cannabis superstore now has Florida locations, starting in the Panhandle.",
     "url": "https://www.planet13.com/"},
]

# Quick "near me" finders by area (Google Maps search + Leafly city lists for live ratings)
AREAS = [
    ("Sarasota & Venice", "Sarasota FL"), ("Bradenton & Lakewood Ranch", "Bradenton FL"),
    ("Tampa", "Tampa FL"), ("St. Pete & Clearwater", "St Petersburg FL"), ("Fort Myers & Cape Coral", "Fort Myers FL"),
    ("Orlando", "Orlando FL"), ("Miami", "Miami FL"), ("Fort Lauderdale", "Fort Lauderdale FL"),
    ("Jacksonville", "Jacksonville FL"), ("Pensacola & the Panhandle", "Pensacola FL"),
]


# ---- Strains of the Week ------------------------------------------------------------------------------
# One Sativa, one Indica, one Hybrid each week, each a real product on a real Florida dispensary menu.
# Rules: facts only from the dispensary/brand page or a live-menu tracker (link it in "source").
# No health or medical claims, no dosing advice, no invented reviews or effects. Flavor/lineage as the seller
# describes it. Stock and prices change, so say "check your local menu". Paid picks: "sponsored": True (labeled).
# Newest week first. Never post these to Facebook/Instagram/TikTok (Meta and TikTok ban cannabis promotion).
STRAIN_WEEKS = [
{'week': '2026-12-14',
 'title': 'Strains of the Week: A Road Warrior, Some Wild Garlic and a Blue Lobster Walk Into a Dispensary',
 'intro': "Three picks pulled off live Florida menus this week, one from each team. We don't smoke-test anything and we don't make medical promises; "
          'we just read the menus so you have something to ask about at the counter. Card holders only. Stock and prices change daily, so check your '
          'local menu.',
 'picks': [{'type': 'Sativa',
            'name': 'Road Warrior',
            'brand': 'Trulieve',
            'dispensary': 'Trulieve',
            'form': '3.5g whole flower (TruFlower)',
            'thc': 'Not listed on the product page; check the label',
            'lineage': 'Triangle Mints × Highwayman',
            'notes': 'Trulieve lists it at $17.99 and describes kush, pine and floral aromas with a touch of citrus, with terpinolene, limonene and '
                     "caryophyllene as the terpenes. The only road warrior in Florida who isn't merging across four lanes of I-4 without a blinker.",
            'link': 'https://www.trulieve.com/product/trulieve-road-warrior-whole-flower-81474',
            'source': 'Trulieve product page (checked Dec. 14, 2026)'},
           {'type': 'Indica',
            'name': 'Wild Garlic',
            'brand': 'Grassroots',
            'dispensary': 'Curaleaf (Lakeland)',
            'form': '3.5g smalls',
            'thc': '26.4% THC on the listed product',
            'lineage': 'Listed as an indica',
            'notes': 'Listed at $50 on the Curaleaf Lakeland live menu when we checked Dec. 14. A strain named after garlic, sold in the city of '
                     'swans. Vampires, take note.',
            'link': 'https://www.leafly.com/dispensary-info/curaleaf-lakeland/menu',
            'source': 'Leafly live menu, Curaleaf Lakeland (checked Dec. 14, 2026)'},
           {'type': 'Hybrid',
            'name': 'Blue Lobster',
            'brand': 'Reef Cannabis',
            'dispensary': 'Curaleaf (Lakeland)',
            'form': '3.5g whole flower',
            'thc': '27.2% THC on the listed product',
            'lineage': 'Listed as a hybrid',
            'notes': 'Listed at $45 on the Curaleaf Lakeland live menu when we checked Dec. 14; a smalls version was $40. No butter, no bib, no '
                     'market price.',
            'link': 'https://www.leafly.com/dispensary-info/curaleaf-lakeland/menu',
            'source': 'Leafly live menu, Curaleaf Lakeland (checked Dec. 14, 2026)'}]},
{'week': '2026-12-07',
 'title': 'Strains of the Week: A Poison, a Purple Grandpa and a Wedding Cake Walk Into a Dispensary',
 'intro': "Three picks pulled off live Florida menus this week, one from each team, from three different shops. We don't smoke-test anything and we don't make medical promises; we just read the "
          'menus so you have something to ask about at the counter. Card holders only. Stock and prices change daily, so check your local menu.',
 'picks': [{'type': 'Sativa',
            'name': 'Durban Poison',
            'brand': 'Later Days',
            'dispensary': 'AYR Cannabis Dispensary (Tarpon Springs)',
            'form': '3.5g flower',
            'thc': '19% THC on the listed product',
            'lineage': 'Listed as a sativa',
            'notes': 'Listed at $20 at AYR in Tarpon Springs when menus were checked Dec. 6, and JointCommerce counts it on 271 Florida store menus. A strain named Poison sold near the Sponge Docks '
                     'is the most Tarpon Springs sentence we have ever typed.',
            'link': 'https://www.jointcommerce.com/strains/durban-poison/florida',
            'source': 'JointCommerce live-menu tracker (menus checked Dec. 6, 2026)'},
           {'type': 'Indica',
            'name': 'Granddaddy Purple',
            'brand': 'Cresco',
            'dispensary': 'Sunnyside (Clearwater and Oakland Park)',
            'form': '1g product (check the menu for format)',
            'thc': '71% THC on the listed product',
            'lineage': 'Listed as an indica',
            'notes': 'On sale at $33 (down from $60) at Sunnyside in Clearwater and Oakland Park when menus were checked Dec. 7; JointCommerce finds it at 157 Florida stores. Every family has a '
                     'purple grandpa. Most of them are just cold.',
            'link': 'https://www.jointcommerce.com/strains/granddaddy-purple/florida',
            'source': 'JointCommerce live-menu tracker (menus checked Dec. 7, 2026)'},
           {'type': 'Hybrid',
            'name': 'Wedding Cake',
            'brand': 'Jungle Boys',
            'dispensary': 'Jungle Boys (Miami Beach)',
            'form': '3.5g flower',
            'thc': '31% THC on the listed product',
            'lineage': 'Listed as a hybrid',
            'notes': 'Listed at $45 at Jungle Boys in Miami Beach when menus were checked Dec. 7, and on 226 Florida menus in all. No RSVP, no seating chart, no cousin giving a 20-minute toast.',
            'link': 'https://www.jointcommerce.com/strains/wedding-cake/florida',
            'source': 'JointCommerce live-menu tracker (menus checked Dec. 7, 2026)'}]},
    {"week": "2026-11-27",
     "title": "Strains of the Week: A Safari, a Watermelon and a Cherry Walk Into a Dispensary",
     "intro": "Three picks off real Florida menus this week, one from each team. We don't smoke-test anything and we don't make medical promises; we just read the labels so you have something to ask about at the counter. Card holders only, 21+ unless your doctor says otherwise.",
     "picks": [
        {"type": "Sativa", "name": "Soul Safari", "brand": "Trulieve", "dispensary": "Trulieve",
         "form": "3.5g whole flower (TruFlower)", "thc": "27% THC on the listed batch",
         "lineage": "(Malawi Gold × Northern Lights × Haze) × Face Off OG BX1",
         "notes": "Trulieve describes it as a sativa with a bright, globally inspired aroma. Translation: it smells like it has a passport. Listed at $35, sometimes on sale for less.",
         "link": "https://www.trulieve.com/product/trulieve-soul-safari-whole-flower-90045",
         "source": "Trulieve product page"},
        {"type": "Indica", "name": "Watermelon Burst", "brand": "MÜV", "dispensary": "MÜV",
         "form": "Flower (Reserve and Essence lines)", "thc": "Varies by batch, check the label",
         "lineage": "Florida Cake × TK BX1",
         "notes": "MÜV lists it as an indica with sweet, citrus and hops flavors, and limonene, caryophyllene, linalool and humulene as the top terpenes. A Florida-bred cross that sounds like a summer cookout.",
         "link": "https://muvfl.com/post/watermelon-burst",
         "source": "MÜV strain spotlight"},
        {"type": "Hybrid", "name": "Cherry Lime", "brand": "High Supply and others", "dispensary": "Sunnyside, Goldflower and more",
         "form": "Eighths (3.5g flower)", "thc": "Around 18–20% THC on most labels",
         "lineage": "Sold as a hybrid",
         "notes": "On about a dozen Florida menus as of mid-November, including Sunnyside in Port St. Lucie and Goldflower in Cape Coral, with eighths listed around $50 before sales. Sounds like a cocktail, legally isn't one.",
         "link": "https://www.jointcommerce.com/strains/cherry-lime/florida",
         "source": "JointCommerce live-menu tracker (menus checked Nov 19, 2026)"},
     ]},
]
