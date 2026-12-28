"""Spooky & Odd Florida — creepy, haunted and just-plain-strange places you can visit.

Rules (see STYLE.md "Spooky & Odd Places"): spooky and odd only. No real tragedies as the
attraction (no massacre sites, prisons, reform schools, crash or shipwreck sites where people died).
Real places only, each with a reputable source link. Never invent hours, prices or legends.
Images: AI illustrations at images/places/<slug>.jpg, made automatically from image_prompt
(no people's real faces, no logos, no readable text). Newest additions go at the TOP.
kind: "Haunted" | "Mystery" | "Cryptid" | "Strange"
"""

PLACES = [
{'slug': 'big-betsy-islamorada-lobster',
 'name': 'Big Betsy, the Giant Lobster',
 'city': 'Islamorada',
 'kind': 'Strange',
 'emoji': '🦞',
 'blurb': 'A gigantic lobster statue named Big Betsy looms over Rain Barrel Village along the Overseas Highway, the kind of thing you pass '
          'at 45 mph and then make a U-turn for. She has never been on a dinner plate, and she would not fit.',
 'visit': 'Rain Barrel Village on the Overseas Highway in Islamorada, Florida Keys. The statue sits outside the shops; check the village '
          'hours if you want to browse too.',
 'source_name': 'FOX 35 Orlando',
 'source_url': 'https://www.fox35orlando.com/news/8-bizarre-must-see-roadside-attractions-in-florida',
 'image_prompt': 'Photorealistic, over-the-top Florida Keys roadside scene: an enormous lobster sculpture, as big as a house, rearing up '
                 'with giant claws over a cluster of colorful tin-roofed artisan shops under palm trees, fictional tourists in flip-flops '
                 'and sun hats looking tiny beside it as they snap photos, the turquoise Keys sky and blazing sun, vintage '
                 'roadside-attraction mood, invented fictional people only, no logos, no readable text'},
{'slug': 'ochopee-post-office',
  'name': 'Ochopee Post Office (smallest in the U.S.)',
  'city': 'Ochopee',
  'kind': 'Strange',
  'emoji': '📮',
  'blurb': 'The smallest post office in the country is a 7-by-8-foot shack in the Everglades with room for exactly one employee. It used '
           'to be a storage closet for irrigation pipes, and got the promotion after the general store that held the mail burned down in '
           '1953. Going postal here means going outside.',
  'visit': "38000 Tamiami Trail East, Ochopee, about 3 miles east of the U.S. 41 and State Road 29 intersection. It's a working post "
           'office, so check the hours before you go.',
  'source_name': 'Atlas Obscura',
  'source_url': 'https://atlasobscura.com/places/ochopee-post-office',
  'image_prompt': 'Photorealistic, over-the-top Everglades roadside scene: a comically tiny white wooden shack of a post office standing '
                  'alone beside a long empty highway, a flagpole towering over it, a line of fictional tourists in sun hats stretching '
                  'down the road waiting to fit inside one at a time, a great blue heron and a sunbathing alligator in the grass nearby, '
                  'giant blue sky with towering storm clouds, sawgrass to the horizon, vintage roadside-attraction mood, invented '
                  'fictional people only, no logos, no readable text'},
{'slug': 'koreshan-state-park',
 'name': 'Koreshan State Park (the Hollow Earth settlement)',
 'city': 'Estero',
 'kind': 'Strange',
 'emoji': '🌐',
 'blurb': 'In 1894 Cyrus Teed, who renamed himself Koresh, led about 200 followers from Chicago to Estero to build a "New Jerusalem" for a faith '
          'that held the entire universe existed inside a giant hollow sphere. Eleven of their buildings still stand, and the last four members '
          'handed 305 acres to the state in 1961. You are, according to them, standing on the inside of the planet.',
 'visit': "Koreshan State Park, Estero, Lee County, along the Estero River; the historic settlement is on the National Register. Check the park's "
          'page for hours and fees (it noted a phone outage in November 2026).',
 'source_name': 'Florida State Parks',
 'source_url': 'https://www.floridastateparks.org/parks-and-trails/koreshan-state-park/history',
 'image_prompt': 'Photorealistic, slightly surreal old-Florida scene: weathered 1890s wooden cottages and a two-story pioneer hall under towering '
                 'palms and live oaks beside a dark river, and above them the sky curves upward into a vast inverted dome with distant land and '
                 'ocean painted across it as if the world were the inside of a giant hollow ball, warm golden haze, eerie calm, no people, no logos, '
                 'no readable text'},
{'slug': 'monument-of-states',
 'name': 'Monument of States',
 'city': 'Kissimmee',
 'kind': 'Strange',
 'emoji': '🗿',
 'blurb': 'A roughly 50-foot, 100,000-pound stepped tower studded with rocks, fossils and plaques mailed in from every one of the then-48 states, '
          'built after Pearl Harbor by a retired doctor who ran the local All-States Tourist Club. FDR sent a stone from Hyde Park. Part obelisk, '
          'part pyramid, all Florida roadside attraction.',
 'visit': '300 E. Monument Ave., downtown Kissimmee, in a small park at the traffic circle by Lakefront Park on Lake Tohopekaliga. Free to look.',
 'source_name': 'Atlas Obscura',
 'source_url': 'https://atlasobscura.com/places/monument-of-states',
 'image_prompt': 'Photorealistic, over-the-top sunny scene: a tall stepped concrete pyramid-obelisk encrusted with hundreds of colorful rocks, '
                 'geodes, fossils and blank metal plaques, rising from a small palm-lined traffic circle beside a sparkling lake, a fictional '
                 'tourist family in visors craning their necks upward, a curious sandhill crane at the base, dramatic blue sky with towering clouds, '
                 'vintage roadside-attraction mood, invented fictional people only, no logos, no readable text'},
{'slug': 'fountain-of-youth-st-augustine',
 'name': "Ponce de Leon's Fountain of Youth Archaeological Park",
 'city': 'St. Augustine',
 'kind': 'Strange',
 'emoji': '⛲',
 'blurb': 'A 15-acre waterfront park built around what it calls Ponce de Leon\'s "Spring of Eternal Hope," tied to the legend of his search for magical waters in the area he explored in 1513. It is '
          'also an archaeological site tied to the founding of St. Augustine in 1565. Results on the eternal youth front have not been independently verified.',
 'visit': "St. Augustine, St. Johns County. The park's site lists daily hours of 9 a.m. to 6 p.m. with last entry at 5 p.m., and says it's dog friendly; check before you go.",
 'source_name': 'Fountain of Youth Archaeological Park',
 'source_url': 'https://www.fountainofyouthflorida.com/visit/',
 'image_prompt': 'Photorealistic, slightly surreal old-Florida scene: a small stone-walled spring house shaded by giant live oaks dripping with Spanish moss, a glowing pool of crystal water inside '
                 'catching a beam of golden light, a fictional elderly couple in matching visors cautiously sipping from paper cups and checking their reflections, a peacock strutting across the '
                 'path, a replica Spanish galleon mast visible over the trees by the bay, warm late-afternoon haze, vintage roadside-attraction mood, invented fictional people only, no logos, no '
                 'readable text'},
    {'slug': 'weeki-wachee-mermaids',
     'name': 'Weeki Wachee Springs Mermaids',
     'city': 'Weeki Wachee',
     'kind': 'Strange',
     'emoji': '🧜\u200d♀️',
     'blurb': "A state park where professional mermaids perform The Little Mermaid live, underwater, in a natural spring, while you watch through glass from a submerged 400-seat theater. The park's own "
              'page warns parts of it may be scary for very young children, which is fair: there is a sea witch.',
     'visit': "Weeki Wachee Springs State Park, Hernando County. Shows can be delayed or canceled for lightning or if it's below 50 degrees at showtime; check the park's site for the schedule.",
     'source_name': 'Florida State Parks',
     'source_url': 'https://www.floridastateparks.org/parks-and-trails/weeki-wachee-springs-state-park/mermaid-shows',
     'image_prompt': 'Photorealistic, dreamy-but-strange underwater scene: fictional performers in shimmering mermaid tails gliding through crystal-clear blue spring water in front of a curved glass '
                     'theater window, breathing from thin air hoses, bubbles rising, a turtle and a mullet drifting past, eelgrass swaying, faint silhouettes of an audience behind the glass in a dim '
                     'submerged auditorium, shafts of sunlight from above, vintage 1950s roadside-attraction feel, invented fictional people only, no logos, no readable text'},
    {
        "slug": "robert-the-doll",
        "name": "Robert the Doll",
        "city": "Key West",
        "kind": "Haunted",
        "emoji": "🪆",
        "blurb": "A straw-stuffed doll in a little sailor suit who once belonged to Key West artist Robert Eugene Otto, and who, legend says, curses anyone who photographs him without asking first. The wall of apology letters from visitors suggests a lot of people forgot to ask.",
        "visit": "On display at Fort East Martello Museum, run by the Key West Art & Historical Society. Ask nicely before you take his picture.",
        "source_name": "Key West Art & Historical Society",
        "source_url": "https://kwahs.org/museums/fort-east-martello/visit",
        "image_prompt": "Photorealistic, over-the-top creepy museum photo: an antique straw-stuffed boy doll in a faded white sailor suit sits inside a glass case in a brick Civil War-era fort room, holding a tiny stuffed lion, one dramatic shaft of light falling on him, the glass case surrounded by dozens of handwritten letters pinned to the walls, deep shadows, eerie cinematic lighting, no people, no readable text, no logos",
    },
    {
        "slug": "coral-castle",
        "name": "Coral Castle",
        "city": "Homestead",
        "kind": "Mystery",
        "emoji": "🗿",
        "blurb": "One small man, Latvian immigrant Ed Leedskalnin, carved and moved more than 1,000 tons of coral rock by himself, mostly at night, for a sweetheart who never showed up. Nobody saw how he did it. He said he knew the secrets of the pyramids. Florida said, sure, Ed.",
        "visit": "Coral Castle Museum & Sculpture Garden, Homestead. Check the museum's site for hours and tours.",
        "source_name": "Coral Castle Museum",
        "source_url": "https://coralcastle.com/about-the-museum/",
        "image_prompt": "Photorealistic, over-the-top moonlit scene in a South Florida coral rock garden: giant carved limestone crescent moons, a massive stone table shaped like Florida, a huge rock rocking chair and a towering stone obelisk, a fictional slight man in a work shirt silhouetted lifting a multi-ton block with a simple tripod and pulleys, glowing moonlight, palm silhouettes, cinematic mystery mood, no readable text, no logos",
    },
    {
        "slug": "spook-hill",
        "name": "Spook Hill",
        "city": "Lake Wales",
        "kind": "Mystery",
        "emoji": "🚗",
        "blurb": "Stop at the white line, shift into neutral and your car appears to roll uphill. Scientists call it an optical illusion. Lake Wales put up an official sign and leaned all the way in. Either way, it's the only Florida hill where traffic flows the wrong direction on purpose.",
        "visit": "North Wales Drive, Lake Wales, a public residential street. Go slow and watch for neighbors.",
        "source_name": "FOX 13",
        "source_url": "https://www.fox13news.com/news/why-do-cars-roll-uphill-at-spook-hill-legends-science-explains-the-thrill-of-lake-wales-gravity-hill",
        "image_prompt": "Photorealistic, over-the-top dusk scene on a quiet tree-lined Central Florida residential hill road: a fictional family in a vintage station wagon in neutral gasping as the car seems to roll backward up the hill on its own, glowing eerie mist, Spanish moss dangling from oaks, a painted white line across the road, dramatic cinematic lighting, phone-snapshot look, no readable text, no logos",
    },
    {
        "slug": "cassadaga",
        "name": "Cassadaga Spiritualist Camp",
        "city": "Cassadaga",
        "kind": "Haunted",
        "emoji": "🔮",
        "blurb": "A tiny Volusia County town founded in the 1890s by Spiritualists, where many residents are mediums and the main business is talking to the dead. They call it the Psychic Capital of the World. The rest of us call it the only town where the receptionist might already know why you're there.",
        "visit": "Southern Cassadaga Spiritualist Camp, off I-4 between Orlando and Daytona. Readings, a bookstore and walking tours; it's a residential community, so be respectful.",
        "source_name": "AFAR",
        "source_url": "https://www.afar.com/magazine/a-skeptics-guide-to-cassadaga-the-florida-town-known-for-mediums-and-mystics",
        "image_prompt": "Photorealistic, over-the-top twilight scene of a small old Florida village of wooden cottages with wraparound porches under huge mossy oaks: a glowing crystal ball on a porch table, candles in windows, wisps of pale mist curling between houses, a fictional woman in a shawl waving from a porch, mysterious purple-blue lighting, cinematic, no readable text, no logos",
    },
    {
        "slug": "key-west-cemetery",
        "name": "Key West Cemetery",
        "city": "Key West",
        "kind": "Strange",
        "emoji": "🪦",
        "blurb": "The only cemetery where the headstones do stand-up. The most famous one reads \"I told you I was sick.\" Above-ground tombs, roaming chickens and some of the most Key West last words ever carved in stone.",
        "visit": "Old Town Key West, entrance on Angela and Margaret streets. Free to walk; it's an active cemetery, so keep it respectful.",
        "source_name": "WLRN",
        "source_url": "https://www.wlrn.org/news/2016-12-30/key-west-cemetery-where-last-words-are-sometimes-one-liners",
        "image_prompt": "Photorealistic, over-the-top sunny scene in a tropical Key West cemetery: rows of whitewashed above-ground tombs, frangipani and palm trees, a proud rooster standing on a tomb and several chickens wandering the paths, a fictional tourist in a straw hat laughing at a headstone, warm golden light, vivid colors, no readable text, no logos",
    },
    {
        "slug": "skunk-ape-research-headquarters",
        "name": "Skunk Ape Research Headquarters",
        "city": "Ochopee",
        "kind": "Cryptid",
        "emoji": "🦍",
        "blurb": "Florida's Bigfoot is said to be seven feet tall and smell like a dumpster behind a fish market. This roadside HQ in the Everglades is run by its most devoted hunter, with a gift shop, swamp critters and plenty of theories about what's out there.",
        "visit": "On the Tamiami Trail (U.S. 41) in Ochopee, Big Cypress country. Check before you go.",
        "source_name": "Atlas Obscura",
        "source_url": "https://atlasobscura.com/articles/the-man-behind-the-skunk-ape",
        "image_prompt": "Photorealistic, over-the-top Everglades scene: a weathered roadside wooden shack along a swamp highway, airboats and cypress trees behind it, and a blurry towering hairy ape-like creature peeking out from the sawgrass at the edge of the frame, a fictional tourist in a fishing hat dropping a giant cup of soda in shock, heat haze, cinematic phone-snapshot look, no readable text, no logos",
    },
    {
        "slug": "solomons-castle",
        "name": "Solomon's Castle",
        "city": "Ona",
        "kind": "Strange",
        "emoji": "🏰",
        "blurb": "A full-size castle in the middle of a Hardee County swamp, shiny with discarded aluminum printing plates and built over decades by artist Howard Solomon. There's a moat. There's a replica ship. There's a lot of puns. It's the most Florida thing Florida ever forgot to tell you about.",
        "visit": "In rural Ona, Hardee County, about an hour east of Sarasota. Check hours and tour times before the drive.",
        "source_name": "Sarasota Magazine",
        "source_url": "https://www.sarasotamagazine.com/travel-and-outdoors/2023/12/solomons-castle-ona-florida",
        "image_prompt": "Photorealistic, over-the-top scene of a gleaming silver metal-plated castle with turrets rising out of a lush Florida swamp, a moat with a replica wooden sailing ship docked beside it, stained glass windows glowing, cypress trees and palms, blazing sunset reflecting off the metal walls, cinematic movie-still look, no people, no readable text, no logos",
    },
    {
        "slug": "devils-millhopper",
        "name": "The Devil's Millhopper",
        "city": "Gainesville",
        "kind": "Mystery",
        "emoji": "🕳️",
        "blurb": "A giant sinkhole about 120 feet deep, with little waterfalls trickling down its sides and a rainforest at the bottom. Old stories say the fossils and bones found down there were the devil's leftovers. The state park just calls it a geology lesson with a lot of stairs.",
        "visit": "Devil's Millhopper Geological State Park, Gainesville. A boardwalk staircase goes to the bottom.",
        "source_name": "Florida State Parks",
        "source_url": "https://www.floridastateparks.org/parks-and-trails/devils-millhopper-geological-state-park",
        "image_prompt": "Photorealistic, over-the-top view looking down into an enormous funnel-shaped Florida sinkhole filled with ferns and mini rainforest, thin waterfalls trickling down the limestone walls, a long wooden boardwalk staircase zigzagging into misty green depths, dramatic shafts of light and a faintly ominous glow at the bottom, cinematic, no people, no readable text, no logos",
    },
    {
        "slug": "stiltsville",
        "name": "Stiltsville",
        "city": "Biscayne Bay, Miami",
        "kind": "Strange",
        "emoji": "🏚️",
        "blurb": "A handful of wooden houses standing on stilts in the middle of Biscayne Bay, leftovers of a once-rowdy offshore hangout that started in the 1930s. No roads, no neighbors, just water and the Miami skyline. It's a ghost town that floats. Sort of.",
        "visit": "Inside Biscayne National Park; reachable only by boat. The park and its partners run guided tours.",
        "source_name": "National Park Service",
        "source_url": "https://www.nps.gov/bisc/learn/historyculture/stiltsville.htm",
        "image_prompt": "Photorealistic, over-the-top scene of colorful old wooden houses standing on tall stilts in the middle of shallow turquoise Biscayne Bay, a distant hazy city skyline on the horizon, storm clouds gathering behind with a golden sunset breaking through, a small boat approaching, pelicans perched on railings, cinematic, no people visible, no readable text, no logos",
    },
]
