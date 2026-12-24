"""Story content for Florida Man Times.

Add a new story by inserting a dict at the TOP of STORIES (newest first), then run:
    python3 build.py
Voice and safety rules: see STYLE.md.

Fields:
  quick   - 2-3 sentence "quick take" shown at the top (the whole story in 20 seconds)
  body    - list of paragraphs; a paragraph starting with "## " becomes a subhead.
            The first 2 paragraphs show right away; the rest sits behind "Keep reading".
  sources - list of (name, url); the first one is the main source.
"""

STORIES = [
{'slug': 'florida-emergency-order-santa-no-permits-renews-itself-every-year',
 'title': "Florida Declares a Christmas Eve Emergency for Santa, and This Year's Order Renews Itself Forever",
 'dek': 'No permits, no inspections, no paperwork. And Santa never has to reapply, which is more than anyone at the DMV can say.',
 'category': 'Wild Florida',
 'location': 'Tallahassee, Leon County',
 'date': '2026-12-24',
 'emoji': '🎅',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top night scene at a Florida agricultural inspection station on a palm-lined highway: a '
                 'gleaming red wooden sleigh piled high with wrapped presents and crates of oranges cruising straight through an open '
                 'checkpoint gate a few feet off the ground, nine reindeer in mid-air above the lanes, a fictional inspector in a khaki '
                 'uniform and Santa hat waving it through with a giant ceremonial rubber stamp, a stack of official-looking paperwork '
                 'blowing away in the wind, warm sodium lights, a full moon over the palms, cinematic news-photo look, invented fictional '
                 'people only, no logos, no readable text',
 'quick': 'Florida Agriculture Commissioner Wilton Simpson issued Emergency Order 2026-CHRISTMAS, which lets Santa make his Christmas Eve '
          'deliveries without permits, inspections, paperwork or other government approval. The order takes effect Dec. 24 and, according '
          "to reports, applies automatically every year after this, so Santa never has to renew it. Simpson's office is also offering free "
          'personalized "Certificates of Clearance" for Florida kids.',
 'body': ['Every state has a Christmas tradition. Some light a tree. Some sing carols. Florida declares a state of emergency so a man can '
          'land a sleigh on your roof without filling out a form.',
          'It is the most Florida thing the government does all year, and this year it went one step further: the paperwork now renews '
          'itself. Forever.',
          '## The order',
          'Florida Agriculture Commissioner Wilton Simpson announced Emergency Order 2026-CHRISTMAS this week, WFLA reported. The point, '
          "according to the commissioner's office, is to make sure Santa is not slowed down by permits, paperwork, inspections, approvals "
          'or any other government red tape on his way through the state.',
          "In plain English: the man in the red suit has the full support of the State of Florida and does not need anyone's permission to "
          'do his job. Try telling that to your HOA.',
          'Simpson put it simply in a statement: "we\'re happy to make sure he\'s welcome here."',
          '## The twist: no renewal required',
          "Here is the part that makes this year's version special. The order takes effect Thursday, Dec. 24, and applies automatically "
          'every year after that, according to WFLA and the Tampa Free Press. Santa does not have to renew his authorization.',
          "Think about what that means. Floridians renew their driver's licenses, boat registrations, fishing licenses, hurricane shutters "
          'permits and patience on I-4 on a regular schedule. Santa just got a lifetime pass. Experts agree: this is the single greatest '
          'government efficiency move in state history.',
          '## A long paper trail of holiday whimsy',
          "This is not the first time Tallahassee has rolled out the red carpet. The department's 2023 order, signed by Simpson, declared "
          'Florida the "Free State of Christmas." It waived the state\'s certificate-of-animal-movement rule for Santa\'s nine flying '
          'reindeer, waived weight and size limits on "magical flying sleighs," and let Santa skip all 23 of Florida\'s agricultural '
          'inspection stations.',
          'That 2023 order also invited him to Florida\'s state forests with fees waived and encouraged families to leave out "Fresh From '
          'Florida" snacks. Somewhere, a reindeer is still thinking about a strawberry.',
          'It goes back further. In 2020, under then-Commissioner Nikki Fried, the department issued Mr. and Mrs. Claus a Certificate of '
          "Animal Movement, CBS Miami reported. The state veterinarian even said Rudolph's red nose was not a health concern. Florida, it "
          'turns out, has been doing reindeer paperwork longer than some people have been doing their taxes.',
          '## Certificates for the kids',
          'Simpson\'s office also began offering personalized "Certificates of Clearance" for Florida children last week, according to the '
          'reports. Families can request one through the Florida Department of Agriculture and Consumer Services. It is official proof '
          "that Santa is cleared to land, which should settle a few backseat arguments on the drive home from Grandma's.",
          '## What happens next',
          'Tonight, Santa crosses into Florida airspace, skips the inspection stations, ignores the sleigh weight limit and lands on roofs '
          'from Pensacola to Key West without a single stamp. The state is fine with it. The order says so.',
          'And next year? Same thing. No forms, no renewal, no waiting on hold. Florida finally found a way to make government paperwork '
          'disappear. It only took a man who lives at the North Pole.'],
 'sources': [('WFLA (Tampa)',
              'https://www.wfla.com/news/florida/emergency-order-issued-to-clear-the-way-for-santa-to-deliver-presents-to-florida/'),
             ('Tampa Free Press',
              'https://www.tampafp.com/no-permits-no-paperwork-florida-clears-santa-claus-for-christmas-eve-deliveries/'),
             ('Florida Department of Agriculture, Emergency Order 2023-CHRISTMAS (PDF)',
              'https://ccmedia.fdacs.gov/content/download/115056/file/Santa-EO-2023.pdf'),
             ('CBS Miami (2020)', 'https://www.cbsnews.com/miami/news/florida-clears-santas-visit-issues-permit-for-animal-movement/')],
 'source_name': 'WFLA (Tampa)',
 'source_url': 'https://www.wfla.com/news/florida/emergency-order-issued-to-clear-the-way-for-santa-to-deliver-presents-to-florida/'},
{'slug': 'georgia-cold-stunned-manatee-875-pounds-truck-ride-seaworld-orlando',
 'title': 'An 875-Pound Manatee Got Too Cold in Georgia. So He Got a Truck Ride to Orlando',
 'dek': 'He was found in a power plant outflow near Savannah. Now he is snacking on romaine lettuce at SeaWorld.',
 'category': 'Wild Florida',
 'location': 'Orlando, Orange County',
 'date': '2026-12-24',
 'emoji': '🦭',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top scene on a Florida interstate at dusk: the open back of a plain white box truck revealing a '
                 'huge gray manatee resting on a padded stretcher in a shallow tub, wearing a tiny knit winter scarf, a wet towel over its '
                 'back, two fictional rescuers in rain jackets giving it a thumbs-up, palm trees and an orange sunset ahead, a frosty '
                 'Georgia sign-free riverbank fading in the rearview, warm cinematic news-photo look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': 'A young male manatee weighing 875 pounds was pulled out of 62-degree water at the warm-water outflow of a plant on the Savannah '
          'River near Port Wentworth, Georgia, showing signs of cold stress. Rescuers drove him roughly four hours to SeaWorld Orlando, '
          'where he is stable and eating romaine lettuce. He will be released once he recovers.',
 'body': ['Every winter, Florida gets a flood of visitors from up north who are sick of the cold. Most of them drive down I-95 in a '
          'minivan. This one weighed 875 pounds and rode in a box truck.',
          'Meet patient 26-39, a young male manatee who made the most Floridian decision possible: he got too chilly in Georgia and caught '
          'a ride to Orlando.',
          '## Trouble on the Savannah River',
          'The manatee was found in muddy water at the warm-water outflow of the Savannah Plant, which connects to the Savannah River near '
          'Port Wentworth, Georgia, according to FOX Weather and FOX 35 Orlando. The water there was about 62 degrees.',
          'That is a problem. Manatees need water of at least 68 degrees, and below that they can suffer cold stress, which is exactly '
          'what rescuers say he was showing.',
          'In other words, he did what a lot of us would do in a cold snap: he parked himself next to the heater. It just was not enough.',
          '## The road trip',
          'The Georgia Department of Natural Resources and the SeaWorld Orlando rescue team pulled him out, with the U.S. Fish and '
          "Wildlife Service coordinating, FOX Weather reported. Florida's FWC, Clearwater Marine Aquarium Research Institute, the "
          'Jacksonville Zoo and Botanical Gardens and Savannah State University helped too.',
          'Crews loaded him into a box truck for a trip of roughly four hours south to SeaWorld Orlando. Picture the most expensive, most '
          'carefully driven snowbird commute in history, with no stops for boiled peanuts.',
          '## Recovering in Orlando',
          'SeaWorld says he is stable and eating. FOX 35 reported he is working through romaine lettuce while staff keep an eye on how '
          'much he takes in.',
          'Rescuer Candy Moore noted that a manatee with his build should weigh closer to 1,000 pounds, so he has some catching up to do. '
          'Her update on his progress: "So far, so good."',
          "He is SeaWorld Orlando's 39th animal rescue of 2026, which is where the very unglamorous name 26-39 comes from. He does not "
          'have a real name yet. According to FOX 35, the team plans to vote on one once he is healthy, probably inspired by where or how '
          'he was rescued.',
          'We would like to formally nominate "Snowbird."',
          '## What happens next',
          'If his recovery stays on track, he will move to a bigger pool, then be tagged and released back into the wild, according to '
          'SeaWorld and Georgia DNR.',
          'Until then, he is doing what every Georgian who has ever retired to Florida does: resting in warm water, eating salad and '
          'wondering why he did not come down sooner.',
          'If you see a manatee in trouble in Florida, call the FWC Wildlife Alert Hotline at 888-404-3922.'],
 'sources': [('FOX 35 Orlando', 'https://www.fox35orlando.com/news/manatee-rescued-from-ga-now-recovering-seaworld-orlando'),
             ('FOX Weather', 'https://www.foxweather.com/earth-space/cold-stunned-manatee-discovered-georgia-river-recovering-seaworld')],
 'source_name': 'FOX 35 Orlando',
 'source_url': 'https://www.fox35orlando.com/news/manatee-rescued-from-ga-now-recovering-seaworld-orlando'},
{'slug': 'burmese-python-33-feet-up-cabbage-palm-usgs-tree-climbing-study',
 'title': 'A Young Burmese Python Kept Showing Up 33 Feet Up a Florida Palm Tree. Scientists Have Questions',
 'dek': 'Researchers radio-tracked 356 pythons in Big Cypress for seven years. Some of them were basically sunbathing in the treetops.',
 'category': 'Wild Florida',
 'location': 'Big Cypress National Preserve, Collier County',
 'date': '2026-12-24',
 'emoji': '🐍',
 'color': '#4d7c0f',
 'image_prompt': 'Photorealistic, over-the-top Everglades scene on a bright winter morning: a long patterned Burmese python draped '
                 'casually across the top of a very tall cabbage palm, coiled in the fronds like it is lounging on a pool float, sunbeams '
                 'hitting it, far below in a sawgrass marsh a fictional biologist in a wide-brim hat and waders holding up a '
                 'radio-tracking antenna and staring straight up in disbelief, a white egret flying past at eye level with the snake, '
                 'misty cypress domes in the distance, cinematic wildlife-photo look, invented fictional people only, no logos, no '
                 'readable text',
 'quick': 'A U.S. Geological Survey-led study radio-tracked 356 Burmese pythons in Big Cypress National Preserve from 2017 to 2024 and '
          'found they sometimes climb trees, mostly in December and January, likely to bask. One half-pound juvenile was found about 33 '
          'feet up a cabbage palm on seven checks in 2021. Researchers say knowing when pythons climb could help removal efforts.',
 'body': ['Florida has spent years teaching people to look down when they hike the Everglades. Check the trail. Check the water. Check the '
          'boots.',
          'Turns out you should also look up. Way up.',
          '## The study',
          'Researchers from the U.S. Geological Survey, the University of Florida and the National Park Service radio-tracked 356 Burmese '
          'pythons, 188 adults and 168 juveniles, in Big Cypress National Preserve from November 2017 to December 2024, according to a '
          'USGS summary of the work. The study, led by USGS biologist Lisa McBride, was published in the Journal of Herpetology.',
          'The team logged more than 4,000 location checks. Most of the time, the snakes were where you would expect an invasive swamp '
          'monster to be. But every so often, they were in the trees.',
          '## The palm-tree python',
          "The headliner is a young female, roughly half a pound, A-Z Animals reported from the study's data tables. Researchers found her "
          'about 33 feet up a cabbage palm on seven separate checks between Feb. 9 and May 5, 2021. All told, she was in a tree on 24 of '
          '71 checks.',
          'Thirty-three feet is about three stories. That is higher than most Florida condos are allowed to build near the beach. This '
          'snake had a better view than the penthouse.',
          'An adult male weighing 35.5 pounds was found about 26 feet up a willow in December 2023, and the data show him at 23 to 26 feet '
          'across three winters, according to the same analysis.',
          '## Winter sunbathers',
          'Climbing was not common. USGS says it showed up in fewer than 3% of observations, but about 14% of adults and 17% of juveniles '
          'were seen in a tree or shrub at least once.',
          'The timing is the interesting part. Both adults and juveniles were most likely to be up high in the cooler, dry months, '
          'especially December and January, and most adults seen in trees then were basking. In other words, while you are wearing a '
          'hoodie to Publix, pythons are climbing toward the sun like retirees chasing the last warm spot on the pool deck.',
          'Smaller snakes climbed more, and the odds of finding a python in a tree dropped as the snake got heavier. The biggest snake '
          'tracked weighed 177 pounds. The heaviest one ever found in a tree was 67, and the big ones favored sturdy trees like Brazilian '
          'peppertrees and live oaks. Physics still applies in the Everglades.',
          '## Why it matters',
          'Pythons are famously hard to find. USGS says the chance of detecting any one python can be under 5%. Knowing that they head up '
          'into the trees in the dead of winter could help crews searching for them.',
          'There is also a bird angle. Researchers did not see a python eat a bird in a tree during the study, USGS says. But earlier '
          'Everglades research documented pythons eating nests of birds like great egrets and white ibises, and adult tree use overlaps '
          'with wading-bird nesting season. USGS stresses the climbing has not been shown to cause bird declines and calls it a topic for '
          'more research.',
          '## The takeaway',
          'So the next time you are paddling Big Cypress and something long and patterned is draped over a palm frond, do not assume it is '
          'a garden hose a hurricane left behind.',
          'In Florida, even the trees need a second look.'],
 'sources': [('A-Z Animals', 'https://a-z-animals.com/articles/burmese-pythons-trees-big-cypress-33-feet-palm-study/'),
             ('U.S. Geological Survey',
              'https://www.usgs.gov/centers/fort-collins-science-center/news/branching-out-new-study-reveals-when-invasive-pythons-take'),
             ('USGS publication: Arboreal habitat use of invasive Burmese pythons',
              'https://www.usgs.gov/publications/arboreal-habitat-use-invasive-burmese-pythons-southern-florida')],
 'source_name': 'A-Z Animals',
 'source_url': 'https://a-z-animals.com/articles/burmese-pythons-trees-big-cypress-33-feet-palm-study/'},
{'slug': 'california-deer-tags-reprinted-on-work-printer-three-arrested-fresno',
 'title': 'California Man Accused of Reprinting Deer Tags on His Work Printer. Three Arrested',
 'dek': 'Wildlife officers say the office printer was doing more than quarterly reports. Nine deer and a pile of tags were seized.',
 'category': 'Across America',
 'state': 'California',
 'location': 'Fresno, California',
 'date': '2026-12-24',
 'emoji': '🦌',
 'color': '#92400e',
 'image_prompt': 'Photorealistic, over-the-top scene in a drab fluorescent-lit office copy room late at night: a big beige office printer '
                 'spewing an endless stream of bright orange hunting tags that pile up on the floor like confetti, a mounted deer head '
                 'peeking in from the doorway with a suspicious expression, a fictional man in a camo jacket and office lanyard frozen '
                 'mid-reach for the paper tray, a game warden flashlight beam cutting through the dark from the hallway, cinematic tabloid '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'California Department of Fish and Wildlife officers say one suspect used his workplace printer to reprint valid deer tags and '
          'handed them to associates so they could kill more than the two deer allowed per licensed hunter each year. Three people were '
          'arrested after search warrants were served in Fresno and Clovis, and officers seized at least nine illegally taken deer.',
 'body': ['Every office has a printer story. Somebody printed 400 pages of a recipe blog. Somebody jammed it with cardstock. Somebody left '
          'their tax return in the tray.',
          'In Fresno County, wildlife officers say somebody used theirs to print deer.',
          '## The scheme',
          'According to the California Department of Fish and Wildlife, one suspect used a printer at his workplace to reprint valid deer '
          'tags and passed them out to associates, For The Win (USA Today) reported. The extra tags let them take more deer than the legal '
          'limit of two per licensed hunter each year.',
          'Investigators believe the operation had been running since 2021.',
          'Mock-serious note to every IT department in America: please check your print logs. You may be running a hunting lodge.',
          '## The bust',
          'CDFW officers served search warrants in Fresno and Clovis on the Friday before the reports came out, according to the coverage. '
          'Three people were arrested and booked into the Fresno County Jail.',
          'Officers seized at least nine illegally taken deer and several reprinted tags they believe are tied to the scheme, along with '
          'firearms, hunting gear and deer meat.',
          'The charges include felony wildlife violations, and more could be filed, according to the reports.',
          '## Why it matters',
          'Tags are how states keep hunting sustainable. They cap how many animals come out of the woods each season. Copying them is like '
          'photocopying concert wristbands, except the band is the deer population.',
          'The California Statewide Law Enforcement Association, which publicized the arrests, said going over the legal limit hurts '
          'conservation. Its president, Alan Barcelona, said it "limits opportunities for law-abiding hunters."',
          '## Florida, take notes',
          'Florida has seen its share of wildlife paperwork schemes, from fake fishing licenses to creative boat registrations. But '
          'reprinting big-game tags on the company printer, for years, is a level of commitment usually reserved for people stealing '
          'office supplies.',
          'All three suspects are presumed innocent until proven guilty. The printer, sadly, has not been asked for comment, and it is '
          'probably out of toner.'],
 'sources': [('For The Win (USA Today) via Yahoo News',
              'https://www.yahoo.com/news/us/articles/poachers-allegedly-bizarre-scheme-fake-223320724.html'),
             ('KMPH Fox 26', 'https://kmph.com/news/local/three-arrested-in-illegal-deer-tag-reprint-scheme')],
 'source_name': 'For The Win (USA Today) via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/us/articles/poachers-allegedly-bizarre-scheme-fake-223320724.html'},
{'slug': 'kentucky-loose-emu-captured-murray-headphone-bag-blanket',
 'title': 'Kentucky Emu Runs Loose Through Murray Until Officers Cover Its Head With a Headphone Bag',
 'dek': 'Four officers, three deputies, an off-duty animal control director, some rope and a blanket. Twenty minutes, start to finish.',
 'category': 'Across America',
 'state': 'Kentucky',
 'location': 'Murray, Kentucky',
 'date': '2026-12-24',
 'emoji': '🐦',
 'color': '#78350f',
 'image_prompt': 'Photorealistic, over-the-top scene in a small-town Kentucky shopping-center parking lot on a gray winter afternoon: a '
                 'tall shaggy emu sprinting between parked cars with its long legs mid-stride, a fictional police officer diving after it '
                 'holding a small zip-up headphone pouch like a lasso, a sheriff deputy with a coil of rope and a woman in a fleece jacket '
                 'holding out a plaid blanket like a matador, a livestock trailer waiting nearby, shoppers watching with phones up, '
                 'cinematic tabloid news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'An emu that apparently escaped from a Graves County home was caught Sunday afternoon on the north side of Murray, Kentucky, '
          'about 20 minutes after police got the call. Officers covered its head with a headphone storage bag, tied its legs with rope and '
          'wrapped it in a blanket. Its owners, who bought three emus about two weeks earlier, picked it up Monday.',
 'body': ['In Florida, when a large bird goes rogue, it is usually a sandhill crane holding up traffic in The Villages. Kentucky decided '
          'to go bigger.',
          'On Sunday, an emu went sprinting through Murray, and it took a small army and one headphone case to stop it.',
          '## The call',
          'Murray police got the call around 1:42 p.m. Sunday, Dec. 20, the Murray Ledger & Times reported. The first sighting put the emu '
          'near Sherri Lane and North 19th Street. Before anyone caught up with it, the bird had been running down the roads.',
          'Officials believed it was the same emu reported loose in neighboring Graves County earlier that week. So this was not a quick '
          'jog. This was a tour.',
          '## The capture',
          "Responders cornered it on the north side of town near Lowe's Drive and Transit Way, according to the Ledger. About four Murray "
          "officers, three Calloway County sheriff's deputies and Calloway County Animal Control Director Emily Cook, who was off duty and "
          'came anyway, were part of the effort.',
          'Nobody had a tranquilizer gun. What they had was improvisation. Cook described an officer using a headphone storage bag to '
          "cover the emu's head, which tends to calm a bird down. Animal control brought ropes for its legs, and the bird was wrapped in a "
          'blanket.',
          'Total time from call to capture: about 20 minutes. Some of the crew got minor cuts on their hands, but everyone was mostly '
          'fine, the paper reported.',
          'Mock-serious public safety note: emus are large, flightless and, as Cook pointed out, very powerful in the legs. Do not try the '
          'headphone-bag trick on your own. Leave it to professionals and their accessories.',
          '## The ride home',
          'Bethany Wilhelm-Atkins, owner of A Place to Be Farm Sanctuary, showed up with her trailer to haul the bird to the Calloway '
          'County Animal Shelter. She warned that the birds need serious fencing. In her words: "They\'re so tall and they can jump '
          'relatively high."',
          'Wilhelm-Atkins has history here. Back in November 2015, a different emu got loose and roamed southern Murray, and she was '
          'charged and bruised during that capture, the Ledger noted. Murray, it seems, is a two-emu town.',
          '## Case closed',
          'The emu spent the night in a concrete enclosure at the shelter. Officials tracked down the owners, who had bought three emus '
          'about two weeks earlier and did not realize one was missing. They picked it up Monday morning and are working on better '
          'fencing.',
          'Florida, consider this a friendly challenge. You have the iguanas, the pythons and the occasional kangaroo. But Kentucky just '
          'subdued an emu with a headphone case.'],
 'sources': [('Murray Ledger & Times',
              'https://www.murrayledger.com/news/loose-emu-captured-after-multi-agency-effort/article_802fb441-db44-44e0-8c6f-203d83621b82.html'),
             ('KFVS12', 'https://www.kfvs12.com/2026/12/21/western-ky-animal-shelter-searching-captured-emus-owner/')],
 'source_name': 'Murray Ledger & Times',
 'source_url': 'https://www.murrayledger.com/news/loose-emu-captured-after-multi-agency-effort/article_802fb441-db44-44e0-8c6f-203d83621b82.html'},
{'slug': 'jupiter-bagel-heist-golf-cart-getaway-four-arrested',
 'title': 'Florida Men Accused of a $133 Bagel Heist, Then a Golf Cart Getaway Down the Sidewalk With No Lights',
 'dek': 'Police say one of them was still holding a bagel at the traffic stop. Another bagel, half-eaten, was lying next to the cart.',
 'category': 'Florida Man',
 'location': 'Jupiter, Palm Beach County',
 'date': '2026-12-23',
 'emoji': '🥯',
 'color': '#d97706',
 'image_prompt': 'Photorealistic, over-the-top pre-dawn scene on a quiet suburban Florida sidewalk lined with palm trees: four fictional '
                 'young men in hoodies and flip-flops crammed onto a small white golf cart with its headlights off, one of them frozen '
                 'mid-bite on a giant bagel, another hugging two overstuffed brown paper bags with bagels spilling out, a lone half-eaten '
                 'bagel lying on the pavement in a dramatic spotlight, police lights washing everything in blue and red, a delivery worker '
                 'in an apron stepping out of a dark sedan and pointing, early morning mist, cinematic tabloid news-photo look, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'Jupiter police say four men, ages 20 and 21, were arrested Sunday after bags of bagels worth $133.20 went missing from a Bagel '
          "Boyz delivery van. Officers had been called to a disturbance at a McDonald's on Military Trail around 5 a.m., then stopped a "
          'golf cart carrying four men down a sidewalk with no lights, where police say one man was holding a bagel and another had two '
          'big paper bags. All four face a felony charge of burglary of an unoccupied conveyance.',
 'body': ['Every great heist movie has a getaway car. This one, Jupiter police say, had a golf cart. With the lights off. On the sidewalk. '
          'Carrying four grown men and a load of carbs.',
          'It all happened before sunrise on Sunday, and by the time it was over, four young men were headed to the Palm Beach County Jail '
          'on a felony charge, and a bagel delivery driver had the most satisfying morning of his career.',
          "## It started at McDonald's",
          'According to a Jupiter Police Department arrest affidavit described by CBS12, officers were called shortly after 5 a.m. to the '
          "McDonald's at 5480 Military Trail. The report: four men causing a disturbance inside.",
          'By the time police got there, the group was gone. They had left, police say, in a golf cart.',
          'Nothing says "early Sunday in Palm Beach County" quite like a four-man golf cart rolling away from the Golden Arches before '
          'dawn. It is basically the official state vehicle of bad decisions.',
          '## The traffic stop',
          'An officer later spotted a golf cart with four men aboard, cruising along a sidewalk near South Central Boulevard and '
          'Innovation Way with no lights on, police said. So the officer pulled it over.',
          'That is when, in the words of the affidavit summary, things got unusual. Police say a 21-year-old in the cart was holding a '
          'bagel. A 20-year-old had two large paper bags.',
          'Mock-serious note to the jury of public opinion: holding a bagel is not a crime. Holding a bagel during a traffic stop, while '
          'sitting next to two giant bags of more bagels, at 5 in the morning, is what lawyers call "a bad look."',
          '## The bagel man arrives',
          'Then, moments later, a black Honda Accord pulled up. Out stepped a man wearing a Bagel Boyz shirt, police said, and he had a '
          'story to tell.',
          'He told officers he had been loading a delivery van outside the bagel shop when he noticed several bags were missing. He saw a '
          'golf cart heading away, so he followed it, all the way to the spot where police had just pulled it over.',
          'Imagine the timing. You chase your stolen bagels through Jupiter in the dark, and the police have already done the hard part '
          'for you. That is not a pursuit. That is room service.',
          '## The evidence',
          'Police said the bags in the golf cart carried the same "main dining" label as the bags missing from the van. An officer also '
          'noticed a half-eaten bagel lying on the ground right next to the cart.',
          'Detectives have cracked cases with less. A half-eaten bagel at the scene is the breakfast version of a smoking gun, if the gun '
          'were toasted and had a schmear.',
          'The employee put the value of the missing bagels at $133.20 and told police he was willing to press charges on behalf of Bagel '
          'Boyz, according to the report.',
          '## What the charge means',
          'All four men, ages 20 and 21, from Jupiter, Palm Beach Gardens and Tequesta, were arrested on a felony charge of burglary of an '
          'unoccupied conveyance, police said. A delivery van counts as a conveyance under Florida law.',
          "Under Florida's burglary statute, burglary of an unoccupied conveyance is a third-degree felony, which carries up to five years "
          'in prison and a fine of up to $5,000. That is a lot of exposure for roughly $133 worth of everything bagels, or whatever was in '
          'those bags.',
          'Florida, of course, has a long and proud history of food-related arrests, from fights over drive-thru orders to people chased '
          'down over stolen seafood. The bagel now takes its seat at the table.',
          'All four are presumed innocent. The golf cart has not been charged, and the half-eaten bagel, sadly, did not survive the '
          'investigation.'],
 'sources': [('CBS12 News (WPEC)',
              'https://cbs12.com/news/local/bagel-bandits-four-arrested-in-jupiter-after-alleged-bagel-heist-golf-cart-getaway'),
             ('Florida Statutes § 810.02 (Burglary)', 'https://www.flsenate.gov/Laws/Statutes/2024/810.02')],
 'source_name': 'CBS12 News (WPEC)',
 'source_url': 'https://cbs12.com/news/local/bagel-bandits-four-arrested-in-jupiter-after-alleged-bagel-heist-golf-cart-getaway'},
{'slug': 'cape-coral-woman-moonwalks-during-dui-sobriety-test-palm-tree',
 'title': 'Florida Woman Moonwalks During Her DUI Sobriety Test After a Palm Tree Ends Her Drive, Police Say',
 'dek': 'The walk-and-turn test asks you to walk forward. Police say she chose a different direction, and the Stanley cup in the car did '
        'not help.',
 'category': 'Florida Woman',
 'location': 'Cape Coral, Lee County',
 'date': '2026-12-23',
 'emoji': '🕺',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top night scene on a palm-lined Florida parkway: a fictional young woman in a sparkly going-out '
                 'top gliding backward on the asphalt in a perfect moonwalk pose, one foot pointed, under the crossing beams of police '
                 'flashlights, a stunned fictional officer holding a notepad with his jaw dropped, a small sedan with a crumpled front end '
                 'resting against a leaning palm tree behind them, a giant insulated tumbler glowing on the car hood like a trophy, blue '
                 'and red light washing over a quiet strip mall, cinematic tabloid news-photo look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': 'A 25-year-old woman is charged with DUI after Cape Coral police say she sped off Cape Coral Parkway, hit a palm tree in front '
          'of Bimini Square, then started to moonwalk during the walk-and-turn part of her field sobriety test. Officers say they found a '
          'mixed drink in a Stanley bottle in her car, and her breath tests came back at 0.162 and 0.167, about double the legal limit. '
          'She faces DUI with a blood-alcohol level of 0.15 or higher and DUI with property damage.',
 'body': ['Some people freeze under pressure. Some people cry. And some people, police say, reach deep into 1983 and pull out the single '
          'most famous dance move in the history of the world.',
          'Cape Coral police say that is what happened during a roadside DUI test on Cape Coral Parkway, right after a palm tree in front '
          'of Bimini Square took the hit of its life.',
          '## The crash',
          'According to Cape Coral police, a witness saw a car speeding before it left the road, hit a curb and the sidewalk area, and '
          'slammed into a palm tree outside Bimini Square.',
          'A caller described serious front-end damage. Then, the witness said, the driver got back on the road, crossed three lanes of '
          'traffic and came to rest on the median curb. Not a great parking job, but in fairness, the palm tree had already taken the good '
          'spot.',
          'Officers found a 25-year-old woman alone in the car. She told them she had been trying to make a U-turn when another vehicle '
          'cut her off and made her lose control. Police say they believe she was at fault.',
          '## The officer takes notes',
          'The officer wrote that her speech was slurred, she was slow to respond and she seemed very confused, according to WBBH. Her '
          'eyes were described as droopy, watery and bloodshot, and the officer said he smelled alcohol on her breath.',
          'She agreed to field sobriety exercises. That is where the night took a turn. Or, more precisely, a glide.',
          '## The moonwalk',
          'The walk-and-turn test is simple on paper: walk a straight line, heel to toe, turn, and walk back. It is built to test balance '
          'and whether you can follow directions.',
          'Police say she started to moonwalk during it.',
          'We are not legal experts, but we are fairly sure the walk-and-turn does not award style points. There is no judge holding up a '
          '9.5. The officer is not going to toss a single sequined glove onto the median.',
          'Mock-serious note for every driver in Lee County: if a police officer asks you to walk forward, the backward version, however '
          'smooth, does not count as extra credit.',
          '## The Stanley cup',
          'While inventorying the car, officers found a mixed drink inside a Stanley water bottle, police said. The tumbler that launched '
          'a thousand TikToks has now officially appeared in a Southwest Florida arrest report, which is somehow the least surprising part '
          'of this story.',
          "At the Cape Coral police station, she gave two breath samples. They came back at 0.162 and 0.167. Florida's legal limit is "
          '0.08.',
          '## What the charges mean',
          'She is charged with DUI with a blood-alcohol level of 0.15 or higher and DUI with property damage, according to WBBH.',
          "Under Florida's DUI law, a first conviction with a blood-alcohol level of 0.15 or higher carries a fine of $1,000 to $2,000 and "
          'up to nine months in jail, compared with $500 to $1,000 and up to six months for a standard first DUI. A DUI that damages '
          "someone else's property is a first-degree misdemeanor on its own.",
          'Florida, of course, has a long tradition of creative sobriety tests. Drivers around the state have been caught on camera doing '
          'cartwheels, ballet and Irish jigs for deputies. The moonwalk now joins the routine.',
          'She is presumed innocent, and the palm tree, while shaken, is expected to keep standing. Which, on that particular night, made '
          'it the steadiest thing on Cape Coral Parkway.'],
 'sources': [('WBBH / Gulf Coast News', 'https://www.gulfcoastnewsnow.com/article/cape-coral-pkwy-dui-palm-tree-crash-moonwalk/74772087'),
             ('Florida Statutes 316.193 (Florida Senate)', 'https://m.flsenate.gov/statutes/316.193')],
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/cape-coral-pkwy-dui-palm-tree-crash-moonwalk/74772087'},
{'slug': 'leesburg-dying-mans-home-deed-jailed-notary-stamp',
 'title': "Florida Woman Accused of Taking a Dying Man's Home With a Deed Stamped by a Notary Who Was in Prison",
 'dek': 'The deed says he signed it from the ICU. The notary says he was a year into a five-year sentence at the time. His stamp, '
        'apparently, was not.',
 'category': 'Florida Woman',
 'location': 'Leesburg, Lake County',
 'date': '2026-12-23',
 'emoji': '📜',
 'color': '#92400e',
 'image_prompt': 'Photorealistic, over-the-top courtroom-drama scene in a dim Florida county records office: a single official-looking '
                 'deed document floating in a dramatic spotlight above a cluttered counter, a giant shiny notary stamp hovering beside it '
                 'trailing a chain that leads off toward a shadowy jail-cell doorway in the background, a small modest ranch house glowing '
                 'inside a snow globe on the counter, a fictional clerk peering over her glasses in disbelief, dust motes in the light, '
                 'cinematic noir news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A 50-year-old Leesburg woman is charged with exploitation of an elderly person after Lake County investigators say a forged '
          '"transfer on death" deed handed her a 64-year-old man\'s home while he was dying in intensive care. The deed was notarized '
          'under the name and stamp of a notary who was in state prison at the time and says he never saw it. A judge voided the deed in '
          'October, and she has pleaded not guilty.',
 'body': ['In Florida you can buy a house with cash, with a mortgage, or with a winning scratch-off. Investigators in Lake County say they '
          "found a fourth method, and it requires only one piece of paper and somebody else's notary stamp.",
          'The trouble is whose stamp it was. According to records cited by Realtor.com and WKMG, the notary listed on the deed was '
          'sitting in a state prison on the day he supposedly watched it being signed.',
          '## The paperwork',
          'The house is a modest three-bedroom, two-bath home on Treasure Island Road in Leesburg, bought in 2006 for $84,900, Realtor.com '
          'reported. Its owner, a 64-year-old man, was admitted to UF Health Leesburg Hospital on Jan. 21, 2025, and moved to intensive '
          'care about two days later.',
          'On Jan. 28, 2025, five days into his ICU stay, a "Transfer on Death Deed" was purportedly signed. That kind of deed names '
          'someone to receive a property when the owner dies, usually skipping probate. This one named a 50-year-old Leesburg woman.',
          'Three days later, his doctor noted he was very frail and could not answer questions, according to the records. He moved to '
          'hospice on Feb. 3 and died Feb. 4. The deed was recorded with the Lake County Clerk of Court the next morning, at 11:47 a.m. '
          'The recording fee was $27.',
          'His sister has said he could not have signed anything.',
          '## The notary who was otherwise engaged',
          'The deed was notarized under the name and official seals of a Florida notary. There was just one scheduling conflict. Records '
          'show he had been sentenced in March 2024 to five years in prison for resisting an officer with violence in Suwannee County, so '
          'on the day of the signing he was about a year into that sentence.',
          'In a sworn statement, the notary said he did not witness the signing and that the signature on the deed was not his. He told '
          'investigators he did not know his notary stamp was missing. State investigators say the stamp was obtained and used unlawfully '
          'by a third party, and he is not accused of any role.',
          'Florida notaries are supposed to watch people sign. Watching from a prison bunk is, as far as we can tell, not covered in the '
          'handbook.',
          '## Her side',
          "According to WKMG, the woman told investigators a mobile notary who identified himself by that notary's name showed up with "
          'credentials she believed were authentic, plus two witnesses she said she did not know. It is still unclear who actually '
          'notarized the deed.',
          '## Getting the house back',
          "The man's family went to court. On Oct. 6, 2026, Lake County Circuit Judge Brian Welke ruled for the estate, voided the deed, "
          'ordered the home returned and barred the defendants from trying to take it again. The judge found the defendants committed '
          'fraud in the execution of the document.',
          'It took roughly 20 months. His sister summed it up to Realtor.com: "One piece of paper has caused a lot of problems."',
          '## What happens next',
          'The woman was booked into the Lake County jail on Nov. 3 on a charge of exploitation of an elderly person, with bond set at '
          "$10,000. She has pleaded not guilty, and her attorney did not respond to WKMG's request for comment.",
          'Under Florida law, exploitation of an elderly person is a third-degree felony when less than $10,000 is involved, a '
          'second-degree felony from $10,000 to $50,000, and a first-degree felony at $50,000 or more. The reports do not say which level '
          'prosecutors are pursuing.',
          'Florida has tried to make this kind of scheme harder: a 2023 law requires county clerks to offer free alerts when a deed is '
          'recorded on your property. Consider this your reminder to sign up.',
          'She is presumed innocent until proven guilty. The notary, meanwhile, is due out in 2028, and he would probably like his stamp '
          'back.'],
 'sources': [('Realtor.com via Yahoo News', 'https://www.yahoo.com/news/us/articles/florida-woman-accused-stealing-dying-204005296.html'),
             ('WKMG News 6',
              'https://www.clickorlando.com/news/local/2026/12/21/woman-accused-of-fraudulently-taking-dying-mans-lake-county-home-investigators-say/'),
             ('Florida Statutes 825.103 (Florida Senate)', 'https://m.flsenate.gov/statutes/825.103')],
 'source_name': 'Realtor.com via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/us/articles/florida-woman-accused-stealing-dying-204005296.html'},
{'slug': 'keystone-heights-giant-danish-trolls-harald-larah-smith-lake-preserve',
 'title': 'Two Giant Trolls From Denmark Are Now Hiding in the Woods Near Keystone Heights. Yes, You Can Go Find Them',
 'dek': 'They are 11 and 16 feet tall, built from reclaimed wood, and their names make a palindrome. The only clues are tiny birdhouses.',
 'category': 'Wild Florida',
 'location': 'Keystone Heights, Clay County',
 'date': '2026-12-23',
 'emoji': '🧌',
 'color': '#166534',
 'image_prompt': 'Photorealistic, over-the-top scene deep in a sunny North Florida pine and oak forest draped in Spanish moss: two '
                 'enormous whimsical wooden giants made of reclaimed planks and branches, one sitting cross-legged and one peeking from '
                 'behind longleaf pines, towering over a sandy hiking trail, a pair of tiny fictional hikers with backpacks staring up '
                 'with mouths open, a small handmade birdhouse nailed to a tree as a clue, golden afternoon light, palmettos and a glimpse '
                 'of a lake, cinematic travel-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Two giant wooden trolls named Harald and Larah, built by Danish artist Thomas Dambo from reclaimed materials, now stand along '
          "the Florida Trail in the North Florida Land Trust's Smith Lake Preserve near Keystone Heights. They are 11 to 16 feet tall, "
          'arrived after Thanksgiving and are expected to stay about 10 years. Their exact spot is a secret, so visitors follow a map and '
          'birdhouse clues on a 2-mile or 6.5-mile round-trip hike.',
 'body': ['Florida has a skunk ape, a lake monster or two and at least one guy in every county who swears he saw a panther on the golf '
          'course. As of this month, Clay County has something new lurking in the woods. Two of them, actually. And they are made of old '
          'lumber.',
          'Meet Harald and Larah, a pair of giant trolls who traveled from Denmark to hide along the Florida Trail near Keystone Heights.',
          '## Who are these guys?',
          'They are the work of Danish artist Thomas Dambo, who has been building giant trolls out of recycled materials since 2014, with '
          'works in more than 20 countries on five continents, according to Clay Today. Harald and Larah are trolls No. 193 and 194, and '
          'the first in Northeast Florida.',
          'They stand 11 to 16 feet tall, with Larah the taller of the two. Read their names together and you get a palindrome: '
          'HaraldLarah. Someone in Denmark had fun with that one.',
          '## The long trip south',
          "The trolls were built in Dambo's studio in Denmark, broken into pieces and shipped by boat and rail, leaving in early November "
          'and arriving the week after Thanksgiving. Crews used heavy equipment to get the pieces into place.',
          'Which means two giant wooden trolls made the same trip as half the snowbirds in Florida, just without the minivan full of golf '
          'clubs.',
          'Getting them here took about three years of planning, and the North Florida Land Trust reached out to Dambo directly. A '
          'community fundraising campaign launched Oct. 22 with a $25,000 matching gift from local donors Sondie and John Frus.',
          '## Where they are (sort of)',
          "The trolls live in the land trust's Smith Lake Preserve, along the Florida Trail, the only part of the preserve open to the "
          "public. Their exact location is kept secret on purpose. You start with Dambo's online Trollmap, then watch for miniature "
          'birdhouses along the trail. Those are your clues.',
          'In other words: a real-life treasure hunt in which the treasure is roughly the size of a two-story house and still somehow hard '
          'to spot. Only in Florida could something that big hide that well. (See also: every iguana on your pool screen.)',
          '## How to get there',
          'The short route starts at the Smith Lake Preserve Eastern Access trailhead at 4908 County Road 214, with roadside parking and '
          'about a mile each way. The long route starts at Mike Roess Gold Head Branch State Park, 6239 State Road 21, where entry is $5 '
          'per vehicle and the trek is about 3.3 miles each way. There is no public parking at the preserve entrance.',
          'Bring water and comfortable shoes, stay on the Florida Trail, and leashed dogs are welcome on that stretch, according to Clay '
          'Today and Action News Jax.',
          '## How long they will stay',
          'Harald and Larah are expected to stand in the preserve for about 10 years. That is a long time for anything made of wood to '
          'survive Florida humidity, termites and hurricane season, but trolls are famously stubborn.',
          'So lace up and go say hello. Just remember the first rule of troll-spotting in the Florida woods: if it is 16 feet tall and '
          'made of pallets, it is art. If it is 16 feet long and has teeth, call FWC.'],
 'sources': [('Clay Today', 'https://clayflnews.com/harald-larah-giant-trolls-keystone-heights-clay-county/'),
             ('Action News Jax',
              'https://www.actionnewsjax.com/news/local/these-trolls-not-rage-baiters-x-make-getting-outdoors-fun/DV6SRGBDJVFHPIPTQ4NNYBHI64/')],
 'source_name': 'Clay Today',
 'source_url': 'https://clayflnews.com/harald-larah-giant-trolls-keystone-heights-clay-county/'},
{'slug': 'washington-man-falls-asleep-crawl-space-bites-k9-storm',
 'title': 'Washington Man Hides From Deputies Under His House, Falls Asleep, Snores, Then Allegedly Bites the K-9',
 'dek': 'The hiding spot was fine. The snoring gave it away. Then came a police dog named Storm, and a reversal of the usual roles.',
 'category': 'Across America',
 'state': 'Washington',
 'location': 'Royal Camp, Washington',
 'date': '2026-12-23',
 'emoji': '🐕',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top night scene at a rural farmhouse in eastern Washington farm country: a fictional deputy '
                 'kneeling at the open hatch of a dusty crawl space with a flashlight, cartoonishly large Z-shaped breath clouds of '
                 'snoring drifting out of the dark opening, an alert German shepherd police dog with its ears perked staring into the hole '
                 'with a deeply offended expression, a second deputy waiting by an open back window, frosty ground and a starry sky, '
                 'cinematic tabloid news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Grant County deputies went to a home in Royal Camp, Washington, to arrest a 30-year-old man on an outstanding felony warrant. '
          "The sheriff's office says he tried to climb out a back window, retreated, crawled under the house and fell asleep, and deputies "
          'heard him snoring. When K-9 Storm was sent in, the man allegedly bit the dog; he was booked on suspicion of resisting arrest '
          'and harming a police dog.',
 'body': ['Every hide-and-seek champion knows the two rules: pick a good spot, and stay quiet. A man in eastern Washington, deputies say, '
          'nailed the first rule and then fell asleep on the second.',
          "And when the police dog showed up to end the game, the sheriff's office says, the man flipped the usual script and did the "
          'biting himself.',
          '## The warrant',
          "According to the Grant County Sheriff's Office, deputies went to a home in the 400 block of Christensen Road Southeast in Royal "
          'Camp to arrest a 30-year-old man on an outstanding felony warrant.',
          'He tried the classic move first: out the back window. Unfortunately for him, deputies were already waiting outside it.',
          '## The nap',
          'So he went back inside and tried plan B. He crawled under the house.',
          'Then, the sheriff\'s office says, he got comfortable. "He crawled under the house and fell asleep," sheriff\'s spokesperson '
          'Kyle Foreman said, according to the Columbia Basin Herald.',
          'Deputies found him the old-fashioned way. They heard him snoring.',
          'In fairness, crawl spaces are dark, quiet and cool, and being chased is exhausting. But as hiding strategies go, sawing logs '
          'while the law stands on your floorboards is a bold one.',
          '## Enter Storm',
          'Deputies then sent in K-9 Storm. Police dogs are trained to find people and hold them. What they are generally not prepared for '
          'is the person biting first.',
          "That, the sheriff's office says, is what happened when the man and Storm met in the crawl space. After that, he was arrested "
          'without further incident. The report does not describe any injuries to Storm, who is presumably fine and owed a very large '
          'treat.',
          '## The charges',
          'He was booked into the Grant County Jail on Sunday on suspicion of resisting arrest and harming a police dog, plus outstanding '
          'warrants from Grant County Superior Court and Grant County District Court, according to jail records cited by the Herald.',
          'Down here in Florida, we have seen people hide in attics, dumpsters, canals and one memorable time inside a sofa. But we tip '
          'our hat to Washington state: falling asleep mid-manhunt and then biting the dog is a two-part move even Florida Man would need '
          'to rehearse.',
          'He is presumed innocent. Storm, for the record, is presumed a very good boy.'],
 'sources': [('Columbia Basin Herald via The Chronicle',
              'https://www.chronline.com/stories/washington-man-arrested-after-allegedly-biting-sheriffs-office-k-9,413821')],
 'source_name': 'Columbia Basin Herald via The Chronicle',
 'source_url': 'https://www.chronline.com/stories/washington-man-arrested-after-allegedly-biting-sheriffs-office-k-9,413821'},
{'slug': 'delaware-painters-basement-staircase-fake-nyc-subway-entrance',
 'title': 'Delaware Painters Turn a Basement Staircase Into a Fake NYC Subway Entrance. The Client Wanted It a Little Seedy',
 'dek': 'A, C and E trains, a yellow platform stripe and "tile" that is really paint, all leading down to a private cigar lounge.',
 'category': 'Across America',
 'state': 'Delaware',
 'location': 'Delaware (town not disclosed), Delaware',
 'date': '2026-12-23',
 'emoji': '🚇',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top view down a suburban home basement staircase transformed into a gritty big-city subway '
                 'entrance: grimy-looking faux tile walls, green-painted railings, round colored transit-style signs with blank faces, '
                 'harsh industrial caged lights, a bold yellow platform-edge stripe at the bottom of the stairs, and at the bottom a cozy '
                 'leather-chair cigar lounge glowing amber with a puff of smoke, a fictional homeowner in a cardigan at the top of the '
                 'stairs holding a coffee mug and grinning, cinematic interior design photo look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': "A Delaware painting company, RSP Painting, turned a client's basement staircase into a hyperrealistic New York City subway "
          'entrance leading to his private cigar lounge, People reported. Two painters finished it in about five days, using finishes that '
          'make the walls feel like real tile and grout, plus subway-style signs and a yellow platform stripe. The project went viral on '
          'Facebook with more than 7,000 likes.',
 'body': ['Most people want their basement to feel cozy. A homeowner in Delaware wanted his to feel like 34th Street at rush hour.',
          'And a local painting crew, People reported, built him exactly that: a hyperrealistic New York City subway entrance that leads '
          'straight down into his private cigar lounge.',
          '## The request',
          'Scott Powell owns RSP Painting, a Delaware painting company. According to People, his client showed him an AI-generated image '
          'as inspiration and asked for something to remember.',
          'The client wanted the stairs from his main floor to the lounge to look different, a little seedy and off the wall, Powell said.',
          'You have to respect a man who looks at his own home and thinks: what this needs is the ambiance of a transit hub.',
          '## The build',
          'The finished staircase mimics the 34th Street subway entrance, with signs for the A, C and E trains and the B, D and F lines, '
          'People reported. There is industrial-style lighting, plaques urging riders to ride with respect and directions on which way not '
          'to enter.',
          'The walls look and feel like tile and grout, but Powell says they are actually special finishes and high-build products. And at '
          'the bottom of the stairs, a thick yellow platform-edge stripe makes it look like a train could pull in any second.',
          'Two painters, Tony and Joe, did it in about five days, Powell said, with Shawn and Jose also part of the main team.',
          '## The internet reacts',
          'When the company posted photos, the project went viral on Facebook with more than 7,000 likes and over 400 comments. One '
          'commenter wanted to know whether the signs were authentic.',
          '"We love doing themes and this was right up our alley," Powell told People.',
          '## The Florida angle',
          'Look, Florida has no subway to copy, unless you count the Miami Metromover or the line at the Publix deli on a Sunday. If a '
          'client down here asked for a little seedy, the painter would just leave the walls alone.',
          'Still, we admire the commitment. Somewhere in Delaware, a man walks down his own basement stairs every night, under the glow of '
          'fake subway signs, to smoke a cigar. The best part: no delays, no transfers, and the train never actually comes.'],
 'sources': [('People via Yahoo Life',
              'https://www.yahoo.com/lifestyle/food-drink/articles/man-created-hyperrealistic-nyc-subway-121500398.html')],
 'source_name': 'People via Yahoo Life',
 'source_url': 'https://www.yahoo.com/lifestyle/food-drink/articles/man-created-hyperrealistic-nyc-subway-121500398.html'},
{'slug': 'fort-lauderdale-tiktok-psychic-negative-spirits-88800-scam',
 'title': "Florida Woman Accused of a TikTok Psychic Scam Where the 'Spirits' Wanted Cash: $88,800",
 'dek': 'It started as a $635 spiritual cleansing. Police say the spirits kept asking for more, and only took Western Union.',
 'category': 'Florida Woman',
 'location': 'Fort Lauderdale, Broward County',
 'date': '2026-12-22',
 'emoji': '🔮',
 'color': '#6d28d9',
 'image_prompt': 'Photorealistic, over-the-top night scene in a dim South Florida apartment lit purple and green: a glowing crystal ball '
                 'on a cluttered table sprouting a tornado of floating cash bills that swirl up toward the ceiling like ghosts, '
                 'cartoonishly translucent spirit shapes reaching greedily for the money, a ring light and a smartphone on a tripod set up '
                 'for a live stream, a fictional fortune teller in a sequined head scarf holding up a money-transfer envelope with a sly '
                 'grin, stacks of candles and tarot-style cards with blank faces, palm fronds visible through a rain-streaked window, '
                 'cinematic tabloid-photo look, invented fictional person only, no logos, no readable text',
 'quick': 'A 36-year-old Fort Lauderdale woman is charged with organized fraud after police say she talked a woman into sending about '
          '$88,800 over 10 months for a spiritual cleansing that started on TikTok, CBS Miami reported. Police say the victim was told the '
          'negative spirits were attracted to money and cash. The woman surrendered Monday at the Broward County Main Jail and was held '
          'without bond.',
 'body': ['Every Florida psychic eventually faces the same tough question. Not "what does the future hold?" More like: "Why do the spirits '
          'need it in cash?"',
          'Fort Lauderdale police say they finally got an answer to that one, and it came with 500 pages of text messages.',
          '## How it started',
          'According to a probable cause affidavit cited by CBS Miami, the victim reached out on July 20, 2024, to a TikTok account where '
          'a woman named "Christine" advertised psychic services. The victim wanted a reading and some spiritual help with her '
          'relationship.',
          'She first agreed to pay $635 for a spiritual cleansing. The promise, investigators said, was that it would rid her of negative '
          'spirits and fix things with her husband.',
          'Then the chat moved off TikTok and onto text messages. That is where, police say, a new character entered the story: '
          '"Christine\'s assistant."',
          '## The spirits have expensive taste',
          'Here is the part that should set off alarms in any Florida household. Police say the victim was told to send more money to help '
          'lure the spirits, because the spirits were attracted to money and cash.',
          'Investigators say the assistant built an elaborate story about performing spells, prayers and other spiritual work on the '
          "victim's behalf. The payments kept coming. Over 10 months, the affidavit says, the victim made 43 payments totaling about "
          '$88,800, sent through Western Union or MoneyGram.',
          'For scale, that is a lot of Publix subs. It is also, by our math, the most expensive cleansing in the history of the state, and '
          'Florida has a lot of pressure washers.',
          'The money, police say, was always going to come back. The assistant repeatedly promised to return it. The victim never got any '
          'of it back.',
          '## Christine, we hardly knew ye',
          "Detectives with the Fort Lauderdale Police Department's Economic Crimes Unit say both phone numbers used to talk to the victim "
          'were linked to the same 36-year-old Fort Lauderdale woman. They also say they found no evidence that anyone named Christine '
          'ever existed.',
          'In other words, police believe the psychic and her assistant were the same person. That is a staffing model, we have to admit, '
          'with very low overhead.',
          'Investigators said they reviewed more than 500 pages of printed text messages, including 255 sent by the suspect about '
          'payments, reasons for needing more money, ways to hide why the money was being sent, and promises to pay it back.',
          '## How it ended',
          'On Aug. 11, 2026, the victim gave police a sworn statement and said she wanted to press charges, CBS Miami reported. She picked '
          'the suspect out of a photo lineup as the woman she had seen on TikTok Live and on numerous FaceTime calls.',
          'More than a month later, the suspect surrendered Monday afternoon at the Broward County Main Jail on a warrant for organized '
          'fraud involving $50,000 or more, according to court records. She was booked without bond, pending a court hearing.',
          '## What the charge means',
          'Under Florida law, organized fraud is a scheme to defraud someone and get property from it. When the total reaches $50,000 or '
          'more, it is a first-degree felony, the most serious grade below a capital or life felony, and it can carry up to 30 years in '
          'prison.',
          'A quick public service note, free of charge: no real spirit, positive or negative, has ever asked for a MoneyGram. If one does, '
          'that is not a spirit. That is a scam, and the Fort Lauderdale police would like a word.',
          'The suspect is presumed innocent until proven guilty in court. As for the spirits, investigators did not say where they spent '
          'the money. Our guess is somewhere with no receipts.'],
 'sources': [('CBS Miami', 'https://www.cbsnews.com/miami/news/fort-lauderdale-tiktok-psychic-scam-negative-spirits-fraud/'),
             ('Florida Statutes, s. 817.034 (organized fraud)',
              'http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0800-0899/0817/Sections/0817.034.html')],
 'source_name': 'CBS Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/fort-lauderdale-tiktok-psychic-scam-negative-spirits-fraud/'},
{'slug': 'southwest-florida-eagle-cam-great-horned-owl-moves-in-lays-egg',
 'title': "Florida's Famous Eagle Cam Has a New Star: A Great Horned Owl Moved Into the Nest and Laid an Egg",
 'dek': 'The eagle who built the place is off constructing a new home on a cell tower. The owl did not wait for the paperwork.',
 'category': 'Wild Florida',
 'location': 'North Fort Myers, Lee County',
 'date': '2026-12-22',
 'emoji': '🦉',
 'color': '#7c2d12',
 'image_prompt': 'Photorealistic, over-the-top dawn scene high in a giant Florida pine tree: an enormous stick eagle nest with a '
                 'smug great horned owl sitting squarely in the middle of it, ear tufts up, wide yellow eyes staring straight at '
                 'the camera, one oval white egg tucked beneath her, a startled adult bald eagle landing on a nearby branch with '
                 'wings flared in disbelief, a tall cell tower with a half-built new eagle nest visible in the hazy background '
                 'over green pasture and a farm pond, pink and orange sunrise, cinematic wildlife-photo look, no people, no '
                 'logos, no readable text',
 'quick': 'A female great horned owl has moved into the nest on the Southwest Florida Eagle Cam in North Fort Myers and laid an '
          "egg, the cam's Facebook page says. The nest's longtime resident, the bald eagle M15, has been building a new nest on "
          'a nearby cell tower with a new mate. When M15 landed on the old tree Sunday and startled the owl, the meeting ended '
          'peacefully.',
 'body': ['For nearly 20 years, the most-watched real estate in Southwest Florida has been a pile of sticks in a tree. Fans tune '
          'in around the clock to see who is sitting in it.',
          'This winter, the answer is not an eagle. A great horned owl has moved into the nest on the Southwest Florida Eagle '
          'Cam, and she has already laid an egg.',
          '## The new tenant',
          'The 24/7 livestream in North Fort Myers has a devoted fan base, and those fans just watched a plot twist. A female '
          "great horned owl recently settled into the nest and laid an egg, WFLA reported, citing the cam's Facebook page.",
          'Great horned owls usually lay two to four eggs per clutch, so this may be only the first.',
          'Before anybody calls it a home invasion: this is normal owl behavior. Great horned owls do not build their own nests. '
          'They raise their young in nests built by eagles, crows or squirrels. Sometimes they evict the owners, but they often '
          'just move into one that looks abandoned.',
          "Think of it as the bird version of finding a snowbird's condo empty in July.",
          '## Where the eagle went',
          'The nest belongs, at least on paper, to M15, the bald eagle who has been the star of the cam for years. But M15 has '
          'been busy elsewhere.',
          'He and a new mate, known as F26, have been building a new nest on a cell tower less than a mile away, the Lehigh '
          'Acres Citizen reported in November. The top of the tower is nearly 150 feet up. Fans named the new nest LEO26.',
          'Cam co-founder Virginia Pritchett-McSpadden told the paper why the eagles may have moved: "The female usually '
          'determines the nest location." She also noted that, according to the Audubon Society, many eagles raised on '
          'artificial structures go on to build their own nests on them.',
          'In other words, the new girlfriend picked the cell tower. M15 is carrying the sticks.',
          '## The awkward visit',
          "M15 hasn't fully let go of the old place. He still stops by now and then, and on Sunday he landed on the tree, "
          'startling the owl, WFLA reported.',
          'It could have turned into a scene. It did not. The encounter ended peacefully. Still, with owls seen on the '
          'livestream and around the area, viewers are bracing for possible territorial squabbles.',
          "It's the oldest story in Florida: you leave for a few weeks, and someone else is living in your house.",
          '## A nest with a long history',
          'The nest sits on a family farm off Bayshore Road and has been used for generations, from the original pair, Ozzie and '
          'Harriet, to M15 and his mates. Fans have watched heartbreak there too. Harriet vanished and was presumed dead, and '
          "M15's later mate, F23, was presumed dead after an eagle was found dead near the nest in February.",
          'So for longtime viewers, a new egg, any egg, is a welcome sight.',
          '## What happens next',
          'The cam is expected to keep streaming. The Lehigh Acres Citizen reported that the cameras could follow owls if they '
          'take over abandoned nests, and that is exactly what is happening.',
          'If you want to watch, the stream is on the Southwest Florida Eagle Cam YouTube channel.',
          "The eagle cam is now, unofficially, an owl cam. Nobody asked the owl. Nobody ever does. That's how she got the nest."],
 'sources': [('WFLA via Yahoo News',
              'https://www.yahoo.com/news/science/articles/southwest-florida-owl-cam-species-152540847.html'),
             ('Lehigh Acres Citizen',
              'https://www.lehighacrescitizen.com/2026/11/06/southwest-florida-eagle-cam-patriarch-new-mate-building-new-nest-on-nearby-cell-tower/')],
 'source_name': 'WFLA via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/science/articles/southwest-florida-owl-cam-species-152540847.html'},
{'slug': 'tallahassee-kim-the-gleaner-50-painted-fire-hydrants-yard',
 'title': 'Florida Man Collects More Than 50 Fire Hydrants, Paints Them Like Gnomes and Plants Them in His Yard',
 'dek': 'One is said to be made from a Civil War cannon. One is a "hippy hydrant." None of them, as far as we know, is hooked up '
        'to water.',
 'category': 'Florida Man',
 'location': 'Tallahassee, Leon County',
 'date': '2026-12-22',
 'emoji': '🧯',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top sunny scene in a lush North Florida woodland yard: dozens of antique fire '
                 'hydrants of every shape standing in a field of ferns like a crowd of garden gnomes, each painted in wild '
                 'colors, one in swirling 1960s pop-art rainbow, one black and gold, one bright cartoon yellow, a few wearing '
                 'pointed caps, a hand-built red brick garden shed with a curved carved wooden door and a rebar gate behind '
                 'them, a cheerful fictional older man with a white beard and work apron holding a paintbrush and proudly '
                 'presenting the collection, dappled light through live oaks and Spanish moss, cinematic magazine-photo look, '
                 'invented fictional person only, no logos, no readable text',
 'quick': 'Kim Reimer, 76, known as "Kim the Gleaner," has collected more than 50 fire hydrants from around the country and '
          'painted them in his yard in the Miccosukee Land Co-op in Tallahassee, the Tallahassee Democrat reported. They include '
          'a San Francisco "hippy hydrant" and one from 1888 thought to be made from a Civil War cannon. He built his house, '
          'workshop and garden walls himself, largely from salvaged materials.',
 'body': ['Most Floridians see a fire hydrant and think: do not park here. Kim Reimer sees a fire hydrant and thinks: that one '
          'would look great in the ferns.',
          'Reimer, 76, has more than 50 of them. They stand around his Tallahassee yard like a little village of painted gnomes, '
          'and every one has a story.',
          '## Meet the Gleaner',
          'Reimer goes by "Kim the Gleaner," the Tallahassee Democrat reported in a profile on Monday. A gleaner is someone who '
          'gathers what other people leave behind, and that is pretty much his whole philosophy. Where most people see junk, he '
          'sees potential.',
          'He lives in the Northwest Kingdom section of the Miccosukee Land Co-op, a neighborhood he says was started in the '
          'early 1970s by hippies who wanted to live close to the land.',
          "His resume is not what you would guess from the yard. He has a theater degree from FSU and a master's in computer "
          'science. He designed sets on Cape Cod, worked with the Boston Opera, ran a construction company and later went into '
          'IT.',
          '## The hydrant collection',
          'He collects hydrants from around the country, paints each one in its own style and sets them out in the yard. The '
          "Democrat's writer described them as pixies and gnomes in pointed hats, none taller than three feet, standing in a "
          'field of ferns.',
          'The lineup, per the paper:',
          'A San Francisco hydrant, his newest, painted in 1960s pop-art colors. "I call it my hippy hydrant, and therefore the '
          'colors," he told the Democrat.',
          'A black-and-gold New Orleans hydrant with a fleur-de-lis. A pot-bellied one. A black one from 1953. One from 1911. '
          'One from 1888 that is thought to have been made from a Civil War cannon. A yellow "cartoon" hydrant. Several with '
          'tops shaped like the U.S. Capitol dome.',
          'And a tiny "yard hydrant," which he says is for rich people who suddenly have a fire in their yard.',
          'Somewhere, a Tallahassee firefighter driving past is doing a double take.',
          '## He built the rest, too',
          'The hydrants are only the beginning. After his first home burned down, Reimer built a two-story brick house, a brick '
          'workshop, a big garage and a covered walkway modeled on the ones that connect English manor houses to their churches, '
          'the Democrat reported. He says he did it all himself.',
          'The hydrant shed is made from bricks salvaged from an old Chick-fil-A, with a carved curved door and a gate made of '
          'bent rebar. So yes, that shed was once a place where people waited in a very long line for nuggets.',
          'He also hand-carves long wooden spoons from downed trees and old table legs, about one a night, and builds a new '
          "replica Ferrari hat, with wheels and wings, for each Formula 1 season. He wore this year's on a cross-country trip to "
          'F1 races.',
          '## The takeaway',
          'Florida produces a lot of stories about people who collect strange things. Many of them end with a code enforcement '
          'officer. This one ends with a man in the woods, a paintbrush and a Civil War-era hydrant standing proudly among the '
          'ferns.',
          'The rest of us throw out old stuff. Kim the Gleaner gives it a paint job and a spot in the garden.'],
 'sources': [('Tallahassee Democrat via Yahoo',
              'https://www.yahoo.com/lifestyle/pets-animals/articles/life-well-built-gleaner-turns-100242411.html')],
 'source_name': 'Tallahassee Democrat via Yahoo',
 'source_url': 'https://www.yahoo.com/lifestyle/pets-animals/articles/life-well-built-gleaner-turns-100242411.html'},
{'slug': 'tampa-1979-oldsmobile-cutlass-underwater-howard-frankland-bridge-bumper-stickers',
 'title': 'A 1979 Oldsmobile Spent Maybe 30 Years Underwater by a Tampa Bridge. Now Police Want to Know Whose It Was',
 'dek': 'No VIN, no owner, no remains. Just a blue two-door Cutlass and a few bumper stickers pointing to North Carolina.',
 'category': 'Wild Florida',
 'location': 'Tampa, Hillsborough County',
 'date': '2026-12-22',
 'emoji': '🚗',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top scene on a Tampa Bay shoreline beside a long highway bridge: a rusted, '
                 'barnacle-crusted blue two-door 1970s coupe with no badges dangling from a crane strap as seawater pours from '
                 'its doors and windows, clumps of seaweed hanging off the bumpers, faded blank bumper stickers on the trunk, '
                 'fictional police divers in wetsuits and fictional investigators in windbreakers staring up in amazement, a '
                 'dive boat and patrol boat bobbing nearby, golden late-afternoon light, palm trees, cinematic news-photo look, '
                 'invented fictional people only, no logos, no readable text',
 'quick': 'Tampa police are asking for help identifying the owner of a blue 1979 Oldsmobile Cutlass pulled from the water near '
          'the Howard Frankland Bridge on Dec. 3. Detectives believe it may have been underwater since the early 1990s and now '
          'think it is probably not tied to a 1993 Collier County missing-person case. Bumper stickers suggest a link to '
          'Granville or Vance County, North Carolina.',
 'body': ['Somewhere out there is a person who drove a blue 1979 Oldsmobile Cutlass, and at some point, probably in the early '
          '1990s, stopped driving it. Tampa police would very much like to talk to that person.',
          'The car has been found. It was at the bottom of Tampa Bay.',
          '## The find',
          'A private dive team located the car in late October near the southbound Kennedy Boulevard on-ramp to the Howard '
          'Frankland Bridge, the Tampa Police Department said.',
          'Getting it out took several days. Tampa Police Marine Patrol and its dive team worked with the FBI Evidence Response '
          'Team, and the car came out of the water on Dec. 3. No human remains were found inside.',
          '## Why the FBI got involved',
          'At first, investigators thought the car might be connected to an open 1993 missing-person case from Collier County. '
          'That is why the recovery drew so much attention earlier this month.',
          'Now, police say, detectives believe the car may not be related. The family in that case has been told.',
          '## The car that time forgot',
          "Three decades in salt water is not kind to a Cutlass. Police say the car is so corroded that they don't expect to "
          'recover a VIN, the number that would normally lead straight to an owner.',
          "Based on the car's condition and early findings, detectives believe it may have been underwater since the early "
          '1990s. For context, that is long before anybody carried a phone in their pocket to film a car rolling into the bay.',
          '## The bumper sticker clue',
          'So investigators are doing it the old-fashioned way. On Monday, police released photos of pictures, bumper stickers '
          'and other items recovered from the car.',
          'The stickers that survived suggest a possible connection to Granville or Vance County, North Carolina, police said. '
          'Tampa police are keeping North Carolina authorities posted and have shared the images with news outlets in both '
          'counties.',
          'It turns out the bumper sticker, mocked for decades as the least effective form of self-expression, may be the only '
          'thing that still knows who owned this car. Never let anyone tell you your "My Kid Is an Honor Student" sticker serves '
          'no purpose.',
          '## How to help',
          'Police want to hear from anyone who knows who owned or drove the car, anything about the North Carolina connection, '
          'or how it ended up in the water.',
          'Call Tampa police at 813-231-6130 and reference report number 26-638392. To stay anonymous, call Crime Stoppers of '
          'Tampa Bay at 800-873-TIPS or go to crimestopperstb.com. The investigation is active and ongoing.',
          'Every Florida bridge has its secrets. This one had a Cutlass, a few faded stickers and a question nobody has answered '
          'in about 30 years.'],
 'sources': [('City of Tampa / Tampa Police Department',
              'https://www.tampa.gov/news/2026-12/tampa-police-work-identify-car-recovered-near-howard-frankland-bridge-199636'),
             ('Tampa Free Press',
              'https://www.tampafp.com/who-owned-the-sunken-1979-oldsmobile-bumper-stickers-lead-tampa-police-to-north-carolina/'),
             ('Tampa Bay 28',
              'https://www.tampabay28.com/news/region-hillsborough/submerged-car-near-howard-frankland-bridge-could-be-linked-to-1993-missing-person-case')],
 'source_name': 'City of Tampa / Tampa Police Department',
 'source_url': 'https://www.tampa.gov/news/2026-12/tampa-police-work-identify-car-recovered-near-howard-frankland-bridge-199636'},
{'slug': 'wyoming-etna-couple-stolen-belongings-facebook-seller-wearing-their-clothes',
 'title': "Wyoming Couple Finds Their Stolen Stuff on Facebook Marketplace. The Seller's Profile Photo Shows Him Wearing Their "
          'Clothes',
 'dek': 'He was hired to winterize the house, the couple says. Instead the locks were changed and the laminate flooring went up '
        'for sale.',
 'category': 'Across America',
 'state': 'Wyoming',
 'location': 'Etna, Wyoming',
 'date': '2026-12-22',
 'emoji': '👕',
 'color': '#374151',
 'image_prompt': 'Photorealistic, over-the-top snowy mountain-town scene: a stunned fictional couple in winter coats standing in '
                 'the doorway of their ransacked log-cabin-style home, the wife holding up a smartphone showing a blurry '
                 'marketplace listing photo of a fictional man wearing a very familiar plaid flannel shirt, the husband pointing '
                 'in disbelief at an empty closet, boxes and furniture scattered everywhere, a shiny new lockbox hanging on the '
                 'front door, snow-capped peaks and pine trees behind, cinematic news-photo look, invented fictional people '
                 'only, no logos, no readable text',
 'quick': 'A couple in Etna, Wyoming, returned on Dec. 6 to find their house ransacked, the locks changed and their belongings '
          'listed on Facebook Marketplace by a seller whose profile photo showed him wearing their clothes, Cowboy State Daily '
          'reported. A Big Piney man born in 1987, who the couple says was hired to winterize the home, faces grand theft and '
          'property destruction charges. He says he had permission to empty the house.',
 'body': ['There are many ways to get caught. Fingerprints. Security cameras. A cousin who talks. But a man in western Wyoming '
          "may have found a new one: selling a couple's belongings online while wearing their shirt in his profile picture.",
          'Florida would like to note that it did not think of this first, and it is a little jealous.',
          '## The homecoming',
          'The couple had moved about an hour away while the husband got medical treatment, and they planned to sell their house '
          'in Etna, in Lincoln County, Cowboy State Daily reported.',
          'On Dec. 6, they went back to pick up some belongings. The house had been ransacked. The locks had been replaced, a '
          'combination lockbox was on the door, and there was a winterization notice from "Cox Brothers."',
          '"It looked like a bomb went off," the wife told the paper.',
          '## The listing',
          "Then they found their things for sale on Facebook Marketplace. And there, in the seller's profile photo, was the man "
          'they say was hired to winterize their home, wearing their clothes.',
          'The couple put together a list of $26,439 in missing property, the paper reported. It includes about 1,200 square '
          'feet of laminate flooring, 10 iPhones, an acoustic guitar, a screen-printing heat press, pots and pans and tools. '
          'They listed another $12,150 in damage and cleanup and believe the real total is closer to $40,000.',
          'Yes, someone allegedly took the floor.',
          "Some losses had no price tag: baby blankets, the wife's wedding dress and family photos. Catalytic converters and a "
          'stereo were also stripped from their Mercedes, the couple said.',
          '## The investigation',
          "Lincoln County sheriff's investigators got a warrant charging a Big Piney man born in 1987 with grand theft and "
          'property destruction. Bedroom furniture, a guitar, clothing and a package addressed to the homeowner were found at '
          'his home and in his pickup and trailer, according to the report.',
          'His explanation: he had permission to empty the house. But a representative of the property-maintenance company told '
          'a detective that the work order did not authorize removing anything. The detective wrote that nowhere in the order '
          'did it say personal items were to be taken.',
          '## Meanwhile, in Casper',
          'The story has a sequel. On Dec. 15, Casper police found the same man and two others inside a house they had no '
          'permission to enter, with work orders he said came from the maintenance company, the paper reported. A muddy boot '
          'print on the broken door matched his boots. One of the others later claimed two of the men had swapped boots.',
          'All three face misdemeanor criminal entry and trespass charges there, and he is also under investigation in two other '
          'Wyoming counties.',
          '## What happens next',
          'The Lincoln County theft case is pending. These are accusations, and he is presumed innocent unless proven guilty.',
          "And a free tip for anyone planning a life of crime: if you are going to model the merchandise, maybe don't use it as "
          'your profile picture.'],
 'sources': [('Cowboy State Daily',
              'https://cowboystatedaily.com/2026/12/21/etna-couple-finds-their-stolen-tools-on-facebook-sold-by-man-wearing-their-clothes/')],
 'source_name': 'Cowboy State Daily',
 'source_url': 'https://cowboystatedaily.com/2026/12/21/etna-couple-finds-their-stolen-tools-on-facebook-sold-by-man-wearing-their-clothes/'},
{'slug': 'california-man-santa-suit-arrested-dui-checkpoint-norco',
 'title': 'California Man in a Full Santa Suit Arrested at a DUI Checkpoint, One Week Before His Big Night',
 'dek': 'Deputies screened 700 cars on a Friday night in Norco. One of the drivers was, apparently, Santa.',
 'category': 'Across America',
 'state': 'California',
 'location': 'Norco, California',
 'date': '2026-12-22',
 'emoji': '🎅',
 'color': '#991b1b',
 'image_prompt': 'Photorealistic, over-the-top night scene at a roadside DUI checkpoint in a Southern California horse town: a '
                 'fictional man in a complete red Santa suit, white beard and hat sitting sheepishly behind the wheel of a plain '
                 "sedan, a fictional sheriff's deputy in a reflective vest leaning toward his window with a flashlight and an "
                 'expression of pure disbelief, orange traffic cones and glowing flares stretching down the road, a line of '
                 'waiting cars, string lights on a nearby ranch fence and palm trees silhouetted against the sky, cinematic '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': "A man wearing a full Santa costume was arrested at a Riverside County Sheriff's DUI checkpoint on Hamner Avenue in "
          'Norco, California, on Friday night, Dec. 18, the California Post and TMZ reported. Deputies screened 700 vehicles '
          'between 8 p.m. and 2 a.m. and made three impaired-driving arrests. Reports did not name the man or list his specific '
          'charge.',
 'body': ['Children of Southern California, please remain calm. The Christmas Eve schedule is, as far as anyone knows, still on.',
          "But on Friday night in Norco, a man in a full Santa suit pulled up to a sheriff's DUI checkpoint and did not drive "
          'away from it.',
          '## The checkpoint',
          "The Riverside County Sheriff's Department's Norco station set up the checkpoint on Hamner Avenue from 8 p.m. Friday, "
          'Dec. 18, to 2 a.m. Saturday, the California Post reported.',
          'Deputies screened 700 vehicles and gave five field sobriety tests. Three drivers were arrested for impaired driving, '
          'two for alcohol and one for drugs. Another person was arrested on an outstanding warrant for driving on a suspended '
          'license.',
          'Deputies also wrote 15 tickets for driving without a valid license and seven others, and three vehicles were towed or '
          'impounded.',
          '## The suit',
          'One of the people arrested that night was wearing a full Santa costume, according to the reports. The California Post '
          'headline called him a "drunk Santa," and TMZ said he was busted at the checkpoint.',
          "What the reports didn't include: his name, his age or the exact charge. So we'll stick to what we know. Santa suit, "
          'yes. Arrest, yes. Reindeer, not mentioned.',
          'The station\'s social media post used the slogan "Sober or hand \'em over." Commenters had their own ideas, including '
          "one who hoped Santa could make bail before Christmas and another predicting coal in someone's stocking.",
          '## Why there',
          'Checkpoint locations are picked based on where DUI crashes and arrests have happened before, and this one was paid '
          'for with a grant from the California Office of Traffic Safety, the paper reported.',
          'In other words, deputies chose that stretch of road on purpose. They did not choose the outfit. That was a bonus.',
          '## The Florida angle',
          'Florida has seen its share of holiday characters in handcuffs, and every December some local sheriff "arrests" the '
          'Grinch at a parade for the kids. But a real arrest of a man dressed as the main event? California may have this one.',
          '## What happens next',
          "The man's case will go through the Riverside County courts. He was arrested, not convicted, and he is presumed "
          'innocent unless proven guilty.',
          'For everyone else in the red suit this week: the big man works one night a year, and he has a designated driver with '
          'antlers. Follow his lead.'],
 'sources': [('California Post via Yahoo News',
              'https://www.yahoo.com/news/articles/drunk-santa-busted-dui-wearing-193245246.html'),
             ('TMZ via Yahoo News', 'https://www.yahoo.com/news/articles/socal-man-dressed-santa-busted-225057180.html')],
 'source_name': 'California Post via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/articles/drunk-santa-busted-dui-wearing-193245246.html'},
 {'slug': 'tampa-man-fell-asleep-grocery-aisle-after-closing-had-a-drink',
  'title': 'Florida Man Found in a Closed Tampa Grocery Store Says He Fell Asleep in the Aisle. Then Came the Part About the Drink',
  'dek': 'The first story had a nap in it. The second one, deputies say, had a beverage and a lot more planning.',
  'category': 'Florida Man',
  'location': 'Tampa, Hillsborough County',
  'date': '2026-12-21',
  'emoji': '🛒',
  'color': '#0f766e',
  'image_prompt': 'Photorealistic, over-the-top midnight scene inside a dark, closed Florida grocery store: a fictional sleepy-eyed man '
                  'with wild bed hair stepping out from between towering shelves with both hands high in the air, a half-finished drink '
                  'left sitting on a stack of rice sacks behind him like a nightstand, two fictional deputies with flashlights and one very '
                  'serious German shepherd staring at him from the end of the aisle, a single overhead light glowing on the polished floor, '
                  'palm trees and blue patrol lights visible through the front windows, cinematic news-photo look, invented fictional '
                  'people only, no logos, no readable text',
  'quick': 'Hillsborough County deputies were called to a closed grocery store on East Fowler Avenue in Tampa around 12:36 a.m. on Sunday, '
           'Dec. 20. They say a 36-year-old man came out with his hands up and said he had fallen asleep in an aisle, then later admitted '
           'he stayed until closing and had a drink. He is charged with burglary of an unoccupied structure and possession of a controlled '
           'substance.',
  'body': ['We have all hit the wall in a grocery store. You came in for cumin. You are now staring at 14 kinds of rice, and your knees '
           'would like a word. But most of us make it back to the car.',
           "According to the Hillsborough County Sheriff's Office, a man found inside a closed Tampa grocery store early Sunday told "
           "deputies he did not. He said he fell asleep in an aisle, and when he woke up, he couldn't get out.",
           '## The call',
           'It was about 12:36 a.m. on Sunday, Dec. 20, when deputies responded to a reported burglary at a store at 1730 East Fowler '
           'Avenue. Patch identified it as an Apna Bazaar, an international grocery market.',
           'Deputies went in with a K-9. The man came out with his hands up. Say what you like about the rest of the evening, but that is '
           'the correct response to a police dog in the dark.',
           '## Version one: the nap',
           "The 36-year-old's first account was simple, the sheriff's office said. He had dozed off in an aisle, the store had closed "
           'around him, and he was stuck.',
           'CBS12 reported that he also said he was hungry. That does raise a question about falling asleep in a building made entirely of '
           "food. It's a bit like dying of thirst at Wet 'n Wild.",
           "On body camera video, WTSP reported, he insisted he hadn't sneaked in. And then he asked the deputies whether he was going to "
           'jail.',
           '## Version two: the drink',
           'The nap did not survive the night. Deputies say he later admitted he had stayed inside until the store closed, and then had a '
           'drink.',
           "What kind of drink? The sheriff's office hasn't said. Mango lassi? Guava nectar? The public has a right to know, and so far the "
           'public has been denied.',
           "There is also footage. The sheriff's office released store video that shows a person walking the aisles and then a storage "
           'area, WTSP reported. About 50 minutes later in the released video, the body camera clip shows the surrender.',
           '## The charges',
           "He was arrested on two counts: burglary of an unoccupied structure and possession of a controlled substance. Deputies haven't "
           'publicly said what the substance was.',
           'If "burglary" sounds odd for a man who may have walked in through the front door during business hours, here is the fine print. '
           "Florida's law also covers people who enter a place legally and then stay behind in secret, intending to commit an offense "
           'inside.',
           'When nobody else is in the building, and there is no weapon or assault, that is a third-degree felony. In Florida, a '
           'third-degree felony can mean up to five years in prison.',
           '## The awkward calendar',
           "The sheriff's office added one more detail. The man was released from Florida State Prison in December 2025, after serving more "
           "than a year for burglary. That's roughly one trip around the sun, ending in the dry goods section.",
           '## What happens next',
           'The case moves to court in Hillsborough County. The reports we read did not list a bond amount or a court date. The charges are '
           'accusations, and he is presumed innocent unless proven guilty.',
           'As for the rest of us, a small public service announcement. When the lights flicker and a voice says to bring your final '
           'purchases to the register, that is not a lullaby.'],
  'sources': [('Patch (South Tampa)',
               'https://patch.com/florida/southtampa/man-arrested-after-claiming-he-fell-asleep-inside-tampa-grocery-store-sheriff'),
              ('WTSP 10 Tampa Bay via Yahoo News', 'https://www.yahoo.com/news/articles/video-man-charged-staying-inside-041528522.html'),
              ('WWSB ABC7 Sarasota',
               'https://www.mysuncoast.com/2026/12/21/man-stayed-inside-tampa-grocery-store-after-closing-had-drink-deputies-say/'),
              ('Florida Statutes 810.02 (burglary)', 'https://flsenate.gov/Laws/Statutes/2026/810.02')],
  'source_name': 'Patch (South Tampa)',
  'source_url': 'https://patch.com/florida/southtampa/man-arrested-after-claiming-he-fell-asleep-inside-tampa-grocery-store-sheriff'},
 {'slug': 'stowaway-owl-oscar-harmony-of-the-seas-port-canaveral',
  'title': 'A Stowaway Owl Has Been Living on a Florida Cruise Ship Since Before Thanksgiving. The Chef Makes Him Dinner',
  'dek': 'His name is Oscar. He has a garden, a personal menu and a fan club, and he has never once been to the muster drill.',
  'category': 'Wild Florida',
  'location': 'Port Canaveral, Brevard County',
  'date': '2026-12-21',
  'emoji': '🦉',
  'color': '#1d4ed8',
  'image_prompt': 'Photorealistic, over-the-top evening scene in a lush open-air garden in the middle of a gigantic cruise ship, balconies '
                  'rising on both sides under a starry sky: one tiny, stern, long-legged burrowing owl with huge yellow eyes standing on a '
                  'white tablecloth like a VIP guest, a fictional chef in a tall white hat bowing as he presents a silver platter with the '
                  'lid lifted, a crowd of fictional passengers in tropical shirts and leis holding up phones in awe behind a velvet rope, '
                  'string lights glowing in the trees, cinematic news-photo look, invented fictional people only, no logos, no readable '
                  'text',
  'quick': 'A small owl nicknamed Oscar, believed to be a burrowing owl, has been living in the Central Park garden aboard Royal '
           "Caribbean's Harmony of the Seas, which sails from Port Canaveral. The cruise line's CEO says the chef prepares him food daily. "
           'A Florida wildlife rescue team is expected to board and return him to the wild. The ship is due back Wednesday, Dec. 23.',
  'body': ['Somewhere off the coast of Florida tonight, a bird about nine inches tall is enjoying a longer cruise than you will ever be '
           'able to afford.',
           "His name is Oscar. He is an owl. He lives in the garden on Deck 8 of Royal Caribbean's Harmony of the Seas, a ship based at "
           'Port Canaveral, and he does not appear to have paid for any of it.',
           '## How to board a cruise ship without a ticket',
           "Guests and crew first spotted him just before Thanksgiving, Cruise Hive reported. The cruise line's best guess is that he "
           'hopped on during a Nov. 17 stop in St. Thomas, in the U.S. Virgin Islands, while the ship was on a seven-night trip out of Port '
           'Canaveral.',
           'Nobody has proved it. Oscar has declined to clarify.',
           'He settled in Central Park, an open-air garden in the middle of the ship with real trees. By day he naps in the branches, Royal '
           'Caribbean Blog reported. By night he patrols the garden. A guest reported seeing him near the park exit around 11:15 p.m. on '
           'Sunday, which is also when most passengers are out hunting, though generally for pizza.',
           '## The meal plan',
           "On Monday, Royal Caribbean International CEO Michael Bayley shared an update from the ship's hotel director, who said Oscar has "
           "become a celebrity on board. The chef's team prepares a daily owl food service.",
           'Read that again. Daily. Owl. Food service. People book two years out and still wait in line for an omelet.',
           'The fans are organized, too. A Facebook group in his honor launched Dec. 14 and already has more than 430 members. Some guests '
           'have suggested a statue.',
           "## Why he can't just stay",
           'Oscar is believed to be a burrowing owl, which is a very Florida thing to be. They stand about nine inches tall and live in '
           'holes in the ground, and the state lists them as threatened. Florida wildlife officials say you need a permit to possess one.',
           'They mostly eat insects, plus the odd frog, lizard or small snake. A cruise ship offers 24-hour soft serve and very few '
           'beetles.',
           '## He is not the first',
           'Here is the part that should worry the cruise line. This keeps happening.',
           'In 2023, a state wildlife biologist caught an owl aboard Symphony of the Seas, using fine nets, in a one-hour window before the '
           'next guests came on. In early 2025, a pair of burrowing owls rode Allure of the Seas from Miami all the way to Spain. They '
           'spent months in care there, and a Florida wildlife foundation stepped in to pay for the flight home.',
           "Those owls were found in the ship's garden as well. A state wildlife expert told WLRN she suspects the little park, towering "
           'above the port, is what draws them in. As for exactly how they get aboard, she called it "owl discretion."',
           '## What happens next',
           'The Florida Wild Rescue Team is expected to come aboard and return Oscar to the wild, Bayley said. The ship is on a four-night '
           'Bahamas run and is due back at Port Canaveral on Wednesday, Dec. 23, so the handoff may have to wait until then.',
           'If you spot a burrowing owl on land, the polite thing is to give it space and leave the burrow alone.',
           "And if you're boarding Harmony of the Seas this week, please be kind to the staff. They are about to lose their favorite guest, "
           'the only one who never complained about the Wi-Fi.'],
  'sources': [('Royal Caribbean Blog', 'https://www.royalcaribbeanblog.com/2026/12/21/royal-caribbean-stowaway-owl'),
              ('Cruise Hive', 'https://www.cruisehive.com/stowaway-owls-royal-caribbean-cruise-vacation-is-set-to-come-to-an-end/228612'),
              ('WLRN via WUSF', 'https://www.wusf.org/environment/2026-01-02/burrowing-owls-headed-home-miami-hitch-ride-cruise-ship'),
              ('Florida Fish and Wildlife: burrowing owl', 'https://myfwc.com/wildlifehabitats/profiles/birds/owls/burrowing-owl/')],
  'source_name': 'Royal Caribbean Blog',
  'source_url': 'https://www.royalcaribbeanblog.com/2026/12/21/royal-caribbean-stowaway-owl'},
 {'slug': 'washington-chimpanzee-george-escapes-sanctuary-crosses-highway-walks-back',
  'title': 'Washington Chimpanzee Slips Past Two Electric Fences, Crosses a Highway, Then Walks Himself Back Home',
  'dek': 'George is the youngest and most adventurous chimp at the sanctuary. On Saturday he added "pedestrian" to the list.',
  'category': 'Across America',
  'state': 'Washington',
  'location': 'Cle Elum, Washington',
  'date': '2026-12-21',
  'emoji': '🐒',
  'color': '#166534',
  'image_prompt': 'Photorealistic, over-the-top winter scene on a two-lane mountain highway in the Pacific Northwest: a confident young '
                  'adult chimpanzee strolling upright across the crosswalk-free road like a commuter, one hand raised to stop traffic, a '
                  'line of pickup trucks with stunned fictional drivers leaning out of their windows, a fictional sanctuary caregiver in a '
                  'fleece jacket on the far shoulder holding out a banana with a pleading smile, a fictional state trooper with his hat '
                  'pushed back in disbelief, snowy evergreen hills and golden light behind them, cinematic news-photo look, invented '
                  'fictional people only, no logos, no readable text',
  'quick': 'A chimpanzee named George got past a double electric fence at Chimpanzee Sanctuary Northwest in Cle Elum, Washington, on '
           "Saturday, Dec. 19, and walked across Highway 10, the Kittitas County Sheriff's Office said. Staff prepared to sedate him, but "
           'he returned with a caregiver without incident. Nobody was hurt. The sanctuary is reviewing security video to work out how he '
           'did it.',
  'body': ['Florida would like to formally acknowledge the state of Washington. We have had gators on porches, boas in checkout lanes and a '
           'taxidermy bobcat full of meth. We have not, this week, had a chimpanzee cross a state highway on foot.',
           "His name is George. On Saturday, he left home, had a look around and came back. Total damage: one sanctuary's nerves.",
           '## The great outdoors',
           'George lives at Chimpanzee Sanctuary Northwest in Cle Elum, in the hills east of Seattle. His habitat is wrapped in not one but '
           'two electric fences.',
           "According to the Kittitas County Sheriff's Office, he got past both on Saturday, Dec. 19, left the property and walked across "
           'Highway 10.',
           "The sanctuary called for help, and sheriff's deputies and Washington State Patrol troopers headed over. Somewhere in there, a "
           'dispatcher got to say the word "chimpanzee" on a Saturday shift. That is a career highlight.',
           '## The return',
           "Sanctuary staff followed their escape plan, which included getting ready to sedate him if they had to. They didn't have to.",
           'George walked back with a caregiver, without incident, officials said. No chase. No net. He simply concluded his errand.',
           'The sanctuary said he was safe, unhurt and back indoors, and that nobody was injured or in immediate danger.',
           '## The chimp with a past',
           "It's hard to blame George for being curious. He spent about 13 years at a roadside zoo in Oregon, for most of that time with "
           'one elderly chimp as his only company, World Animal News reported. Authorities raided the place in May 2025, and it has since '
           'shut down.',
           'He was the first animal taken out, and he has been making up for lost time since: climbing, building nests and wrestling with '
           'the other males.',
           'Co-director Diana Goodrich described him to the Daily Record as the youngest and most adventurous chimp at the sanctuary. That '
           'now reads less like a compliment and more like a warning label.',
           '## The mystery',
           'The sanctuary finished its first electric-fence habitat in 2011. In all the years since, it says, no chimpanzee had ever gotten '
           'past both fences.',
           'So how did he do it? Nobody has said yet. Staff are going through security video to find out and to keep it from happening '
           'again.',
           '"We\'re grateful George is safe," Goodrich told the paper.',
           '## The Florida perspective',
           "Regular readers may remember Roger, the Fort Pierce chimp who got a pacemaker. So to recap the season: Florida's "
           "chimp got cardiac care, and Washington's gave everyone around him a reason to need it.",
           "George is home. The fence is under review. And somewhere on Highway 10 there's a driver telling a story at Christmas dinner "
           'that absolutely nobody at the table believes.'],
  'sources': [('Daily Record (Ellensburg)',
               'https://www.dailyrecordnews.com/breakingnews/escaped-chimp-safe-after-crossing-highway-10/article_934f6bbf-0569-41e5-9a5a-50c9dbb092c3.html'),
              ('NonStop Local',
               'https://www.nbcrightnow.com/news/chimpanzee-safely-returns-to-sanctuary-after-brief-escape-from-chimpanzee-sanctuary-northwest/article_a3a87943-84fd-4b61-84a8-352232a4a69d.html'),
              ('World Animal News',
               'https://worldanimalnews.com/2025/10/15/from-isolation-to-freedom-chimpanzee-george-begins-a-new-life-at-washington-sanctuary/')],
  'source_name': 'Daily Record (Ellensburg)',
  'source_url': 'https://www.dailyrecordnews.com/breakingnews/escaped-chimp-safe-after-crossing-highway-10/article_934f6bbf-0569-41e5-9a5a-50c9dbb092c3.html'},
{'slug': 'largo-woman-breaks-in-front-door-eats-ramen-on-couch',
  'title': "Florida Woman Accused of Breaking Down a Largo Front Door, Then Eating the Homeowner's Ramen on the Couch",
  'dek': 'The homeowner was in her room yelling at the intruder to leave. Deputies say the intruder made it to the noodles.',
  'category': 'Florida Woman',
  'location': 'Largo',
  'date': '2026-12-21',
  'emoji': '🍜',
  'color': '#c2410c',
  'image_prompt': 'Photorealistic, over-the-top early-morning scene in a tidy Florida living room: a splintered front door hanging crooked '
                  'off its frame with pink sunrise and palm trees glowing behind it, a fictional woman sitting calmly on the couch '
                  'slurping an enormous steaming bowl of ramen with noodles stretching from bowl to chopsticks, two fictional deputies '
                  'frozen in the doorway with flashlights and dropped jaws, the refrigerator wide open in the background spilling cold '
                  'light, cinematic news-photo look, invented fictional people only, no logos, no readable text',
  'quick': 'Deputies were called to a two-story home in Largo around 6:34 a.m. on Saturday, Dec. 19, for a burglary in progress, WTSP '
           'reported. An arrest affidavit says a 28-year-old woman broke down the front door while the homeowner was inside, went to the '
           'fridge and was found on the couch eating ramen. She is charged with burglary of an occupied dwelling.',
  'body': ['Most burglars grab the television. The jewelry box. Maybe a set of car keys. According to deputies in Pinellas County, one '
           'Largo intruder kicked down a front door before sunrise and went straight for the noodles.',
           'When deputies walked in, WTSP reported, they found her "sitting on the couch eating ramen." Not hiding. Not running. Having '
           'breakfast.',
           '## The door',
           'It was about 6:34 a.m. on Saturday, Dec. 19, when deputies responded to a reported burglary in progress at a two-story home in '
           'Largo, according to an arrest affidavit described by WTSP.',
           'The homeowner was in her room when the trouble started, the caller reported. She yelled at the woman to leave. The affidavit '
           'says the woman answered by kicking the front door and announcing that she knew she could break it down.',
           'Give her this much: it was an accurate forecast. The reporting deputy noted that the lock was completely broken and the door '
           'jamb was hanging off. In Florida we spend thousands on doors rated for flying debris. Nobody at the hardware store mentions '
           'the hunger rating.',
           '## The noodles',
           "From there, the affidavit says, the 28-year-old went to the homeowner's fridge, came away with ramen and settled in on the "
           'living room couch.',
           'Think about the confidence that takes. You have just taken a door off its frame. There is a very awake homeowner in the house. The clock is running. And you have looked at the situation and decided that what it needs is soup.',
           "The report does not mention a flavor. It also doesn't say whether she used the whole seasoning packet, a question we consider "
           'very much open.',
           "## What we don't know",
           "WTSP reported that it isn't clear whether the two women knew each other, or whether anything else was taken. The report does "
           'not mention any injuries, which is the best news in it.',
           "It also doesn't offer a motive. The available evidence points to breakfast.",
           '## The charge',
           'She was arrested on one count of burglary of an occupied dwelling. That word "occupied" is doing heavy lifting. Under Florida '
           'law, burglary of a home with someone inside is a second-degree felony even when nobody is armed or hurt, and a second-degree '
           'felony can carry up to 15 years in prison.',
           "Burglary also doesn't require a big haul. Prosecutors don't have to show that anyone left with a flat-screen. Entering "
           "someone's home without permission and intending to commit a crime inside is the heart of it, and the size of the snack is not "
           'a defense.',
           '## What happens next',
           "The case now heads to court in Pinellas County. WTSP's report did not include a bond amount or a court date. The charge is an "
           'accusation, and she is presumed innocent unless proven guilty.',
           'In the meantime, a Largo homeowner needs a new lock, a new door jamb and, at the bare minimum, a replacement pack of ramen. '
           'Two of those are going to be expensive.'],
  'sources': [('WTSP 10 Tampa Bay via Yahoo News', 'https://www.yahoo.com/news/articles/woman-breaks-largo-house-eats-210012744.html'),
              ('Florida Statutes 810.02 (burglary)', 'https://flsenate.gov/Laws/Statutes/2026/810.02')],
  'source_name': 'WTSP 10 Tampa Bay via Yahoo News',
  'source_url': 'https://www.yahoo.com/news/articles/woman-breaks-largo-house-eats-210012744.html'},
 {'slug': 'orlando-target-mobility-scooter-tell-the-police-i-said-hi',
  'title': "Florida Woman Accused of Pinning a Target Worker With a Scooter: 'Tell the Police I Said Hi'",
  'dek': 'She paid for some of it. The rest allegedly left by scooter, then by Mercedes. The police did, in time, get the message.',
  'category': 'Florida Woman',
  'location': 'Orlando',
  'date': '2026-12-21',
  'emoji': '🛒',
  'color': '#be123c',
  'image_prompt': 'Photorealistic, over-the-top scene at the exit of a giant generic Florida superstore: a fictional woman in huge '
                  'sunglasses hunched over the handlebars of a motorized shopping scooter like a motorcycle racer, basket overflowing with '
                  'merchandise flying into the air, a fictional store employee in a plain polo shirt pressed flat against the wall with '
                  "arms up, tire smoke curling from the scooter's tiny wheels, a red SUV with no rear bumper waiting in blazing sunshine "
                  'beyond the sliding doors, cinematic news-photo look, invented fictional people only, no logos, no readable text',
  'quick': 'Orange County deputies say a 44-year-old Winter Park woman used a store scooter to pin a Target employee against a wall on '
           'June 28 after leaving with $419.98 in unpaid goods, then later fled a traffic stop in a Mercedes, according to court records '
           'reported by Guessing Headlights. The robbery charge was dropped, but she still faces a felony fleeing count and two '
           'misdemeanors. She pleaded not guilty, missed a court date and turned herself in on Dec. 14.',
  'body': ['There are getaway cars. There are getaway boats, because this is Florida. And then there is the motorized shopping scooter, a '
           'machine built to carry a person and some paper towels at the speed of a polite stroll.',
           'Deputies in Orange County say one of those was the opening vehicle in a case that began at an Orlando Target in June and was '
           'still rolling through court this month. It came with a farewell line, too.',
           '## Aisle one: the scooter',
           'The story comes from arrest affidavits and court records obtained by the outlet Guessing Headlights. On June 28, investigators '
           "say, a woman at the Target on North Goldenrod Road climbed onto one of the store's motorized scooters and went shopping.",
           'She paid for some of it at self-checkout. Records show two purchases, for $91.47 and $115.77. Then, deputies say, she headed '
           'out with another $419.98 in merchandise that had never met a scanner.',
           'An employee stepped in. According to the affidavit, she bumped him with the scooter and pinned him against a wall, and he '
           'dropped the items he had recovered. She allegedly scooped them back up and left him with a message: "Tell the police I said '
           'hi."',
           'The employee reported pain but did not need medical attention, the records say. We would like to nominate him for a raise and '
           'a wider hallway.',
           '## Aisle two: the Mercedes',
           'The next ride was an upgrade. Investigators tied the case to a red 2019 Mercedes-Benz SUV with no rear bumper and an Instagram '
           'handle for nail services lettered across the back window.',
           'As disguises go, this is the opposite of one. It is a rolling business card.',
           'Deputies tried to pull the Mercedes over and the driver fled, according to the records. The citations that followed include '
           'two red lights run about two minutes apart, an expired registration and driving on a suspended or revoked license.',
           '## Aisle three: the paper trail',
           'Detectives later found the SUV at a Winter Park apartment complex. They say the bank card matched the two purchases that did '
           'get paid for, some of the unpaid merchandise was at her home, and the employee picked her out of a photo lineup.',
           'She admitted she had shopped at the store, the affidavit says, but denied stealing anything and pointed detectives to a '
           'relative instead. The detective believed that relative was in the Dominican Republic.',
           'Here is your reminder that paying for part of the cart creates a very tidy receipt for the rest of it.',
           "## What she's charged with",
           'She was first arrested on warrants for robbery and felony fleeing. Prosecutors dropped the robbery charge. What remains, '
           'according to the court file, is felony fleeing and eluding plus misdemeanor counts of petit theft and resisting the recovery '
           'of merchandise.',
           'She pleaded not guilty on Sept. 17. Then she missed a pretrial conference on Dec. 8, and the court forfeited her bonds and '
           'ordered her arrest. On Dec. 14 she turned herself in.',
           '## What happens next',
           'Her next court date is Jan. 7, 2027. The charges are only accusations, and she is presumed innocent unless proven guilty.',
           'As for the message, it was delivered. The police got the hello. They just preferred to answer it in person.'],
  'sources': [('Guessing Headlights via NewsBreak',
               'https://www.newsbreak.com/guessing-headlights-373736147/5078800227190-florida-woman-accused-of-ramming-target-employee-with-mobility-scooter-then-fleeing-deputies-in-mercedes-suv')],
  'source_name': 'Guessing Headlights via NewsBreak',
  'source_url': 'https://www.newsbreak.com/guessing-headlights-373736147/5078800227190-florida-woman-accused-of-ramming-target-employee-with-mobility-scooter-then-fleeing-deputies-in-mercedes-suv'},
 {'slug': 'disney-skyliner-three-wild-bobcats-below-gondola',
  'title': "Three Wild Bobcats Stroll Under Disney's Skyliner, and a Guest Screams Through Her FaceTime Call",
  'dek': "No ticket, no reservation, no Lightning Lane. Just three of Florida's native cats using the walkway.",
  'category': 'Wild Florida',
  'location': 'Walt Disney World, Bay Lake',
  'date': '2026-12-21',
  'emoji': '🐈',
  'color': '#0f766e',
  'image_prompt': 'Photorealistic, over-the-top golden-hour scene at a lush Florida resort: three majestic wild bobcats with tufted ears '
                  'strutting in a perfect line down a landscaped pathway like they own the place, a brightly colored generic gondola cabin '
                  'gliding just overhead with a fictional tourist pressed against the window screaming in delight and holding up a phone, '
                  'palm trees, sparkling lagoon, dramatic low sun, vivid color, cinematic news-photo look, invented fictional people only, '
                  'no logos, no readable text',
  'quick': 'A Walt Disney World guest riding the Skyliner filmed three wild bobcats walking on the path below as her gondola neared the '
           'Caribbean Beach Resort station, WDW News Today reported on Dec. 17. She was on a FaceTime call and started screaming. The cats '
           'kept walking. Bobcats are native to Florida and live all over the state.',
  'body': ['People pay a small fortune to see wild animals at Walt Disney World. There is an entire park for it, with trucks. One guest '
           'got the deluxe version by looking down.',
           "She was riding the Disney Skyliner, the resort's gondola system, when three wild bobcats strolled down the walkway underneath "
           'her. She did what any of us would do. She screamed, on a video call, while somebody on the other end wondered what on earth '
           'was happening in that gondola.',
           '## The sighting',
           'WDW News Today reported on Dec. 17 that the guest posted the video to TikTok under the name @mom.makes.the.magic. Her caption '
           'explains that she was on FaceTime when the screaming started.',
           'In the video, the camera tilts down and zooms in on three bobcats heading toward the trees and bushes beside the path. '
           "According to WDW News Today, she was on the last stretch into the Skyliner station at Disney's Caribbean Beach Resort, coming "
           'from the direction of the Art of Animation and Pop Century resorts.',
           'The cats, for their part, appear in no hurry at all. They had the relaxed pace of locals who know which entrance has no line.',
           '## They may be regulars',
           "This isn't the first report of a bobcat on that beat. In November, a Reddit user posted photos of one below the gondolas, and "
           'another commenter said they had spotted a bobcat in the same area in August.',
           'Disney Fanatic, which also covered the video, rounded up other resort wildlife that guests say they have seen: deer from the '
           'Monorail, rabbits at EPCOT, armadillos, and a snake at Blizzard Beach. None of them are on the payroll.',
           '## So what is a bobcat doing at Disney?',
           'Living there, more or less. The Florida Fish and Wildlife Conservation Commission says bobcats are found throughout the state, '
           'in deep forest, swamps and hammocks. Thick patches of saw palmetto and shrubs are where they like to den and rest.',
           "They're about twice the size of a house cat. In rural areas a bobcat may cover five or six square miles, the FWC says, while "
           'in cities and suburbs the range shrinks to about one or two.',
           'They mostly hunt at night. But the FWC notes they sleep only two or three hours at a time, so seeing one in the daytime is not '
           'all that strange. Seeing three at once, from a gondola, during a phone call, is still a very good day.',
           '## If you spot one',
           "Look, film, scream if you must, and keep your distance. Disney Fanatic's advice is to never approach, feed or touch wild "
           'animals, and to tell a cast member if one turns up in a guest area. That includes the ones that look like something from the '
           'gift shop.',
           '## Plan your bobcat commute',
           'If you want to try your luck from the air, check the calendar. The Skyliner is set to close for refurbishment from Jan. 24 '
           'through Jan. 30, 2027, with free buses filling in, according to WDW News Today.',
           'The bobcats have not announced any closure dates. They were here before the gondolas, and judging by that walk, they know it.'],
  'sources': [('WDW News Today', 'https://wdwnt.com/2026/12/video-guests-spots-bobcats-while-riding-the-skyliner-at-walt-disney-world/'),
              ('Disney Fanatic',
               'https://www.disneyfanatic.com/guest-spots-three-bobcats-from-the-disney-skyliner-a-reminder-that-florida-wildlife-still-calls-disney-world-home-el1/'),
              ('Florida Fish and Wildlife Conservation Commission', 'https://myfwc.com/wildlifehabitats/profiles/mammals/land/bobcat/')],
  'source_name': 'WDW News Today',
  'source_url': 'https://wdwnt.com/2026/12/video-guests-spots-bobcats-while-riding-the-skyliner-at-walt-disney-world/'},
 {'slug': 'kentucky-man-tracking-device-game-warden-truck-glasgow',
  'title': "Kentucky Man Accused of Putting a Tracking Device on a Game Warden's Patrol Vehicle",
  'dek': "Tracking is usually the warden's job. Officers say somebody tried to flip the script, one patrol vehicle at a time.",
  'category': 'Across America',
  'state': 'Kentucky',
  'location': 'Glasgow, Kentucky',
  'date': '2026-12-21',
  'emoji': '📡',
  'color': '#3f6212',
  'image_prompt': 'Photorealistic, over-the-top dusk scene on a misty wooded back road: a fictional man in full camouflage and a leafy '
                  'ghillie hood crawling on his belly under the bumper of a muddy unmarked green patrol truck, holding a comically large '
                  'blinking gadget with a glowing red light, while a fictional game warden in a plain olive uniform stands right behind '
                  'him with folded arms and a raised eyebrow, a curious whitetail buck watching from the tree line, cinematic news-photo '
                  'look, invented fictional people only, no logos, no readable text',
  'quick': 'A 58-year-old Glasgow, Kentucky, man is charged with first-degree stalking and unlawful use of a tracking device after a '
           "tracker was found on a game warden's patrol vehicle in December 2025, FOX 17 Nashville reported. Kentucky Fish and Wildlife "
           'announced the arrest on Friday, Dec. 18. He was released on a $2,500 bond and is due in court Jan. 20.',
  'body': ['There is an order to these things. The deer leaves tracks. The hunter follows the deer. The game warden keeps an eye on the '
           'hunter. Everyone knows their place in line.',
           'In Barren County, Kentucky, officers say somebody cut to the front and started following the warden.',
           '## The gadget',
           "A tracking device was found on a Kentucky game warden's patrol vehicle in December 2025, according to FOX 17 Nashville. WCLU "
           'Radio, citing a uniform citation, reported that the Kentucky Department of Fish and Wildlife Resources opened its '
           'investigation on Dec. 4.',
           'None of the reports say what kind of device it was, exactly where on the vehicle it had been tucked, or who spotted it. We do '
           "know it was attached to a vehicle driven by a person whose whole career is noticing things that don't belong in the woods.",
           '## A year later, a knock',
           'The case took its time. On Friday morning, Dec. 18, Kentucky Fish and Wildlife Law Enforcement announced that game wardens had '
           'served an arrest warrant on a 58-year-old Glasgow man. Montana Outdoor reported that five wardens took part.',
           'Five. If you are ever tempted to monitor the location of a game warden, please consider the possibility of learning the '
           'location of five of them at once.',
           '## The charges',
           'He is charged with first-degree stalking and unlawful use of a tracking device. Montana Outdoor reported that the stalking '
           'count is a Class D felony in Kentucky.',
           "The reports don't include a motive or any statement from the man or an attorney, so we can't tell you why anyone would want to "
           'know where a game warden was at all times. We trust you to sit quietly with that question.',
           '## A note from Florida',
           'Down here, wildlife officers spend their days with gators, pythons and people selling lizards out of their trunks. We have '
           'seen a man on a jet ski tell one of them "Bye!" and gun it. But putting a gadget on the truck itself? Kentucky, that is a new '
           'one, and we are a little impressed and very concerned.',
           '## What happens next',
           'He was released on a $2,500 bond, FOX 17 reported, and has a court date of Jan. 20, 2027. The charges are only accusations, '
           'and he is presumed innocent unless proven guilty.',
           'Until then, let the record show that the natural order has been restored in Barren County. The deer are ahead of the hunters, '
           'the wardens are behind the hunters, and nobody is supposed to be behind the wardens.'],
  'sources': [('FOX 17 Nashville',
               'https://fox17.com/news/local/arrest-made-after-tracking-device-placed-on-kentucky-game-wardens-patrol-vehicle'),
              ('WCLU Radio', 'https://www.wcluradio.com/2026/12/18/glasgow-man-charged-with-tracking-game-warden/'),
              ('Montana Outdoor',
               'https://www.montanaoutdoor.com/2026/12/not-your-average-wildlife-tracking-operation-for-a-glasgow-ky-man/')],
  'source_name': 'FOX 17 Nashville',
  'source_url': 'https://fox17.com/news/local/arrest-made-after-tracking-device-placed-on-kentucky-game-wardens-patrol-vehicle'},
 {'slug': 'california-sea-lion-byron-highway-couch-sandhill',
  'title': 'California Sea Lion Shuts Down a Highway Before Dawn, Then Stretches Out on a Couch',
  'dek': 'He was about 3½ miles from the nearest water. The couch was red, it was outside, and it was apparently perfect.',
  'category': 'Across America',
  'state': 'California',
  'location': 'Byron, California',
  'date': '2026-12-21',
  'emoji': '🦭',
  'color': '#1d4ed8',
  'image_prompt': 'Photorealistic, over-the-top pre-dawn scene in a rural California front yard: an enormous glossy sea lion sprawled like '
                  'a king across a battered red couch on the lawn, chin up and eyes blissfully closed, flippers draped over the armrest, '
                  'two fictional highway patrol officers standing nearby scratching their heads in the glow of red and blue lights, a line '
                  'of stopped cars with headlights on the dark two-lane road behind them, light fog, cinematic detail, cinematic '
                  'news-photo look, invented fictional people only, no logos, no readable text',
  'quick': 'A California sea lion was reported walking along Byron Highway in Contra Costa County at about 4:38 a.m. on Thursday, Dec. 17, '
           'roughly 3½ miles from the nearest waterway, the Sacramento Bee reported. The road closed for less than an hour while officers '
           'herded him into a yard, where he settled onto a couch. Rescuers named him Sandhill and took him to the Marine Mammal Center in '
           'Sausalito.',
  'body': ["Everybody has had a night like this. You're a long way from home, you've been walking on the shoulder of a highway since who "
           "knows when, and then, like a vision, there it is on somebody's lawn. A couch.",
           'The difference is that this particular traveler was a sea lion.',
           '## 4:38 a.m., Byron Highway',
           "Drivers in unincorporated Byron, in Northern California's Contra Costa County, reported the animal walking along the shoulder "
           'at about 4:38 a.m. on Thursday, Dec. 17, the Sacramento Bee reported, citing the California Highway Patrol.',
           'Then he moved into the traffic lanes, and the highway closed for a little under an hour. Officers put the nearest waterway at '
           "roughly 3½ miles away. Sea lions aren't built for a 5K, but nobody had told him.",
           '## The couch',
           'Officers herded him off the road and into the yard of a nearby home. In the yard was a discarded red couch. The sea lion '
           "looked at the couch. The couch, presumably, looked like the best thing he'd seen all night.",
           'The CHP posted photos of him lounging on it. The agency said he "appeared uninjured and unbothered," HeyDay News reported, '
           'which is also how we would like to be described at every family holiday.',
           '## Meet Sandhill',
           'Rescuers from the Marine Mammal Center named him Sandhill, loaded him up and drove him to their hospital in Sausalito, about '
           'two hours away. The whole response took around six hours, a center spokesperson told HeyDay News.',
           'He is an adult male. The California Post, citing the center, put him at about 330 pounds, though other outlets gave very '
           'different numbers. Nobody asked the couch.',
           "## How's he doing?",
           'A Friday exam found him moderately underweight and dehydrated but not injured, according to HeyDay News. He was given fluids, '
           'stayed alert and was eating herring. Lab results were still pending.',
           'Nobody knows exactly where his walk began. The center pointed to canals and waterways around Discovery Bay, and HeyDay News '
           'noted that sightings of male sea lions in the Sacramento-San Joaquin Delta have become more common over the past two decades.',
           '## What to do if one shows up on your patio furniture',
           'Admire from afar. Sea lions are protected under federal law, and even a sleepy one is a large wild animal with teeth. Call '
           'your local marine mammal rescue group and let the professionals negotiate.',
           '## A word from Florida',
           "We have to respect it. Our state has gators on doormats and iguanas falling out of trees, but we can't recall one of them "
           'picking out furniture.',
           "Get well soon, Sandhill. When you're ready to head back to sea, take the canal. And if anyone in Byron is missing a buyer for "
           'a used red couch, it now comes with a celebrity endorsement.'],
  'sources': [('The Sacramento Bee via Yahoo News', 'https://www.yahoo.com/news/articles/sea-lion-shuts-down-california-202657134.html'),
              ('HeyDay News', 'https://heyday.news/articles/byron-highway-sea-lion-sandhill-underweight-dehydrated-525f564e'),
              ('California Post via Yahoo News', 'https://www.yahoo.com/news/articles/bizarre-moment-massive-sea-lion-162538376.html')],
  'source_name': 'The Sacramento Bee via Yahoo News',
  'source_url': 'https://www.yahoo.com/news/articles/sea-lion-shuts-down-california-202657134.html'},
{'slug': 'g20-escort-10-police-harleys-crash-florida-turnpike-fhp-blames-road',
 'title': "Ten Police Harleys Go Down on Florida's Turnpike During a G20 Escort. FHP Says the Road Did It",
 'dek': 'Five riders were treated for non-life-threatening injuries. The prime suspect, per FHP: rain-soaked debris and a mystery slick.',
 'category': 'Wild Florida',
 'location': "Florida's Turnpike, Broward County",
 'date': '2026-12-20',
 'emoji': '🏍️',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top night scene on a rain-soaked Florida highway: a long line of ten gleaming police '
                 'motorcycles toppled on their sides like dominoes across wet asphalt shining with red and blue light, fictional '
                 'motorcycle officers in helmets and rain gear standing up and dusting themselves off in disbelief, a black motorcade of '
                 'shiny SUVs with small flags waiting politely behind them, a road crew in reflective vests pushing a giant squeegee at a '
                 'mysterious glistening puddle, palm trees bending in the downpour, cinematic news-photo look, invented fictional people '
                 'only, no logos, no readable text',
 'quick': "Ten police motorcycles, five from the Florida Highway Patrol and five from the Miami-Dade Sheriff's Office, overturned on the "
          'southbound Turnpike near Hollywood Boulevard early on Tuesday, Dec. 15, while escorting G20 summit dignitaries from Mar-a-Lago '
          'to Doral. One trooper and four deputies were treated for non-life-threatening injuries. FHP says heavy rain broke up debris '
          'already on the road and the slick pavement was the only cause.',
 'body': ["There are many ways to make an entrance at a world summit. Ten police motorcycles lying on their sides across Florida's "
          "Turnpike in the middle of the night was not on anyone's run of show.",
          'Yet that is how the G20 week went for a motorcade escort in South Florida, according to the Florida Highway Patrol. Ten '
          'Harley-Davidsons went down. And FHP has named the culprit, and it is not a rider. It is the road.',
          '## The ride',
          'The crash happened around 1:30 a.m. on Tuesday, Dec. 15, on the southbound Turnpike near Hollywood Boulevard, the Miami Herald '
          'reported, in a story republished by Officer.com. Motorcycle officers were riding ahead of a convoy of G20 summit VIPs and staff '
          'headed from Mar-a-Lago in Palm Beach to summit headquarters in Doral.',
          "Five of the bikes belonged to FHP and five to the Miami-Dade Sheriff's Office. All ten ended up on the pavement, according to "
          'WPTV and the Herald.',
          '## The suspect: wet garbage',
          'FHP spokesperson Lt. Indiana Miranda said a heavy downpour caused debris that was already on the road to start breaking apart, '
          "making the surface slick. Crews activated the state's Rapid Incident Scene Clearance program to remove what officials called an "
          'unknown slick substance.',
          'So, to recap: a road, a rainstorm and some mystery goo took out a ten-bike police formation in one shot. Somewhere, every '
          'Floridian who has hydroplaned on I-95 in a summer storm is nodding grimly.',
          'FHP did not hedge in its statement to WPTV: "The unsafe roadway is the only cause." Case closed, at least for the riders. The '
          'pavement has not commented.',
          '## The damage',
          'One FHP trooper and four Miami-Dade deputies were taken for treatment with non-life-threatening injuries, the agencies said. '
          'Miami-Dade Sheriff Rosie Cordero-Stutz said no civilians or members of any G20 delegation were involved in the crash, and that '
          "her office's priority was the well-being of its people. Miami-Dade Mayor Daniella Levine Cava posted her support for the "
          'injured deputies.',
          "We will say it plainly, with no joke attached: here's to a fast recovery for all five.",
          '## Who was in the motorcade?',
          'That part is classified, more or less. FHP said it would not release which dignitaries were being moved at the time, citing '
          'federal protocols. Whoever it was got to Doral with a story they will not be allowed to tell.',
          'The crash shut down the Turnpike from I-595 to Hollywood Boulevard for several hours, and southbound drivers were diverted onto '
          'Griffin Road, per WPTV and the Herald. Commuters who were annoyed by that detour can take comfort in knowing they were briefly '
          'part of international diplomacy.',
          '## What happens next',
          'FHP says the investigation is ongoing. Three days later, the Tampa Bay Times took a deeper look at how a single stretch of wet '
          'road could take down ten trained riders at once, under a headline calling it a perfect storm.',
          'The lesson for the rest of us is the one Florida teaches every rainy season: the first few minutes of a downpour turn the '
          'highway into a slip-and-slide. The G20 got the full Florida welcome. It just came from the Turnpike.'],
 'sources': [('WPTV', 'https://www.wptv.com/news/state/10-law-enforcement-motorcycles-overturn-during-g20-dignitary-escort-fhp'),
             ('Miami Herald via Officer.com',
              'https://www.officer.com/vehicles-fleet/vehicles-equipment/motorcycles-accessories/news/55425547/five-florida-officers-injured-in-crash-during-escort-for-g20-summit'),
             ('Tampa Bay Times',
              'https://www.tampabay.com/news/florida/2026/12/18/perfect-storm-how-10-florida-motorcycle-cops-crashed-during-g20-summit/')],
 'source_name': 'WPTV',
 'source_url': 'https://www.wptv.com/news/state/10-law-enforcement-motorcycles-overturn-during-g20-dignitary-escort-fhp'},
{'slug': 'new-hampshire-man-plane-abandoned-quebec-says-hes-in-moscow',
 'title': "New Hampshire Man Takes Off in a Small Plane. It Turns Up Abandoned in Quebec. He Says He's in Moscow",
 'dek': 'He told a magazine he was sorry about the plane and offered to pay for it. His travel companion, allegedly: a former Florida '
        'deputy.',
 'category': 'Across America',
 'state': 'New Hampshire',
 'location': 'Laconia, New Hampshire',
 'date': '2026-12-20',
 'emoji': '🛩️',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top scene at a small snowy rural airport in Quebec: a lonely little white single-engine '
                 'propeller plane parked by itself on an icy apron with its door hanging open, a fictional provincial police officer in a '
                 'fur hat peering inside with a flashlight, a single fur ushanka hat and a tiny paper airplane left on the pilot seat, '
                 'snowflakes swirling, pale winter sunset, cinematic news-photo look, invented fictional people only, no logos, no '
                 'readable text, no registration numbers',
 'quick': "A small Piper plane from a Laconia, New Hampshire, aviation company's fleet went missing after taking off from Laconia "
          'Municipal Airport and turned up abandoned on Dec. 17 at an airport outside Montreal, Quebec police said. The 31-year-old man '
          'believed to have flown it, who is on federal supervised release for passport and wire fraud, told WIRED he is now in Moscow. '
          'Authorities have not confirmed where he is.',
 'body': ['Most people who want to leave New Hampshire in December drive to Florida. One man, authorities believe, took a slightly '
          'different route: a small plane, a quiet landing in Canada, and then, by his own account, Moscow.',
          'Florida, for once, can only watch. Mostly.',
          '## The disappearing Piper',
          'The plane is a 1973 Piper PA-28 from the fleet of Emerson Aviation at Laconia Municipal Airport, according to AVweb. New '
          'Hampshire State Police said it was reported missing after taking off from Laconia on a Sunday morning, Boston.com reported.',
          'The man believed to be its pilot is a 31-year-old from the town of Hill, New Hampshire, according to Boston.com and AVweb.',
          '## Found in Quebec, minus one pilot',
          'Shortly before 1 p.m. on Thursday, Dec. 17, Quebec provincial police found the plane abandoned at Saint-Hyacinthe Airport '
          'outside Montreal. No one was aboard or nearby, and authorities told NBC Boston it appeared to have landed without incident, '
          'AVweb reported.',
          'The Sûreté du Québec said all indications suggest the presumed pilot may have already left Canada, and a Royal Canadian Mounted '
          'Police spokesperson said the same, per Boston.com.',
          '## A complicated resume',
          'According to the reports, the man pleaded guilty in 2023 to passport fraud and wire fraud, tied to what federal prosecutors '
          'called a sophisticated hack of his former employer, Motorola Solutions. While awaiting trial, he allegedly tried to get a '
          'passport using a fake birth certificate and state ID. He finished his prison sentence in 2024 and has been on federal '
          'supervised release since.',
          'In March, AVweb reported, he asked a court to end that supervision early, citing travel restrictions. WIRED also reported he '
          'had been summoned by a federal grand jury in a separate computer fraud and identity theft investigation this month.',
          '## The call from Moscow',
          'Then came the twist. WIRED reported the man told the magazine by video call that he is in Moscow, apologized for taking the '
          'plane and offered to pay for its use. "Send me a bill," he said, per WIRED\'s account as reported by Boston.com.',
          "His company in Moscow, according to WIRED, is a former Florida sheriff's deputy who fled to Russia in 2016 while facing charges "
          'in the U.S. So yes, even this story found a way to have a Florida Man in it. We are nothing if not consistent.',
          '## What happens next',
          'None of this is confirmed. Authorities have not said where the man is or how he could have gotten from a small Quebec airfield '
          'to Russia, and his account comes only from his own statements to WIRED. None of the reports say he has been charged over the '
          'plane. Anyone accused of a crime is presumed innocent until proven guilty.',
          'As for Emerson Aviation, it has a 1973 Piper sitting in Quebec and, apparently, an open invitation to send an invoice to '
          'Moscow. Good luck with the return address.'],
 'sources': [('Boston.com', 'https://www.boston.com/news/local-news/2026/12/18/missing-new-hampshire-plane-canada/'),
             ('AVweb', 'https://avweb.com/aviation-news/missing-plane-found-canada-pilot-russia/')],
 'source_name': 'Boston.com',
 'source_url': 'https://www.boston.com/news/local-news/2026/12/18/missing-new-hampshire-plane-canada/'},
{'slug': 'polk-hialeah-man-urinates-on-deputy-patrol-car-7-eleven-beer',
 'title': 'Florida Man Refused Beer at a 7-Eleven Ends Up Urinating on a Polk Deputy, Sheriff Says',
 'dek': 'Grady Judd says the clerk cut him off first. Then the beer cans flew. Then things got wet in the back seat.',
 'category': 'Florida Man',
 'location': 'U.S. 27, Polk County',
 'date': '2026-12-20',
 'emoji': '🚓',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top late-night scene outside a brightly lit Florida convenience store on a busy highway: a '
                 'fictional sweaty man in a rumpled tank top being guided into the back of a sheriff patrol SUV by two fictional deputies, '
                 'one deputy leaping back with a look of pure horror and holding his clipboard up like a shield, crushed beer cans '
                 'scattered across the parking lot, a fictional store clerk watching through the glass door with arms crossed, red and '
                 'blue lights bouncing off puddles, palm trees and humid haze, cinematic news-photo look, invented fictional people only, '
                 'no logos, no readable text',
 'quick': 'A 36-year-old Hialeah man was arrested after a clerk at a 7-Eleven on Highway 27 in Polk County refused to sell him beer '
          'because he was already drunk, deputies say. Sheriff Grady Judd says the man threw beer cans at the clerk, fought deputies, then '
          'pulled down his pants in the back of a patrol car and urinated toward a deputy. He faces a battery count, which Judd called a '
          'felony.',
 'body': ['Some nights, the 7-Eleven says no. Most people take the hint, buy a hot dog and go home. In Polk County, Sheriff Grady Judd '
          'says, one customer took a different route, and it ended with a deputy needing a very long shower.',
          'Judd laid out the whole saga in a Facebook video on Friday, and it has the full Florida arc: a beer run, a refusal, flying '
          'cans, a scuffle, and a patrol car back seat that will never be the same.',
          '## The beer that never was',
          'According to the sheriff, a 36-year-old man from Hialeah walked into a 7-Eleven on Highway 27 hoping to buy beer. The clerk '
          'looked at him and said no. The reason, per FOX 13 and LiveNOW from FOX: he was already drunk, and selling him more would be a '
          'liability.',
          'That is, by the way, exactly the job. Clerks are not supposed to pour gasoline on a fire, and in Florida that fire is usually '
          'wearing flip-flops.',
          '## Then came the cans',
          'Instead of leaving, deputies say, the man got angry while the clerk tried to calm him down and get him out the door. Then he '
          'started throwing beer cans at the clerk. So the beer did get used that night. Just not the way Anheuser-Busch intended.',
          'The clerk called law enforcement. When deputies arrived, the sheriff says, the man resisted arrest and battered deputies while '
          'they were detaining him.',
          '## The ride to jail',
          'Deputies finally got him into a patrol car for the trip to the county jail. That is normally the quiet part of the story. Not '
          'this time.',
          'According to Judd, the man wiggled around in the back seat, pulled his pants down and urinated toward a deputy, splashing both '
          'the seat and the deputy. Judd, never one to undersell a moment, made it clear the man had exposed himself in the process, and '
          'said the deputy did not appreciate it one bit.',
          'The sheriff also offered his own scouting report on the suspect\'s condition: "He was so drunk he couldn\'t hit the ground with '
          'his hat."',
          '## What happens next',
          'Judd said the man faces a battery count for the back-seat incident, on top of what happened at the store, and summed up the law '
          'in a sentence every Floridian should memorize: urinating on a deputy is a felony. The full list of charges had not been '
          'released as of Saturday, according to FOX 13.',
          'Mock-serious public service announcement: if a convenience store clerk tells you that you have had enough, the correct response '
          'is "fair enough." Not cans. And definitely not whatever happened next.',
          'The man is presumed innocent until proven guilty in court. The deputy, we assume, is presumed in need of new pants.'],
 'sources': [('LiveNOW from FOX',
              'https://www.livenowfox.com/news/if-you-urinate-deputy-its-felony-florida-man-arrested-after-patrol-car-incident'),
             ('FOX 13 Tampa Bay via Yahoo News', 'https://www.yahoo.com/news/articles/pcso-man-urinates-polk-county-215110610.html')],
 'source_name': 'LiveNOW from FOX',
 'source_url': 'https://www.livenowfox.com/news/if-you-urinate-deputy-its-felony-florida-man-arrested-after-patrol-car-incident'},
{'slug': 'indian-shores-st-patricks-festival-renamed-spring-festival-anti-dei-law',
 'title': "Florida Beach Town Renames Its St. Patrick's Festival the 'Spring Festival' Over the State's Anti-DEI Law",
 'dek': 'The bagpipers may or may not survive. The shamrock, legally speaking, is now a liability.',
 'category': 'Wild Florida',
 'location': 'Indian Shores, Pinellas County',
 'date': '2026-12-20',
 'emoji': '☘️',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top sunny scene on a Gulf Coast beach town street in Florida: a fictional town worker on a '
                 'ladder nervously painting over a giant green shamrock on a festival banner with plain pastel spring flowers, below him a '
                 'fictional bagpiper in a kilt and a fictional Irish dancer in a curly wig staring up in disbelief, a confused seagull '
                 'wearing a tiny green bow tie on a lamppost, palm trees and turquoise water in the background, cinematic news-photo look, '
                 'invented fictional people only, no logos, no readable text',
 'quick': "Indian Shores, a Pinellas County beach town, has agreed to rename its long-running St. Patrick's Day festival the Spring "
          'Festival, the Tampa Bay Beacon and FOX 13 reported. The town attorney warned that sponsoring a celebration tied to Irish '
          'heritage could invite lawsuits under SB 1134, the new state law barring local governments from promoting DEI, which takes '
          "effect Jan. 1, 2027. Planning resumes after New Year's.",
 'body': ["Every March, Florida's Gulf beaches turn green. Green beer, green hats, green sunburn. In Indian Shores, at least on paper, "
          'that green is about to become a gentle, legally neutral pastel.',
          "The tiny Pinellas County town has decided to rename its St. Patrick's Day festival the Spring Festival, according to the Tampa "
          'Bay Beacon and FOX 13. The reason is not a lack of leprechauns. It is a new state law.',
          '## How a saint became a legal risk',
          'The law is Senate Bill 1134, which Gov. Ron DeSantis signed in April. Starting Jan. 1, 2027, it bars counties and cities from '
          'funding, promoting or taking official action related to DEI, short for diversity, equity and inclusion. The law has exceptions '
          "for certain state and federal holidays, the Beacon reported. St. Patrick's Day is not on the list.",
          "At a Dec. 8 Town Council meeting, Town Attorney Noah Daiker raised the concern that a town-sponsored St. Patrick's Day "
          'celebration is tied to Irish ethnicity, which could expose the town to a lawsuit. FOX 13 reported he estimated defending one '
          'could cost taxpayers $100,000 to $1 million, even if the town won.',
          '## Spring Fling, anyone?',
          'Council member Ellen A. Bauer asked whether calling it a Spring Fling or a Spring Festival would solve the problem, the Beacon '
          'reported. The council agreed on the Spring Festival by consensus.',
          'Mayor Diantha Schear told FOX 13 the town could not afford to gamble, since a small beach town has no deep pockets for a court '
          'fight. She also told the station she was not sure how successful the renamed event would be.',
          '## Not the first, not the last',
          "Indian Shores is not alone. In November, Delray Beach canceled its city-run St. Patrick's Day parade, citing the same law, and "
          'DeSantis accused that city of deliberately overreacting to make a point, the Beacon noted.',
          'The Indian Shores festival started in March 2010, according to FOX 13, and has featured bagpipers, Irish dancers and live '
          'music. Whether the bagpipes, the dancers or anything else Irish will survive the rebrand has not been decided.',
          '## What happens next',
          'Planning for the Spring Festival is expected to pick back up after the first of the year. So in March, somewhere on the Gulf, a '
          'bagpiper may stand on a stage under a Spring Festival banner and play a song that is extremely, unmistakably Irish. Somewhere, '
          'a town attorney will reach for the antacids.',
          'Only in Florida does a fifth-century saint need a lawyer.'],
 'sources': [('Tampa Bay Beacon',
              'https://www.tampabaybeacons.com/2026/12/15/indian-shores-renames-st-patricks-festival-to-comply-with-anti-dei-law/'),
             ('FOX 13 Tampa Bay via Yahoo News',
              'https://www.yahoo.com/news/politics/articles/indian-shores-st-patricks-day-015702473.html')],
 'source_name': 'Tampa Bay Beacon',
 'source_url': 'https://www.tampabaybeacons.com/2026/12/15/indian-shores-renames-st-patricks-festival-to-comply-with-anti-dei-law/'},
{'slug': 'daytona-beach-peabody-bandshell-bartenders-cant-keep-tips',
 'title': "Daytona Beach's City Bartenders Can't Keep Their Tips. The Tip Box Goes Somewhere in the Back",
 'dek': 'The city calls the money "donations." The city manager, asked how it works, said he couldn\'t tell you.',
 'category': 'Wild Florida',
 'location': 'Daytona Beach, Volusia County',
 'date': '2026-12-20',
 'emoji': '🍸',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top scene at the bar of a grand old Florida concert hall after a show: a fictional bartender in '
                 'a black vest watching sadly as a fictional man in a suit carries away an overflowing glass tip jar stuffed with cash '
                 'through a door marked only by a glowing exit-style light with no words, coins and dollar bills fluttering to the floor, '
                 'a line of fictional concertgoers in sparkly outfits holding up money in confusion, warm theater lighting and velvet '
                 'curtains, cinematic movie-still look, invented fictional people only, no logos, no readable text',
 'quick': 'Bartenders at two city-run Daytona Beach venues, the Peabody Auditorium and the Daytona Beach Bandshell, say they cannot keep '
          'customer tips, WFTV reported. The city says they are paid $16 an hour, so the tip boxes are treated as donations for the venue, '
          'which brought in $14,948 last fiscal year. Asked about it at a commission meeting, the city manager said he would look into it.',
 'body': ['You tip your bartender. It is practically the law of the land in Florida, right up there with hurricane snacks and complaining '
          'about I-4. But at two city-run venues in Daytona Beach, that dollar may not be going where you think.',
          'Bartenders at the Peabody Auditorium and the Daytona Beach Bandshell say they are not allowed to keep customer tips, according '
          'to WFTV. The tip boxes get collected after events, and the money goes to the city.',
          '## The view from behind the bar',
          'A city employee, whom WFTV did not name to protect their job prospects, told the station workers were told not to accept tips '
          'because they are city employees. They were told the boxes were donations to help the Peabody, and they never see the money.',
          'The employee described the end of a shift this way: when they get cut, someone carries the tip box off to a room in the back.',
          "## The city's math",
          "The city gave WFTV its reasons. The bartenders earn $16 an hour, which the city says is $1 above Florida's current minimum "
          'wage, so they are barred from accepting tips. The city also cited ethics concerns about government workers taking tips, plus '
          'the extra payroll and recordkeeping that tips would require under IRS rules and the Fair Labor Standards Act. A flat hourly '
          'rate, the city says, keeps things simple.',
          'As for the money: the city calls the contents of the boxes donations that help secure future bookings and promote shows. It '
          'reported $14,948 in donations last fiscal year and $2,935 since Oct. 1.',
          'Mock-serious note for concertgoers: if you were trying to tip the guy who made your rum and Coke, you may have instead '
          'sponsored a future tribute band. Congratulations on your patronage of the arts.',
          '## The meeting',
          'The issue surfaced at a City Commission meeting on Wednesday, when Commissioner Stacy Cantu asked city leaders whether '
          'bartenders receive tips. City Manager Deric Feacher answered, "I couldn\'t tell you," WFTV reported, and said he would research '
          "the city's process.",
          'WFTV also noted that Florida allows employers to pay tipped workers $11.98 an hour as long as wages plus tips average at least '
          '$15. The article did not say whether the city looked at that option.',
          '## What happens next',
          'For now, no change has been announced. The only promise on the table is that the city manager will look into it. In the '
          'meantime, the tip box keeps filling up, and somewhere in the back of a historic auditorium, the arts are very well hydrated.'],
 'sources': [('WFTV Channel 9',
              'https://www.wftv.com/news/local/daytona-beach-city-venue-bartenders-are-barred-keeping-customer-tips/AP4BM4ISLNFUBMC7RHG24RTGLI/')],
 'source_name': 'WFTV Channel 9',
 'source_url': 'https://www.wftv.com/news/local/daytona-beach-city-venue-bartenders-are-barred-keeping-customer-tips/AP4BM4ISLNFUBMC7RHG24RTGLI/'},
{'slug': 'massachusetts-man-fought-leaf-blowers-accused-throwing-rock-landscaper-brookline',
 'title': 'Massachusetts Man Who Spent Years Fighting Gas Leaf Blowers Accused of Throwing a Rock at a Landscaper',
 'dek': 'He took his crusade to Town Meeting in 2019 and 2022. Police say in November it went over a fence.',
 'category': 'Across America',
 'state': 'Massachusetts',
 'location': 'Brookline, Massachusetts',
 'date': '2026-12-20',
 'emoji': '🍂',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top autumn scene in a leafy New England suburb: a fictional young landscaper in earmuffs and a '
                 'safety vest holding a roaring gas leaf blower that is blasting a tornado of orange and red leaves, ducking as a small '
                 'rock arcs through the air from behind a tall wooden fence, a fictional older man in a cardigan peeking over the fence '
                 'with a furious expression, another fictional landscaper pointing in shock, brick colonial homes and bare maple trees, '
                 'golden morning light, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A 78-year-old Brookline, Massachusetts, man known for campaigning against gas leaf blowers has been charged with assault and '
          'battery with a dangerous weapon after police say a rock hit a 21-year-old landscaper on the head on Nov. 28, Boston.com '
          'reported. The man denies throwing it, and his lawyer says he is innocent. He is due in Brookline District Court on Jan. 5.',
 'body': ['Florida has its noise feuds. Mostly they involve airboats, leaf blowers at 7 a.m. and the neighbor who tests his karaoke '
          'machine every Sunday. But this week Massachusetts showed it can bring a leaf blower beef all the way to court.',
          'According to Boston.com, a 78-year-old Brookline man who has spent years fighting gas-powered leaf blowers has been charged '
          'with assault and battery with a dangerous weapon. The alleged weapon: a rock.',
          '## What police say happened',
          'Police were called to Willow Crescent shortly after 9:40 a.m. on Nov. 28, the outlet reported, citing a report first published '
          'by Brookline.News. A 21-year-old landscaper had been blowing leaves along a fence line when a rock hit him on the top of the '
          'head.',
          'Officers found him sitting on the ground, icing a knot on his head. He declined a medical evaluation. A second landscaper told '
          'police he saw a man on the other side of the fence, and the description matched the 78-year-old.',
          '## A history with the blowers',
          "The neighbor whose yard was being cleared told police he and the man had argued before over the crew's blowers, according to "
          'Boston.com. The owner of the landscaping company alleged he harasses his employees again and again.',
          'The man is a well-known critic of gas leaf blowers. He has pushed at Brookline Town Meeting to scale them back or ban them, '
          'including at a special meeting in 2019 and the annual meeting in 2022. Brookline already heavily restricts commercial crews '
          'from using gas blowers outside limited windows in spring and fall.',
          'Mock-serious observation: there are many ways to make a leaf blower quieter. A town bylaw is one. Earplugs are another. Neither '
          'involves geology.',
          '## His side',
          'He denied throwing the rock, police said, and told officers a landscaper had threatened him years ago after he reported a crew '
          'to the town for using gas blowers. Officers wrote that he seemed nervous when they first questioned him.',
          'His attorney, Michael A. Contant, told Boston.com his client maintains his innocence and that the evidence will bear that out.',
          '## What happens next',
          'He received a court summons and is scheduled to be arraigned Jan. 5 in Brookline District Court. The charge is a felony in '
          'Massachusetts. He is presumed innocent unless proven guilty.',
          'Down in Florida, where our leaves fall roughly never, we are watching with interest and a great deal of gratitude for palm '
          'trees.'],
 'sources': [('Boston.com', 'https://boston.com/news/crime/2026/12/17/brookline-man-leaf-blower-rock-landscaper')],
 'source_name': 'Boston.com',
 'source_url': 'https://boston.com/news/crime/2026/12/17/brookline-man-leaf-blower-rock-landscaper'},
{'slug': 'wisconsin-man-bites-inflatable-snowman-burlington-turns-himself-in',
 'title': 'Wisconsin Man Caught on Video Biting an Inflatable Snowman at 4 a.m. Turns Himself In',
 'dek': 'Police asked the public to help find the "possible vampire." Frosty deflated on the spot.',
 'category': 'Across America',
 'state': 'Wisconsin',
 'location': 'Burlington, Wisconsin',
 'date': '2026-12-20',
 'emoji': '⛄',
 'color': '#0369a1',
 'image_prompt': 'Photorealistic, over-the-top 4 a.m. scene on a snowy small-town Wisconsin front lawn lit by Christmas lights: a '
                 'fictional man in plaid pajamas and bare feet leaning in to bite the arm of a giant glowing inflatable snowman that is '
                 'dramatically collapsing with a puff of air, its carrot nose drooping, snow falling, a doorbell-camera fisheye look with '
                 'a cold blue night tint, other cheerful lawn inflatables watching in horror, cinematic and absurd, invented fictional '
                 'people only, no logos, no readable text',
 'quick': 'Police in Burlington, Wisconsin, say a man was caught on video around 4 a.m. on Nov. 26 walking up to an inflatable snowman, '
          'biting it, and walking off as it deflated. After police posted the video asking for help finding the "possible vampire," the '
          'man turned himself in and was described as remorseful. No charges were mentioned in the reports.',
 'body': ['Florida, we need to talk. You have the airboat Santas, the flamingo lawn ornaments and the guy who decorated his Jeep with '
          '11,000 lights. But Wisconsin just introduced a new holiday tradition, and it has teeth.',
          'According to the Burlington Police Department, a man was caught on camera biting an inflatable snowman in the middle of the '
          'night. The snowman did not survive the encounter, at least not in inflated form.',
          '## The 4 a.m. snack',
          'It happened around 4 a.m. on Nov. 26, police said. The video, as described by LiveNOW from FOX, shows a man who appears to be '
          'wearing pajamas and no shoes walk up to the decoration and bite into its arm. The Daily Beast described it as a bite to the '
          'hand. Either way, the snowman deflated instantly.',
          'Then the man simply walked away. No chase. No getaway sled. Just a quiet stroll off into a Wisconsin night, barefoot, in late '
          'November, which on its own raises questions.',
          '## The manhunt for a "possible vampire"',
          'Burlington police turned to Facebook. According to the Daily Beast, the department said it had never seen anything like it and '
          'asked the public to help identify the "possible vampire" on the loose.',
          'Police also wondered aloud about motive: a personal grudge, a holiday disagreement, or whether the snowman had said something '
          'offensive. They also said they hoped the snowman would rise again.',
          '## The confession',
          'The post worked. After the video spread online, the man turned himself in, and police later updated the post to say he was '
          'sorry about it, both outlets reported. The reports did not mention any charges, his age or the cost of the snowman.',
          'Mock-serious holiday safety tip: inflatable snowmen are made of nylon and air. They contain no nutritional value. They are not '
          'a midnight snack, even in Wisconsin, even after cheese curds.',
          '## The bottom line',
          'No one was hurt, unless you count Frosty, and police seem hopeful he will make a full recovery with an air pump. Down here in '
          'Florida, our inflatable snowmen mostly melt from the humidity. At least nobody is biting them. Yet.'],
 'sources': [('LiveNOW from FOX',
              'https://www.livenowfox.com/news/watch-man-turns-himself-after-video-shows-him-biting-inflatable-snowman'),
             ('The Daily Beast',
              'https://www.thedailybeast.com/man-turns-himself-in-after-biting-inflatable-snowman-in-burlington-wisconsin')],
 'source_name': 'LiveNOW from FOX',
 'source_url': 'https://www.livenowfox.com/news/watch-man-turns-himself-after-video-shows-him-biting-inflatable-snowman'},
{'slug': 'fort-pierce-chimp-roger-first-chimpanzee-pacemaker-save-the-chimps',
 'title': 'Florida Sanctuary Chimp Becomes the First Chimpanzee Known to Get a Pacemaker',
 'dek': 'Roger, 35, runs his group on a Fort Pierce island. Now a wireless gadget inside his heart helps run Roger.',
 'category': 'Wild Florida',
 'location': 'Fort Pierce, St. Lucie County',
 'date': '2026-12-19',
 'emoji': '🐒',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top sunny scene on a lush grassy island at a Florida chimpanzee sanctuary ringed by palm trees '
                 'and a blue moat: a big, dignified older chimpanzee sitting on a wooden climbing platform like a king on a throne, one '
                 'hand pressed proudly to his chest, a faint glowing heart-shaped light visible through his fur, other chimps gathered '
                 'around him in awe, in the foreground a fictional veterinarian in green scrubs and a fictional cardiologist in a white '
                 'coat giving each other a high five while holding a tiny capsule-shaped medical device, dramatic golden-hour light, '
                 'cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Roger, a 35-year-old former lab chimpanzee at the Save the Chimps sanctuary in Fort Pierce, is believed to be the first chimp '
          'ever to get a pacemaker, WPBF and CNN reported. A routine checkup found complete heart block, so in August a team of human and '
          'veterinary heart specialists implanted a donated, wire-free Medtronic pacemaker. He was back to his usual self the next day, '
          'and his latest heart reading was normal.',
 'body': ['Florida has seen plenty of firsts. First space launches. First theme parks. First man arrested for whatever that man in '
          'Pinellas did last Tuesday. Now add this one: the first chimpanzee known to walk around with a pacemaker.',
          'His name is Roger. He is 35, he lives at Save the Chimps in Fort Pierce, and according to WPBF and CNN, he is the first chimp '
          'to receive one. He also happens to be the boss of his group, which means the leader of the pack now runs on a battery.',
          '## The checkup that caught it',
          'Roger did not look sick. That is the twist. A routine heart test earlier this year showed his heart rate had slowed way down, '
          'CNN reported, and vets diagnosed complete heart block, a rhythm problem that affects how the heart beats.',
          '"He was showing no clinical signs," Save the Chimps veterinary director Dr. Lisa Lewis told CNN. In other words, without the '
          'routine screening, nobody would have known. Vets said a pacemaker was the only treatment.',
          'Part of the problem with great apes, as Great Ape Heart Project director Dr. Marietta Danforth explained to CNN, is that they '
          'cannot tell anyone how they feel. No chimp has ever walked into urgent care to complain about chest pain.',
          '## The procedure',
          'The surgery happened in August at Sawgrass Veterinary Cardiology, more than 80 miles from the sanctuary, according to CNN. A '
          "team of human and veterinary heart specialists worked on it together, with cardiologists and expertise from the Detroit Zoo's "
          'Great Ape Heart Project.',
          'Medtronic donated the device. It was placed directly inside his heart, in the right ventricle, and it needs no wires. That '
          'detail matters. Traditional pacemaker wires can come loose, WPBF reported, and normal chimp activity is not exactly gentle. '
          'Think less "shuffleboard at The Villages" and more "full-contact jungle gym."',
          '## The recovery',
          'Roger was back to his usual self the day after the procedure, according to both outlets. He spent about a week indoors so the '
          'team could keep an eye on him, with friends nearby and foraging activities to keep him busy.',
          "Then he went home to the good stuff: exploring the sanctuary's island and hanging out with the other chimps. His latest heart "
          'reading was normal, vets said. CNN reported he is now expected to live into his 50s or 60s.',
          '## Why it matters beyond Roger',
          "The vets hope Roger's case could help other chimps with heart "
          'problems down the road, WPBF reported. Roger, a former lab chimp, is now the test case for something good.',
          '## The bottom line',
          'Plenty of Floridians in their golden years have a pacemaker, a favorite chair and strong opinions about who is in charge. Roger '
          'has all three. The only difference is his retirement community has a moat.'],
 'sources': [('WPBF 25 News', 'https://www.wpbf.com/article/florida-chimpanzee-lifesaving-pacemaker/74745314'),
             ('CNN via KSL.com',
              'https://www.ksl.com/article/51652877/for-the-first-time-ever-a-florida-chimp-got-a-lifesaving-pacemaker')],
 'source_name': 'WPBF 25 News',
 'source_url': 'https://www.wpbf.com/article/florida-chimpanzee-lifesaving-pacemaker/74745314'},
{'slug': 'california-man-accused-air-rifle-shooting-down-power-line-inspection-drone-tracy',
 'title': 'California Man Accused of Shooting a Power-Line Inspection Drone Out of the Sky With an Air Rifle',
 'dek': 'The federal charge is "destroying an aircraft," and it carries up to 20 years. The aircraft was a drone checking wires.',
 'category': 'Across America',
 'state': 'California',
 'location': 'Tracy, California',
 'date': '2026-12-19',
 'emoji': '🚁',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top summer afternoon scene on a dusty rural road in California farm country under tall steel '
                 'power line towers: a small white quadcopter drone tumbling out of a bright blue sky trailing a puff of smoke and a few '
                 'broken propeller pieces, below it a fictional sunburned man in a trucker cap and work shirt lowering an air rifle with a '
                 'stunned look, an old pickup truck with its tailgate down beside him, in the distance a fictional utility worker in a '
                 'hard hat and safety vest staring at a remote controller in disbelief, golden dry grass and heat shimmer, cinematic '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A federal grand jury indicted a 50-year-old man accused of using an air rifle to shoot down a utility company drone that was '
          'inspecting power lines in Tracy, California, on Aug. 12, 2025, CBS Sacramento and federal prosecutors said. Prosecutors say he '
          'put the downed drone in his truck, and it was later found abandoned by a road. He faces up to 20 years on the aircraft charge '
          'alone.',
 'body': ['Florida has a long, proud tradition of people taking things into their own hands. This week, California filed a strong entry in '
          'the category. Federal prosecutors say a man in Tracy looked up, saw a drone, and reached for an air rifle.',
          "The drone was not spying on anyone's backyard barbecue. According to the U.S. Attorney's Office for the Eastern District of "
          'California, it was being flown by a utility company employee to inspect power lines.',
          '## What prosecutors say happened',
          'It was Aug. 12, 2025, in Tracy, a city in San Joaquin County, prosecutors said. A worker for a utility that serves Northern and '
          'Central California was using the drone to check power lines.',
          'Prosecutors say a 50-year-old man of no fixed address shot it down with an air rifle. Then, they say, he picked it up and put '
          'it in his truck. The damaged drone was later found abandoned along a roadside, CBS Sacramento reported.',
          'So, to recap the alleged plan: shoot down the flying robot, take the flying robot, then leave the flying robot by the side of '
          'the road. Experts agree that step two and step three were in direct conflict.',
          '## What investigators found',
          'A search of his truck turned up an air rifle, ammunition, a carrying case and related equipment, according to the federal press '
          'release. The FBI led the investigation with help from the Tracy Police Department.',
          '## The charges, and why they sound so big',
          'A federal grand jury indicted him on Thursday, Dec. 17, and prosecutors announced it Friday. He is charged with destroying an '
          'aircraft and with damaging property belonging to an energy facility.',
          'Yes, under federal law a drone counts as an aircraft. The aircraft charge carries up to 20 years in federal prison and a fine '
          'of up to $250,000, prosecutors said. The energy facility charge carries up to five more years and another fine of up to '
          '$250,000. Those are maximums; any actual sentence would be decided by a judge.',
          '## What happens next',
          'The case is being prosecuted by Assistant U.S. Attorney Elliot Wong. Prosecutors did not announce a court date, and CBS '
          'Sacramento reported it was not clear whether he had entered a plea.',
          'The charges are only allegations, and he is presumed innocent unless proven guilty. Down in Florida, where we shoot our space '
          'rockets into the sky on purpose, we are watching with interest.'],
 'sources': [('CBS Sacramento', 'https://www.cbsnews.com/sacramento/news/tracy-drone-shot-down-federal-charges/'),
             ("U.S. Attorney's Office, Eastern District of California",
              'https://www.justice.gov/usao-edca/pr/northern-california-man-indicted-shooting-down-drone-used-inspect-power-lines-tracy')],
 'source_name': 'CBS Sacramento',
 'source_url': 'https://www.cbsnews.com/sacramento/news/tracy-drone-shot-down-federal-charges/'},
{'slug': 'walton-county-scammer-posing-as-deputy-calls-real-deputy',
 'title': "Scammer Posing as a Florida Deputy Calls a Real Deputy. From the Same Sheriff's Office.",
 'dek': 'Two warrants, a blocked number and his home address. The caller had everything except the right phone number.',
 'category': 'Florida Man',
 'location': 'Walton County',
 'date': '2026-12-19',
 'emoji': '📞',
 'color': '#1d4ed8',
 'image_prompt': "Photorealistic, over-the-top scene in a small Florida Panhandle kitchen at dusk: a fictional uniformed sheriff's corporal in a tan "
                 'uniform leaning on the counter, holding a smartphone to his ear with a slow, delighted grin and one raised eyebrow, his patrol hat '
                 'and radio on the counter, a coffee mug beside him, through the window a white-sand beach and pine trees in pink sunset light, in a '
                 'dim inset corner a fictional nervous man in a hoodie in a cluttered room with a headset, sweating and reaching to hang up, '
                 'cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': "Someone pretending to be with the Walton County Sheriff's Office called a man with a blocked number, said he had two warrants for missing "
          "court and knew his home address, WSB-TV reported. The man who answered was a real corporal with the Walton County Sheriff's Office. He "
          "said so, and the caller hung up. The sheriff's office shared the call on Dec. 16 as a warning.",
 'body': ['Every scam call is a gamble. You dial, you threaten, you hope the person on the other end panics. Somewhere in the Florida Panhandle, one '
          'caller rolled the dice and landed on the worst possible number: an actual deputy.',
          "The Walton County Sheriff's Office shared the call on Wednesday, Dec. 16, WSB-TV reported. The caller claimed to be with the Walton "
          "County Sheriff's Office. The man he called works for the Walton County Sheriff's Office. You can see where this is going.",
          '## The pitch',
          "The call came in from a blocked number, according to the report. The caller said he was with the sheriff's office and told the man he had "
          'two warrants out for missing a court appearance.',
          "To make it sound real, the caller knew the man's home address. That is the scary part, and it is a common trick: scammers pull bits of "
          'public information to sound official, then use fear to do the rest.',
          '## The plot twist',
          "The man on the other end calmly explained that he was a corporal with the Walton County Sheriff's Office. Then, WSB-TV reported, he added "
          'a warm little line about how nice it was to hear from a colleague.',
          'The caller hung up quickly. No goodbye. No badge number. No follow-up about those two very serious warrants, which apparently evaporated '
          'the moment a real deputy picked up the phone. Experts agree: that is not how real warrants work.',
          "## What the sheriff's office wants you to know",
          "The sheriff's office used the call as a public service announcement, and the advice is simple. If a caller says they are coming to arrest "
          "you, hang up. Don't confirm any personal information over the phone. And no law enforcement agency takes payment to stop an arrest, the "
          'office said.',
          "Real warrants are not handled by surprise phone calls demanding money. If you are worried, hang up and call your local sheriff's office "
          'yourself, using the number from its official website.',
          '## The law on pretending to be the law',
          'Nobody has been identified or charged in this call. But in Florida, falsely pretending to be a law enforcement officer is a third-degree '
          "felony under state law, punishable by up to five years in prison. Running a phone scam on top of it doesn't help.",
          '## The lesson',
          'Scammers work from long lists of names and numbers. This one found out that some of the names on the list wear a badge to work. Somewhere '
          'out there, a man with a headset is quietly crossing the Florida Panhandle off his call sheet.'],
 'sources': [('WSB-TV',
              'https://www.wsbtv.com/news/trending/man-posing-deputy-florida-panhandle-tries-scam-deputy-same-department/QCA5646LIBF33P2RLFYB6JE7CI/'),
             ('KIRO 7',
              'https://www.kiro7.com/news/trending/man-posing-deputy-florida-panhandle-tries-scam-deputy-same-department/QCA5646LIBF33P2RLFYB6JE7CI/')],
 'source_name': 'WSB-TV',
 'source_url': 'https://www.wsbtv.com/news/trending/man-posing-deputy-florida-panhandle-tries-scam-deputy-same-department/QCA5646LIBF33P2RLFYB6JE7CI/'},
{'slug': 'pompano-beach-man-brags-instagram-343-gas-station-robbery-federal-charges',
 'title': "Florida Man Accused of Robbing a Gas Station for $343, Then Posting That It Was 'So Easy'",
 'dek': 'The take was $343. The federal charges carry a seven-year minimum. The math, investigators say, started on Instagram.',
 'category': 'Florida Man',
 'location': 'Pompano Beach, Broward County',
 'date': '2026-12-19',
 'emoji': '⛽',
 'color': '#dc2626',
 'image_prompt': 'Photorealistic, over-the-top 3 a.m. scene outside a brightly lit South Florida gas station convenience store under orange sodium '
                 'lights and palm trees: a fictional young man in black clothes and black shoes walking away grinning at his phone, the glowing '
                 'screen showing a social media post with fire and laughing emoji icons (no readable text), behind him a stunned fictional clerk '
                 'peering out from behind the counter, and in the shadows across the parking lot a line of FBI agents in tactical vests quietly '
                 'watching him, a lone receipt fluttering on the pavement, cinematic news-photo look, invented fictional people only, no logos, no '
                 'readable text',
 'quick': 'A 21-year-old Broward County man faces federal charges after investigators say he robbed a Pompano Beach Chevron at gunpoint for $343 on '
          'Dec. 5, then bragged on Instagram that it was easy, CBS12 reported. He is charged with Hobbs Act robbery and brandishing a firearm, which '
          'carries a seven-year mandatory minimum. He is being held for the U.S. Marshals Service.',
 'body': ['Some people celebrate a big score with a steak dinner. Investigators say one Pompano Beach man celebrated a $343 score with an Instagram '
          'story. That turned out to be the expensive part.',
          'A 21-year-old Broward County man now faces federal charges in a gas station robbery, CBS12 reported, and prosecutors say his own posts '
          'helped point investigators straight to him.',
          '## The robbery',
          'It happened at about 3:15 a.m. on Dec. 5 at a Chevron in Pompano Beach, according to the report. Investigators say the man walked behind '
          'the counter, pointed a gun at the clerk and ordered the employee to open the register.',
          "He left with $343. In Florida terms, that is roughly a tank of gas, a Pub Sub and a mild case of buyer's remorse.",
          '## The victory lap',
          'Then came the posts. According to CBS12, an Instagram story on his account read "Damn robbing a gas station so easy," decorated with fire '
          'and laughing emojis. Hours later, investigators say, another post bragged about getting in and out like a robbery, this time with blood '
          'drop emojis.',
          "A word to the wise: the internet is forever, and so is the FBI's attention span.",
          '## The search',
          'Investigators say they connected him to the robbery through surveillance footage, social media photos and clothing recovered from his '
          'home. An FBI SWAT team searched the home, CBS12 reported, and agents found black shoes, a bag of short dreadlock hair clippings, two '
          'Glock gun cases, magazines and handgun rounds.',
          "## Why it's a federal case",
          'Robbing a business that sells goods in interstate commerce can be charged under the federal Hobbs Act. He is charged with Hobbs Act '
          'robbery and with brandishing a firearm during a crime of violence.',
          'The stakes are steep. The robbery count carries up to 20 years in federal prison, and the firearm charge carries a mandatory minimum of '
          'seven years, according to CBS12. Federal gun minimums like that are served on top of any other sentence.',
          '## What happens next',
          'He appeared in federal court in Fort Lauderdale this week, TAPinto reported. As of Friday, he was being held at the Broward Main Jail for '
          'the U.S. Marshals Service.',
          'He is presumed innocent until proven guilty. The Instagram story, for the record, expired after 24 hours. The case did not.'],
 'sources': [('CBS12 News',
              'https://cbs12.com/news/crime/florida-man-allegedly-brags-about-343-gas-station-robbery-instagram-federal-charges-tavares-anthony-jones-pompano-beach-chevron-hobbs-act-robbery-fbi-broward-county-florida-news-december-18-2026'),
             ('TAPinto Pompano Beach',
              'https://www.tapinto.net/towns/pompano-beach/sections/police-and-fire/articles/pompano-man-s-instagram-posts-link-him-to-december-gas-station-robbery')],
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/florida-man-allegedly-brags-about-343-gas-station-robbery-instagram-federal-charges-tavares-anthony-jones-pompano-beach-chevron-hobbs-act-robbery-fbi-broward-county-florida-news-december-18-2026'},
{'slug': 'falling-iguana-forecast-georgia-tech-iguana-cast-zip-code',
 'title': 'Florida Now Has an Official-Ish Falling Iguana Forecast. You Can Check It by Zip Code.',
 'dek': 'A Georgia Tech lab built an "iguana-cast" after last winter\'s freeze, when about 5,000 frozen lizards were turned in.',
 'category': 'Wild Florida',
 'location': 'South Florida',
 'date': '2026-12-19',
 'emoji': '🦎',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top chilly winter morning in a South Florida backyard: several big green iguanas stiff and frozen '
                 'mid-fall from a palm tree, one bouncing off a patio umbrella, another lying belly-up on a pool deck, a fictional TV weather '
                 'forecaster in a parka standing on the lawn pointing at a giant weather map shaped like Florida covered in cartoon iguana icons '
                 'with no words, a fictional homeowner in a bathrobe and flip-flops holding a coffee mug and staring up in disbelief, frost on the '
                 'grass, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A Georgia Tech lab led by evolutionary ecologist James Stroud launched AreIguanasFallingInFlorida.com this month, an "iguana-cast" that '
          'predicts where cold-stunned iguanas may drop from trees, statewide and by Zip code, the Palm Beach Post reported. It follows last '
          "winter's long cold snap, when about 5,000 cold-stunned iguanas were dropped off at FWC collection sites.",
 'body': ['Other states get frost warnings. Florida now gets a reptile advisory.',
          'A lab at Georgia Tech has launched an online "iguana-cast" that predicts where the state\'s invasive green iguanas might go stiff and '
          'tumble out of the trees when the temperature drops, the Palm Beach Post reported. It lives at AreIguanasFallingInFlorida.com, which is '
          'the most Florida web address ever registered.',
          '## How it works',
          'The forecast comes from the Stroud Lab, led by evolutionary ecologist James Stroud, and it launched this month. It offers a statewide '
          'prediction of iguana comfort, plus an individual forecast by Zip code, according to the Post.',
          "There is also a slider that sets temperatures around the state relative to Miami. The Post's example: if Miami's low is 56 degrees, "
          "Tampa's average might be 39. Move the slider, and you can see where the lizards would be in trouble. Stroud told the paper there is new "
          'science behind it, too.',
          '## Why iguanas fall',
          "Iguanas can't make their own body heat. When it gets cold enough, they lose muscle control and can drop from their perches, the Post "
          'explained. The old rule of thumb is that trouble starts when temperatures dip much below 45 degrees, which the paper notes is pretty '
          'vague. Hence the forecast.',
          "They usually aren't dead, just stunned. But a long cold spell with cloudy skies can be deadly. Immobilized iguanas also become easy prey, "
          'and some later die from bacterial infections.',
          '## The great freeze of 2026',
          "The tool grew out of last winter. From Jan. 27 to Feb. 9, South Florida's four official National Weather Service gauges averaged in the "
          'upper 50s, about 10 to 11 degrees below normal and the coldest two-week stretch since 2010, the Post reported. Palm Beach International '
          'hit 30 degrees on two straight mornings, the first time since 1989, and Miami International bottomed out at 35 on Feb. 1.',
          'It rained iguanas. About 5,000 cold-stunned lizards were dropped off at collection sites opened by the Florida Fish and Wildlife '
          "Conservation Commission. Stroud's lab, the Post reported, packed a research van and headed south to study the fallout in person.",
          '## Are they getting tougher?',
          "Here's the twist. Stroud's earlier research after a 2020 cold snap found Florida's lizards were tolerating colder temperatures than "
          'before, and the iguanas have already rebounded in South Florida. His lab is studying whether the population is adapting to the cold over '
          'generations.',
          'That matters because iguanas are not just lawn ornaments with attitude. They chew up landscaping, dig into canal banks and levees, foul '
          'equipment and even cause power outages, according to the report.',
          '## Your part',
          'The site also lets the public submit photos of cold-stunned iguanas, so citizen scientists can help the lab track where the lizards drop. '
          "Bundle up, look up, and maybe don't park your convertible under the sea grape this weekend."],
 'sources': [('The Palm Beach Post via Yahoo News',
              'https://www.yahoo.com/news/weather-news/articles/floridas-infamous-falling-iguanas-now-181408679.html'),
             ('The Palm Beach Post via Yahoo News',
              'https://www.yahoo.com/news/science/articles/biologists-develop-falling-iguana-forecast-181357513.html')],
 'source_name': 'The Palm Beach Post',
 'source_url': 'https://www.yahoo.com/news/weather-news/articles/floridas-infamous-falling-iguanas-now-181408679.html'},
{'slug': 'message-in-a-bottle-palm-beach-marine-institute-1989-bahamas',
 'title': 'A Message in a Bottle From a 1989 Palm Beach School Washes Up in the Bahamas',
 'dek': 'A teacher and his students tossed it for a science project on ocean currents. The currents took about 37 years to answer.',
 'category': 'Wild Florida',
 'location': 'Palm Beach County',
 'date': '2026-12-19',
 'emoji': '🍾',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top golden-hour scene on a remote, empty Bahamas beach with turquoise water: a fictional bearded '
                 'beachcomber in a sun hat kneeling in the sand, holding up an old weathered glass bottle with a rolled yellowed paper inside, his '
                 'jaw dropped in amazement, seaweed and driftwood around him, a faded vintage 1980s photo ghosted into the sky of a fictional '
                 'teacher and teenagers on the deck of a small marine research boat tossing a bottle overboard, cinematic news-photo look, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'Musician and beachcomber Clint Buffington found a glass bottle on a remote Bahamas island and opened it on Instagram on Dec. 4, the Tampa '
          'Bay Times reported. Inside was a note from around 1989 from the Palm Beach Marine Institute, an alternative program for teens in trouble '
          'with the law, asking finders to report where it landed for a science project on ocean currents.',
 'body': ['Most mail from 1989 has been lost, recycled or buried in a junk drawer. One letter from Palm Beach County took the scenic route.',
          'A beachcomber found a message in a bottle on a remote island in the Bahamas and traced it back to a Palm Beach school program from around '
          '1989, the Tampa Bay Times reported. That makes its delivery time roughly 37 years. The Postal Service has competition.',
          '## The find',
          'The finder is Clint Buffington, a musician and beachcomber who hunts for exactly this kind of treasure. He opened the glass bottle in an '
          'Instagram reel on Dec. 4, according to the Times. The paper did not name the island, which is probably for the best. Every beachcomber in '
          'Florida would be on a boat by lunchtime.',
          '## What the note said',
          'The note came from a Palm Beach Marine Institute instructor named Pablo Carvallo, the Times reported. It asked whoever found the bottle '
          'to help with a science project on ocean currents by filling out a mailing sticker or letter with the date and location, then tossing the '
          'bottle back into the sea. If the stickers ran out, the finder was asked to return the note.',
          'The note also explained what the institute was: an alternative program for young people ages 14 to 18 who had been in trouble with the '
          'law.',
          '## The school behind the bottle',
          'The Palm Beach Marine Institute let teens work aboard a marine research vessel as an alternative to juvenile detention, according to the '
          'Times. The program grew into Associated Marine Institutes, which became the nonprofit now known as AMIkids.',
          'Buffington dated the bottle to 1989, the paper reported, and connected it to that era through a Palm Beach Post article about Carvallo '
          'winning an Outstanding Teacher of the Year award around that time.',
          '## What happens next',
          'Buffington says he would like to track down the students who sent it and hear how they look back on that time. So far, the Times '
          'reported, none have been found.',
          'One thing is settled. He told the paper he is not throwing this one back. After 37 years at sea, the bottle has earned its retirement, '
          'and like everyone else from Palm Beach County, it ended up somewhere with a beach.'],
 'sources': [('Tampa Bay Times', 'https://www.tampabay.com/news/florida/2026/12/16/message-in-a-bottle-palm-beach-juvenile-offenders/'),
             ('Tampa Bay Times via Yahoo',
              'https://www.yahoo.com/lifestyle/family-relationships/articles/man-finds-florida-school-message-120000756.html')],
 'source_name': 'Tampa Bay Times',
 'source_url': 'https://www.tampabay.com/news/florida/2026/12/16/message-in-a-bottle-palm-beach-juvenile-offenders/'},
{'slug': 'virginia-driver-sideswipes-police-cruiser-during-dwi-arrest-chantilly',
 'title': 'Virginia Man Accused of Sideswiping a Police Cruiser While Officers Were Arresting Another Drunk Driver',
 'dek': 'Officers were busy with one suspected DWI on Route 50. Police say a second one drove right into the middle of it.',
 'category': 'Across America',
 'state': 'Virginia',
 'location': 'Chantilly, Virginia',
 'date': '2026-12-19',
 'emoji': '🚓',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top night scene on a wide suburban Virginia highway lit by flashing red and blue lights: a police cruiser '
                 'pulled over on the shoulder behind a car, two fictional officers mid-leap diving out of the way as a dented sedan sideswipes the '
                 'cruiser with sparks flying, a fictional handcuffed driver beside the first car watching with his mouth open, winter bare trees and '
                 'a strip-mall glow in the background, dashcam-style wide angle, cinematic news-photo look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': 'Fairfax County police say officers were arresting a suspected drunk driver on Route 50 in Chantilly at about 12:25 a.m. Dec. 11 when a '
          'second suspected drunk driver sideswiped their cruiser and kept going, NBC Washington reported. Dashcam video shows the officers jumping '
          'out of the way; nobody was hurt. A 27-year-old man was arrested shortly after on DWI and move-over charges.',
 'body': ['Florida has seen plenty of DUI arrests that go sideways. Virginia just produced one that went sideways literally.',
          'Fairfax County police say officers were in the middle of arresting one suspected drunk driver when a second suspected drunk driver '
          'sideswiped their police cruiser, NBC Washington reported. Talk about bad timing. Also, talk about a very well-lit place to crash.',
          '## The scene',
          'It happened at about 12:25 a.m. on Friday, Dec. 11, on Route 50 in Chantilly, according to the station. The cruiser was pulled over for a '
          'DWI stop, lights flashing, the universal signal for slow down and move over.',
          'Instead, police say, a passing car clipped the cruiser and kept on going. Dashcam video shows the officers jumping out of the way. Nobody '
          'was injured, which is the best news in this story by a mile.',
          '## The arrest',
          'Officers caught up with the driver shortly after, NBC Washington reported. The 27-year-old is charged with DWI, second offense within '
          'five years, and with failing to move over for an emergency vehicle. He is being held without bond.',
          'In Virginia, a second DWI conviction within five years carries mandatory jail time, so this is not a ticket-and-a-lecture situation.',
          '## A pattern on the shoulder',
          'Police said there have been six Move Over law violations involving their scenes in the past 12 months, five involving officers and one '
          'involving a construction worker. One police official summed it up: "The real common theme there is this involves impaired drivers."',
          "Virginia's Move Over law requires drivers to change lanes or slow down when they pass vehicles with hazard lights, flares or other "
          'warning devices. Florida has a similar law, and both states would like you to know that flashing lights are not a suggestion.',
          '## The lesson',
          'If you see a police car on the side of the road with its lights going, someone is already having a bad night. There is no need to make it '
          'two. The driver is presumed innocent until proven guilty. The cruiser is presumed to need some bodywork.'],
 'sources': [('NBC Washington',
              'https://www.nbcwashington.com/news/local/northern-virginia/suspected-dwi-driver-side-swipes-polarresting-a-different-dwi-driver-in-fairfax-county/4197655/')],
 'source_name': 'NBC Washington',
 'source_url': 'https://www.nbcwashington.com/news/local/northern-virginia/suspected-dwi-driver-side-swipes-polarresting-a-different-dwi-driver-in-fairfax-county/4197655/'},
{'slug': 'dearborn-heights-misplaced-decimal-800000-jail-millage',
 'title': 'Michigan City Comes Up an Estimated $800,000 Short Because of One Misplaced Decimal Point',
 'dek': 'Somebody typed 0.09 instead of 0.9. Now some Dearborn Heights homeowners could owe about $70 to $80 each.',
 'category': 'Across America',
 'state': 'Michigan',
 'location': 'Dearborn Heights, Michigan',
 'date': '2026-12-19',
 'emoji': '🧮',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top scene in a drab Michigan city hall office in winter: a giant glowing decimal point the size of a '
                 'basketball rolling off a desk and bouncing across the floor, a fictional clerk at an old computer with hands over her mouth, a '
                 'stack of property tax bills toppling over, a fictional city official in a suit chasing the runaway dot with a butterfly net, snow '
                 'falling outside the window, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Property owners in the Dearborn Heights part of the Crestwood School District were billed about one-tenth of the 2025 Wayne County jail '
          'millage because a clerk typed 0.09 instead of 0.9, the treasurer said, leaving an estimated $800,000 shortfall, WDIV and FOX 2 reported. '
          'Leaders learned of it Dec. 8 when a resident asked about a tax bill. Homeowners could owe about $70 to $80 each.',
 'body': ['In most offices, a typo means an awkward email. In Dearborn Heights, Michigan, officials say one typo means an estimated $800,000.',
          "The city treasurer's office billed property owners in the Dearborn Heights portion of the Crestwood School District at about one-tenth of "
          'the expected rate for the 2025 Wayne County jail millage, WDIV and FOX 2 Detroit reported. The culprit, according to the treasurer: a '
          'single decimal point that wandered off.',
          '## One keystroke',
          'Treasurer Lisa Hicks-Clayton told WDIV the whole thing "came down to a single keystroke." The clerk entered 0.09 instead of 0.9, she '
          'said. FOX 2 reported the affected bills used a rate of 0.0927 mills.',
          "The good news, if you're a homeowner, is that you paid less. The bad news, if you're a homeowner, is that you may be asked to pay the "
          'rest. Residents could owe roughly $70 to $80 each, depending on home value, WDIV reported.',
          '## Who knew what, and when',
          'Mayor Mo Baydoun and City Council learned about it on Dec. 8, when a resident raised questions about a tax bill during public comment, '
          'according to both stations. The mayor called it a serious property tax billing error and said the city cannot afford mistakes this big.',
          'Council Chairman Hassan Saab said the treasurer had known for months, FOX 2 reported, and that her first email blamed Wayne County before '
          'she acknowledged responsibility. Hicks-Clayton told WDIV she is fully accountable and delayed disclosure to gather the facts first. She '
          'also stressed it is uncollected revenue owed to Wayne County, not money that was lost or misused.',
          '## Maybe a sequel',
          'There may be a second chapter. Wayne County told the city the treasurer was notified in April about a possible under-levy on the parks '
          "millage, too, FOX 2 reported, and that one could be bigger. Hicks-Clayton says that issue was already worked through; the mayor's office "
          'is still checking.',
          '## What happens next',
          "The treasurer has proposed spreading the extra charges over three years, subject to Wayne County's recommendations and legal "
          'requirements. The city attorney is bringing in outside finance counsel. Residents, understandably, are asking why they should pay for a '
          "mistake they didn't make.",
          'Florida, for the record, has had its share of municipal blunders. But even we have to admit: losing $800,000 to a dot is impressively '
          'compact.'],
 'sources': [('WDIV ClickOnDetroit',
              'https://www.clickondetroit.com/news/local/2026/12/17/a-misplaced-decimal-cost-dearborn-heights-800000-now-residents-may-be-stuck-with-the-bill/'),
             ('FOX 2 Detroit', 'https://www.fox2detroit.com/news/dearborn-heights-treasurers-tax-millage-typo-causes-800k-shortfall-mayor-says'),
             ('WDIV ClickOnDetroit',
              'https://www.clickondetroit.com/news/local/2026/12/16/dearborn-heights-treasurer-takes-responsibility-for-800k-tax-billing-mistake/')],
 'source_name': 'WDIV ClickOnDetroit',
 'source_url': 'https://www.clickondetroit.com/news/local/2026/12/17/a-misplaced-decimal-cost-dearborn-heights-800000-now-residents-may-be-stuck-with-the-bill/'},
{'slug': 'titusville-man-axe-golf-cart-punched-neighbors-photo-for-hoa',
 'title': "Florida Man Accused of Taking an Axe to a Neighbor's Golf Cart Over Photos for the HOA",
 'dek': 'It started with a near miss on Harmony Lane. Deputies say it ended with about $4,000 in axe cuts and a detour to Miami.',
 'category': 'Florida Man',
 'location': 'Titusville, Brevard County',
 'date': '2026-12-18',
 'emoji': '🪓',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top sunny afternoon scene in a Florida retirement RV and manufactured-home community with palm trees, '
                 'tidy lawns and a small lake: a shiny blue golf cart parked in a driveway with dramatic straight gashes cut into its roof and seat, '
                 'a long-handled axe lying on the pavement beside it, two fictional retired men in polo shirts and visors peeking out from behind a '
                 'screen door with stunned faces, a fictional retiree on the next lawn holding a small dog and a phone up to take a picture, an SUV '
                 'speeding away down the street kicking up leaves, a homeowners association clipboard dropped on the grass, cinematic news-photo '
                 'look, invented fictional people only, no logos, no readable text',
 'quick': 'A 21-year-old Titusville man is accused of punching two older neighbors and hacking at a golf cart with an axe after one of them tried to '
          'photograph his speeding SUV for the homeowners association, WESH reported. Deputies say he then fled to Miami. He was arrested Dec. 16 on '
          'I-95 in Cocoa and faces charges including burglary with assault or battery.',
 'body': ['In most Florida neighborhoods, the most dangerous weapon in an HOA dispute is a strongly worded letter. In one Titusville community, '
          'deputies say somebody brought an axe.',
          'A 21-year-old man is accused of punching two neighbors in their 60s and then taking an axe to a golf cart in The Great Outdoors Hidden '
          "Lakes community, WESH reported. The whole thing, according to the arrest report, began with a man walking his dog and an SUV that didn't "
          'slow down.',
          '## The near miss',
          'On Dec. 6, a 67-year-old man was walking his dog on Harmony Lane when an SUV sped through the intersection and nearly hit him, according '
          'to WESH. He threw his hands up. Then he did the most Florida thing possible: he went home, got his golf cart and went back out to take a '
          'picture of the SUV so he could report it to the homeowners association.',
          'That is when, deputies say, the 21-year-old came out of a driveway and yelled at him not to take pictures. The man drove off in his golf '
          'cart.',
          '## The punches',
          "He made it as far as a neighbor's house. According to the report, the younger man pulled up beside him in the SUV, got out and punched "
          'him in the face four to five times while he was still sitting in the cart. Talk of Titusville reported the punches left redness.',
          "A 65-year-old neighbor stepped in and was punched in the face too, WESH reported. The two men ran inside the neighbor's home. Deputies "
          'say the suspect followed and forced his way in, and the two retirees pushed him back out the door. Score one for the home team.',
          '## The axe',
          'Then, according to the report, he went back to his SUV, came out with an axe and struck multiple spots on a blue 2020 E-Z-GO golf cart. A '
          'deputy noted the cuts were straight and consistent with an axe. Talk of Titusville put the damage at about $4,000.',
          'He was gone before deputies arrived. You can outrun a golf cart. You cannot outrun a golf cart owner with a grievance and a phone.',
          '## The Miami detour',
          "Deputies reached the suspect's father, who said his son wasn't home but acknowledged something had happened in the neighborhood, WESH "
          "reported. The son agreed to meet deputies and didn't show. The next day, according to the report, deputies learned he had gone to Miami.",
          'The trip ended on Dec. 16, when deputies arrested him on northbound I-95 near mile marker 207 in Cocoa, Talk of Titusville reported. He '
          'was booked into the Brevard County Jail.',
          '## What happens next',
          'He faces charges of battery on a person 65 or older, criminal mischief, and burglary with assault or battery, WESH reported. That last '
          'one is the heavyweight: under Florida law, burglary with an assault or battery is a first-degree felony that can carry up to life in '
          'prison. His bond was set at $37,500, and his next court date is Jan. 14.',
          'The SUV photo, meanwhile, never made it to the HOA. Experts agree: the paperwork would have been a lot less work.',
          'He is presumed innocent until proven guilty. The golf cart is presumed totaled until proven otherwise.'],
 'sources': [('WESH 2 News', 'https://www.wesh.com/article/titusville-man-punching-neighbors-attacking-golf-cart-ax/74736490'),
             ('Talk of Titusville',
              'https://talkoftitusville.com/2026/12/18/man-accused-of-punching-two-titusville-neighbors-and-taking-an-axe-to-a-golf-cart/'),
             ('WFTV',
              'https://www.wftv.com/news/local/brevard-man-arrested-after-axe-attack-golf-cart-2-neighbors-punched/TRXAHOONXRCT3CY6FGIZPGF5QE/')],
 'source_name': 'WESH 2 News',
 'source_url': 'https://www.wesh.com/article/titusville-man-punching-neighbors-attacking-golf-cart-ax/74736490'},
{'slug': 'westlake-canal-hyundai-stolen-claim-bonefish-grill-video-insurance-fraud',
 'title': 'Florida Man Said His SUV Was Stolen From a Bonefish Grill. Deputies Say the Video Shows Him Taking It',
 'dek': 'The red Hyundai turned up in a Westlake canal. The surveillance footage turned up the family Ford Explorer following it out of the lot.',
 'category': 'Florida Man',
 'location': 'Westlake, Palm Beach County',
 'date': '2026-12-18',
 'emoji': '🚗',
 'color': '#dc2626',
 'image_prompt': 'Photorealistic, over-the-top night scene at a Palm Beach County canal lined with palm trees and reeds: a shiny red mid-size SUV '
                 "half submerged nose-first in dark green water with bubbles rising, a fictional sheriff's deputy on the bank shining a flashlight "
                 'at it, a curious alligator watching from the water nearby, in the background a restaurant parking lot under orange lights where a '
                 'grainy security camera on a pole points at a blue SUV driving off behind the red one, a fictional insurance adjuster in a rumpled '
                 'suit holding a clipboard and frowning, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A 50-year-old Florida DJ told Palm Beach County deputies his red 2024 Hyundai Santa Fe was stolen overnight from a Bonefish Grill on Lake '
          'Worth Road; the SUV was later found in a Westlake canal. Deputies say surveillance video shows it leaving the lot hours before he '
          "reported it, with his wife's new Ford Explorer following. He was arrested Dec. 16 on insurance fraud and false-information charges tied "
          'to a $27,000 claim.',
 'body': ['Somewhere in Palm Beach County, a red Hyundai is drying out and thinking about what it did. Deputies say it had help getting into that '
          'canal.',
          'A 50-year-old Florida DJ was arrested Dec. 16 after deputies say he reported his SUV stolen, collected on the insurance, and then got '
          'undone by the most reliable witness in any South Florida strip mall: the security camera. CBS12 and Guessing Headlights, which obtained '
          'the probable cause affidavit, reported the case.',
          '## The story he told',
          "According to the affidavit, he told the Palm Beach County Sheriff's Office he left his red 2024 Hyundai Santa Fe overnight in the "
          'Bonefish Grill parking lot on Lake Worth Road after dinner and drinks. He said he locked it, came back around noon, and it was gone. '
          'Nobody else had access, he said, and there were no spare keys floating around.',
          'The SUV was later found submerged in a canal in Westlake. Progressive insured it for $27,000, according to the report, and CBS12 reported '
          'he received $27,000 from the claim.',
          '## The story the cameras told',
          "Detectives pulled video. Footage from Connolly's Sports Bar and Grill showed him and his wife leaving in their blue Ford Explorer, a "
          'vehicle his wife had bought just two days earlier, according to the affidavit.',
          'Then came the Bonefish Grill footage. Deputies say it showed the Explorer pulling into the lot about seven minutes after the couple left '
          "Connolly's, and then the red Santa Fe driving out with the Explorer right behind it. In other words, investigators say, the SUV left the "
          'lot hours before it was ever reported stolen. A getaway convoy. With a fresh new-car smell.',
          '## The story, revised',
          "His account and his wife's account did not line up, according to the report. He then changed his version, saying he had misremembered "
          'which vehicle was which. That is a lot of vehicles to keep track of for one dinner.',
          '## What happens next',
          'He faces charges of felony insurance fraud and giving false information to law enforcement, and a judge found probable cause on Dec. 17. '
          'In Florida, insurance fraud involving $20,000 to $100,000 is a second-degree felony, which can carry up to 15 years in prison.',
          'A quick public service reminder from every insurance adjuster in the state: canals are not a disposal service, and restaurant parking '
          'lots have better cameras than your phone.',
          'He is presumed innocent until proven guilty. The Hyundai is presumed waterlogged.'],
 'sources': [('CBS12 News',
              'https://cbs12.com/news/local/man-accused-making-false-report-27000-insurance-fraud-car-found-in-canal-red-2024-hyundai-santa-fe-reported-vehicle-stolen-filed-insurance-claim-different-accounts-investigation-bonefish-grill-palm-beach-county-sheriffs-office-crime-florida-news'),
             ('Yahoo News / Guessing Headlights', 'https://www.yahoo.com/news/us/articles/florida-man-faces-insurance-fraud-162324960.html')],
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/man-accused-making-false-report-27000-insurance-fraud-car-found-in-canal-red-2024-hyundai-santa-fe-reported-vehicle-stolen-filed-insurance-claim-different-accounts-investigation-bonefish-grill-palm-beach-county-sheriffs-office-crime-florida-news'},
{'slug': 'texas-man-deer-fur-bumper-fake-animal-collision-hit-and-run-wake-county',
 'title': 'Texas Man Accused of Putting Deer Fur on His Truck to Fake a Deer Crash and Hide a Hit-and-Run',
 'dek': 'Troopers say the "deer" was a BMW, the fur was a prop, and the $20,000 insurance claim was the punchline.',
 'category': 'Across America',
 'state': 'North Carolina',
 'location': 'Raleigh, North Carolina',
 'date': '2026-12-18',
 'emoji': '🦌',
 'color': '#78350f',
 'image_prompt': 'Photorealistic, over-the-top roadside scene on a North Carolina highway shoulder at golden hour with tall pine trees: a white '
                 'pickup truck with a dented front bumper covered in obviously glued-on tufts of brown deer fur, a fictional state trooper in a '
                 'campaign hat crouching and holding up a single tuft of fur with tweezers and a skeptical raised eyebrow, a real live deer standing '
                 'at the tree line staring at the scene with an offended look, an evidence bag on the hood, cinematic news-photo look, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'A man from McKinney, Texas, is accused of fleeing a Dec. 7 crash in Wake County, North Carolina, where his pickup T-boned a BMW and a '
          'woman was injured. Troopers say he then reported a deer collision, put deer fur on his bumper and filed a $20,000 insurance claim. He '
          'faces seven charges, including felony hit-and-run and insurance fraud, and is jailed on a $100,000 bond.',
 'body': ['Florida has spent years setting the bar for creative alibis. North Carolina troopers say a Texas man just tried to clear it with a '
          'handful of deer fur.',
          'A man from McKinney, Texas, is accused of covering up a hit-and-run in Wake County by claiming he hit a deer and then putting deer fur on '
          "his pickup's bumper to sell the story, WRAL reported. The North Carolina State Highway Patrol says the deer never existed.",
          '## The crash',
          'Just before 3 p.m. on Dec. 7, a white 2024 Nissan pickup T-boned a black 2011 BMW at Ten Ten Road and Penny Road, according to WRAL. A '
          'woman was injured. The pickup driver left the scene.',
          '## The deer',
          'The next day, troopers got a report of a separate crash: a pickup versus a deer on I-40 near Harrison Avenue, which the driver said had '
          'happened the night before, WRAL reported. Court documents say he later put deer fur on the bumper. Troopers say he also reported the '
          'crash to his insurer as an animal collision and filed a $20,000 claim.',
          'It is a bold strategy. Deer do a lot of damage to trucks in North Carolina, but they rarely leave behind black BMW paint.',
          '## How troopers caught up',
          'The Highway Patrol said troopers used warrants, vehicle examinations, records checks, employment records, statements and photographs to '
          'identify the truck and the driver, according to WRAL. That is a lot of detective work to disprove one deer.',
          '## What happens next',
          'He faces felony charges of hit-and-run, insurance fraud and obstructing justice, plus misdemeanor charges of failure to give information, '
          'filing a false police report, failure to report an accident and reckless driving to endanger, WRAL reported. He is being held at the Wake '
          'County jail on a $100,000 bond, with his next court date set for Jan. 6.',
          'He is presumed innocent until proven guilty. The deer, for the record, has an airtight alibi.'],
 'sources': [('WRAL', 'https://www.wral.com/news/local/texas-man-accused-of-hit-and-run-fake-deer-fur-animal-collision-december-2026/')],
 'source_name': 'WRAL',
 'source_url': 'https://www.wral.com/news/local/texas-man-accused-of-hit-and-run-fake-deer-fur-animal-collision-december-2026/'},
{'slug': 'florida-poly-police-flying-patrol-vehicle-astro-faa-registration',
 'title': "Florida Campus Cops Bought a $148,000 Flying Patrol Vehicle Named After the Jetsons' Dog. The FAA Just Signed Off",
 'dek': 'Astro flies on a joystick, tops out around 63 mph and lasts about 20 minutes a charge. Parking enforcement will never be the same.',
 'category': 'Wild Florida',
 'location': 'Lakeland, Polk County',
 'date': '2026-12-18',
 'emoji': '🚁',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top morning scene above a futuristic white university campus in central Florida with a big domed building '
                 'and palm trees: a small open-frame single-seat electric aircraft with eight spinning propellers, painted in blue and white police '
                 'livery with flashing red and blue lights, hovering about twenty feet above a parking lot, a fictional police officer in a helmet '
                 'and uniform piloting it with a joystick and a calm expression, fictional college students below with backpacks and coffee cups '
                 'staring straight up with jaws dropped, one student dropping a skateboard, a fictional campus parking attendant pointing at the '
                 'sky, a pond with a sunbathing alligator in the corner, bright cinematic news-photo look, invented fictional people only, no logos, '
                 'no readable text',
 'quick': "Florida Polytechnic University's police department in Lakeland says the FAA has issued the registration for Astro, its Jetson ONE "
          'electric single-seat aircraft, a step the department needed before it can fly the machine on duty. The ultralight, named after the '
          "Jetsons' dog, cost $148,000 before taxes and fees, Fox News reported. The department is still finishing safety inspections and pilot "
          'training before it goes into service.',
 'body': ['Somewhere, a guy who parked in a faculty spot at Florida Poly just felt a chill. The campus police now have a ride that does not need the '
          'road.',
          "Florida Polytechnic University's police department says the Federal Aviation Administration issued registration last week for Astro, its "
          'Jetson ONE electric aircraft, WFLA reported Thursday, citing a university news release. That paperwork was the missing piece between a '
          'very cool photo op and an actual patrol vehicle.',
          '## Meet Astro',
          'The Jetson ONE is a single-seat electric vertical takeoff and landing aircraft, the kind you have seen in videos and assumed was a movie '
          'prop. It can carry up to 210 pounds, according to WFLA. Fox News reported it cost the department $148,000 before taxes and fees.',
          "Jetson's published specs give it a top speed of about 63 mph and roughly 20 minutes of flight per charge, according to Fox News and New "
          'Atlas. Eight electric motors spin eight propellers, the pilot steers with a joystick, and New Atlas reported it carries a ballistic '
          'parachute. The department nicknamed it Astro, after the family dog in The Jetsons. Of course it did.',
          '## The paperwork problem',
          'Florida Poly unveiled Astro in October and billed it as a law enforcement first. Then came the catch. Jetson sells the ONE in the U.S. as '
          "an ultralight, which under the FAA's Part 103 rules can be flown for sport or recreation, New Atlas reported. Police callouts are "
          'neither.',
          'So the department needed different approval to fly it as a public aircraft under Part 91 rules, which includes registering the machine, '
          'according to New Atlas and Fox News. In other words, the flying police car spent a couple of months grounded by forms, which is the most '
          'realistic thing about the future so far.',
          '## What it will actually do',
          'Police Chief Aaron Murray called the registration a major step toward safely bringing advanced air mobility into law enforcement, WFLA '
          'reported. The department says it plans to use Astro to keep an eye on campus, reach hard-to-reach spots, help with emergency response and '
          'serve as a research platform for students and faculty. It also wants to work with local agencies in situations where a drone or a '
          'helicopter would be less useful.',
          'Do not expect a daily flyover. Murray told New Atlas the department is "not planning to fly it around campus every day" just for fun. As '
          "of November, he was also the only officer who had finished Jetson's required training, the outlet reported. WFLA said final safety "
          'inspections and pilot training are still underway before Astro goes into active use.',
          '## What happens next',
          'Once the inspections and training wrap up, Lakeland gets a police officer who can rise above I-4 traffic instead of sitting in it. Every '
          'commuter in Polk County will want to know where to sign up.',
          'Until then, Astro waits in the hangar like a good dog. Sit. Stay. Hover.'],
 'sources': [('WFLA', 'https://www.wfla.com/news/polk-county/florida-polys-flying-police-vehicle-gets-faa-approval/'),
             ('Fox News', 'https://www.foxnews.com/tech/florida-police-unveil-148k-flying-patrol-vehicle'),
             ('New Atlas', 'https://newatlas.com/aircraft/florida-poly-police-jetson-one-evtol-faa/')],
 'source_name': 'WFLA',
 'source_url': 'https://www.wfla.com/news/polk-county/florida-polys-flying-police-vehicle-gets-faa-approval/'},
{'slug': 'island-boys-rapper-arrested-twice-three-days-never-had-drivers-license',
 'title': "Florida Man From the 'Island Boys' Arrested Twice in Three Days. Police Say He Has Never Had a Driver's License",
 'dek': 'The crash was in a Land Rover with a temporary tag. The license, according to the arrest report, never existed at all.',
 'category': 'Florida Man',
 'location': 'Miami, Miami-Dade County',
 'date': '2026-12-18',
 'emoji': '🚙',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top afternoon scene at a sunny Miami intersection with palm trees and pastel apartment buildings: a shiny '
                 'white luxury SUV with a paper temporary tag gently bumped against a small sedan, both with minor dents, a fictional young man with '
                 'bleached hair and face tattoos made of simple stars standing beside the SUV holding up an empty wallet with a baffled shrug, a '
                 'fictional Miami police officer writing on a notepad, a crowd of fictional bystanders filming on their phones, a giant glowing '
                 'outline of a missing driver license floating in the air like a ghost, cinematic news-photo look, invented fictional people only, '
                 'no logos, no readable text',
 'quick': 'Alex Venegas, 25, one half of the viral TikTok rap duo Island Boys, was arrested Wednesday afternoon after a two-vehicle crash in Miami, '
          "WSVN reported. The arrest report says he had never been issued a driver's license. It was his second arrest in three days, after a "
          'downtown Miami traffic stop where police said they found suspected cocaine and more than 30 suspected Xanax pills, Local 10 reported.',
 'body': ['In 2021, the Island Boys went viral by announcing who they were. On Wednesday, Miami police learned something else about one of them: he '
          'was never a licensed driver.',
          'Alex Venegas, 25, who performs as Flyysoulja, was taken into custody Wednesday afternoon at the scene of a crash, WSVN reported. NBC 6 '
          'reported it was his second arrest in three days.',
          '## The crash',
          'City of Miami police responded shortly after 4 p.m. to a two-vehicle crash near Southwest Sixth Street and 15th Avenue, according to '
          'WSVN. Investigators said Venegas was driving a white 2019 Land Rover Discovery with a temporary Florida tag and failed to yield to an '
          'eastbound car on Southwest Sixth Street.',
          'Then came the line from the arrest report that turned a fender bender into a headline: "the defendant had never been issued a driver\'s '
          'license," WSVN reported. Not suspended. Not expired. Never issued. He was charged with one count of operating a motor vehicle without a '
          "valid driver's license.",
          '## Round one, earlier in the week',
          'Days earlier, Venegas was arrested after a traffic stop in downtown Miami, Local 10 reported. Police said they found suspected cocaine '
          'and more than 30 suspected Xanax pills in his vehicle and charged him with drug possession.',
          "NBC 6 said video of Wednesday's arrest shared by Only in Dade shows him being taken into custody at the crash scene.",
          '## Who are the Island Boys?',
          'Venegas and his twin brother, Franky Venegas, who performs as Kodiyakredd, became famous on TikTok in 2021 with the freestyle "I\'m an '
          'Island Boy," WSVN reported. The internet has not stopped quoting it since.',
          '## What happens next',
          'Driving without a license is a criminal charge in Florida, not just a ticket, and the drug possession case from earlier in the week is '
          "separate. Both will play out in Miami-Dade court. Nobody was reported hurt in Wednesday's crash.",
          'A quick note for anyone keeping score at home: the Florida DMV does not care how many followers you have. You still have to take the '
          'test.',
          'Venegas is presumed innocent, and like everyone else, he is innocent of everything until proven otherwise. Including, apparently, '
          'parallel parking.'],
 'sources': [('WSVN 7News', 'https://wsvn.com/entertainment/island-boys-rapper-arrested-crash/'),
             ('Local 10',
              'https://www.local10.com/news/local/2026/12/17/traffic-stop-in-downtown-miami-leads-to-arrest-of-island-boys-rapper-on-drug-possession-charges/'),
             ('NBC 6 Miami', 'https://www.nbcmiami.com/news/local/island-boys-rapper-arrested-for-2nd-time-in-3-days-at-scene-of-crash/3901707/')],
 'source_name': 'WSVN 7News',
 'source_url': 'https://wsvn.com/entertainment/island-boys-rapper-arrested-crash/'},
{'slug': 'michigan-wild-turkey-breaks-into-oakland-county-courthouse-no-charges',
 'title': 'Michigan Turkey Smashes Into the Oakland County Courthouse Through the Jury Room Window. The Sheriff Declines to Press Charges',
 'dek': 'It skipped the metal detectors, the line and the public entrance. Released on its own recognizance.',
 'state': 'Michigan',
 'category': 'Across America',
 'location': 'Pontiac, Michigan',
 'date': '2026-12-18',
 'emoji': '🦃',
 'color': '#92400e',
 'image_prompt': 'Photorealistic, over-the-top early evening scene inside a wood-paneled county courthouse jury assembly room with rows of chairs '
                 'and a broken window with glass sparkling on the carpet: a big wild turkey perched proudly on an interior windowsill with its '
                 'feathers puffed out like a defendant who knows his rights, a fictional animal control officer tiptoeing toward it holding a '
                 'blanket open like a matador, two fictional court security deputies in tan uniforms watching with folded arms and barely hidden '
                 'smiles, a gavel and a stack of jury forms on a table, snow visible outside the window, cinematic news-photo lighting, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'A wild turkey crashed through a window into the jury assembly room of the 6th Circuit Court in Pontiac, Michigan, around 5 p.m. on '
          "Wednesday, Dec. 16, according to the Oakland County Sheriff's Office. An animal control officer caught it with a blanket, it had no "
          'visible injuries, and it was released back into the wild. Sheriff Michael Bouchard said no charges will be sought.',
 'body': ['Most people who end up in the jury room at the Oakland County courthouse got a summons in the mail. This one got there by going through '
          'the window.',
          'Around 5 p.m. on Wednesday, Dec. 16, a wild turkey smashed into the 6th Circuit Court in Pontiac, Michigan, entering through a window in '
          "the jury assembly room instead of the public entrance, the Oakland County Times reported, citing the sheriff's office. Florida has its "
          'share of animals wandering into government buildings. Michigan would like everyone to know it can play too.',
          '## The break-in',
          "Sheriff's court security got the alert and found a shattered window, glass across the floor and the suspect standing on an interior "
          "windowsill, according to the Oakland County Times. Photos posted by the sheriff's office and shared by WDIV showed the bird on a "
          'countertop and at a window, looking like it had every right to be there.',
          '## The arrest, sort of',
          "The sheriff's Search and Rescue Team responded along with Oakland County Animal Control. An animal control officer tossed a blanket over "
          'the turkey and carried it outside, the Times reported. An assessment found no visible injuries, and it was released back into the wild.',
          'Maintenance cleaned up the glass and secured the window. The incident was classified as accidental property damage.',
          '## The verdict',
          'Sheriff Michael J. Bouchard showed the defendant some holiday mercy. "In the spirit of the season we will be seeking no charges," he '
          'said, according to the Oakland County Times. The case is closed.',
          "The sheriff's office had the best line on social media, WDIV reported, asking how a turkey breaks into a courthouse and then gets off "
          'with a warning. Experts agree: it helps to be the only witness.',
          '## Timing is everything',
          'The bird has excellent instincts. It is the week before Christmas, Thanksgiving is safely behind it, and it now holds the rare '
          'distinction of walking out of a courthouse a free turkey.',
          "Somewhere in Florida, a gator that once rolled up to a Wendy's drive-thru is asking for the same deal."],
 'sources': [('Oakland County Times',
              'https://oaklandcounty115.com/2026/12/17/turkey-released-without-charges-after-breaking-in-to-oakland-county-courthouse/'),
             ('WDIV ClickOnDetroit', 'https://www.clickondetroit.com/news/local/2026/12/17/wild-turkey-breaks-into-oakland-county-courthouse/')],
 'source_name': 'Oakland County Times',
 'source_url': 'https://oaklandcounty115.com/2026/12/17/turkey-released-without-charges-after-breaking-in-to-oakland-county-courthouse/'},
{'slug': 'miami-beach-cyclist-stops-driverless-tesla-cybercab-on-beachwalk',
 'title': 'Florida Man Stops a Driverless Tesla Cybercab on the Miami Beach Beachwalk With His Bicycle',
 'dek': 'The robotaxi took the scenic route, right down the pedestrian path. A guy on a red road bike said no.',
 'category': 'Florida Man',
 'location': 'Miami Beach, Miami-Dade County',
 'date': '2026-12-17',
 'emoji': '🚲',
 'color': '#0891b2',
 'image_prompt': 'Photorealistic, over-the-top morning scene on a palm-lined oceanfront pedestrian boardwalk path in Miami Beach: a small futuristic '
                 'gold two-seat driverless robotaxi with no driver inside rolling slowly down the paved walkway, stopped nose-to-nose by a fictional '
                 'fit middle-aged man in cycling gear standing heroically with his red road bike planted against its front bumper like a shield, '
                 'fictional joggers, a fictional mother with a stroller and tourists in flip-flops peeking out from behind palm trees and sea grape '
                 'hedges, a fictional police officer on a bicycle pedaling up fast, turquoise ocean and pastel lifeguard tower in the background, '
                 'bright cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A driverless Tesla Cybercab rolled onto the pedestrian-only Beachwalk in Miami Beach from the 15th Street service road on Wednesday '
          'morning, Dec. 16, until a cyclist, Tom Tarasovic, put his bike in front of it and it stopped. Police and a Tesla employee got the car off '
          'the path. Nobody was hurt, and Miami Beach police say they are working with Tesla on geofencing to keep the cars out of pedestrian-only '
          'areas citywide.',
 'body': ['Every Miami Beach tourist eventually wanders somewhere they are not supposed to be. Usually it is a guy in a Speedo walking into a hotel '
          'lobby. On Wednesday, it was a car with nobody in the driver seat.',
          'A driverless Tesla Cybercab turned onto the Beachwalk, the paved oceanfront path that is meant for people on foot and on bikes, just '
          'before 9:15 a.m., WSVN reported. It came in from the 15th Street public access service road near the 1400 block and kept going. The '
          'Beachwalk did not have a lane for it. The Beachwalk does not have lanes at all.',
          '## The stop',
          'Tom Tarasovic was out on his bike when the little two-seater passed him at about 15 mph, he told NBC 6, according to Electrek. He said '
          'people ducked behind trees and the car nearly hit a mother pushing a stroller.',
          'So he did what no software engineer had planned for. He turned around, pedaled past the Cybercab, stopped in front of it and leaned his '
          'bike against its nose. The car stopped. Video aired by ABC News shows the gold Cybercab parked against a hedge, turn signal blinking '
          'politely, a red road bike resting on its hood like a parking boot made by Schwinn.',
          'Experts agree: in a standoff between a robot and a guy who has been riding the Beachwalk for years, bet on the guy.',
          '## Then the humans showed up',
          'Miami Beach police officers and park rangers arrived, along with a Tesla representative, WSVN reported. Officers escorted the car off the '
          'path and the Tesla employee took control of it. NBC 6 reported the employee drove it off the Beachwalk across the sand, which is the most '
          'Florida exit possible for any vehicle.',
          'Nobody was hurt. Police spokesperson Christopher Bess still did not sugarcoat it. "This could\'ve been tragic," he said, according to '
          'Electrek, adding that someone could have been struck. He also said Tesla has been cooperative.',
          '## The fix: invisible fences',
          'In a written statement, the department said it is working with Tesla to set up geofencing restrictions across all pedestrian-only areas '
          'in the city. In plain English, that means digital walls the cars are not allowed to cross. Like a dog collar, but for a car.',
          'That is about all a city can do. Electrek noted that Florida law gives local governments very little say over self-driving cars, so Miami '
          'Beach cannot pull them off its streets. It can only ask Tesla nicely to keep them off the sidewalk. Tesla had not explained why the car '
          'ended up on the path as of Thursday morning, WSVN reported.',
          '## A busy first week in Florida',
          'Tesla expanded its Miami service area to include Miami Beach on Dec. 7 and launched $5 Cybercab rides in Miami on Dec. 10, Electrek '
          'reported. Tesla told WSVN it has more than 400 Robotaxi vehicles across Miami-Dade County.',
          'It has been an eventful debut. A Cybercab and a pickup truck collided downtown on Sunday with no injuries, WSVN said, and on Tuesday '
          'police could not get one to back up on Ocean Drive, according to Electrek. Earlier, as we reported, one sat frozen in a Miami street '
          'because a cat would not move.',
          'Welcome to South Florida, Cybercab. The cats own the streets, the cyclists own the Beachwalk, and the sand, apparently, is a road if a '
          'human is driving.'],
 'sources': [('WSVN 7News', 'https://wsvn.com/news/local/miami-dade/tesla-cybercab-miami-beach-walkway/'),
             ('Electrek', 'https://electrek.co/2026/12/17/tesla-cybercab-miami-beach-beachwalk-cyclist/')],
 'source_name': 'WSVN 7News',
 'source_url': 'https://wsvn.com/news/local/miami-dade/tesla-cybercab-miami-beach-walkway/'},
{'slug': 'key-west-chickens-relocation-holding-facility-workshop-again',
 'title': 'Key West Has Too Many Chickens Again. The Plan: A Chicken Holding Facility and Rides to Mainland Farms',
 'dek': 'Two farms in Punta Gorda and Okeechobee are ready for hundreds of birds. Someone just has to catch them.',
 'category': 'Wild Florida',
 'location': 'Key West, Monroe County',
 'date': '2026-12-17',
 'emoji': '🐓',
 'color': '#ea580c',
 'image_prompt': 'Photorealistic, over-the-top scene on a sunny Key West street lined with pastel conch houses and palm trees: dozens of colorful '
                 'free-roaming roosters and hens swarming the sidewalk and a crosswalk, a few perched on a scooter and a bicycle basket, a fictional '
                 'animal control officer in a khaki uniform holding a big empty wire cage with a hopeful expression while a proud rooster stands on '
                 'top of the cage crowing, a fictional city official in a guayabera shirt holding a clipboard and looking overwhelmed, a small '
                 'livestock trailer waiting at the curb, a curious green iguana watching from a fence, bright cinematic tropical light, news-photo '
                 'look, invented fictional people only, no logos, no readable text',
 'quick': "Key West city commissioners held a workshop on Dec. 14 because the island's chicken population has again become untenable, Keys Weekly "
          'reported. Officials are weighing a temporary chicken holding facility, possibly at Indigenous Park, so ranchers can pick up birds for '
          'farms in Punta Gorda and Okeechobee. The island lost its main chicken relocation program this year after 17 years.',
 'body': ['In most cities, a rooster crowing at 4 a.m. is a neighbor problem. In Key West, it is a municipal agenda item. Again.',
          "The city commission held a workshop on Monday, Dec. 14, to talk population control for two of the island's most famous residents: "
          'chickens and iguanas. Keys Weekly put it plainly. The chicken population has once again become untenable.',
          '## The plan, such as it is',
          'Officials are looking at humanely moving several hundred chickens to private farms on the mainland where they can roam freely, according '
          'to Keys Weekly. The chickens cannot be euthanized, so they are getting a one-way trip up U.S. 1 instead. Think of it as a retirement '
          'community, but with fewer pickleball courts.',
          'Paul Zambrano, owner of Bandit Wildlife Management, told commissioners two private farms, one in Punta Gorda and one in Okeechobee, are '
          'ready to take hundreds of birds, as they have in years past. The catch is the catching. Zambrano said the city will probably still need a '
          'holding facility, where 50 to 100 birds could wait once or twice a month for pickup. Done right, that could move up to 200 chickens off '
          'the island each month.',
          'City Manager Brian Barroso said the city is considering a temporary chicken holding facility, likely at Indigenous Park. An animal '
          'control officer floated the old Kmart building, which would make it the only Kmart in America with a crowd.',
          "Vice Mayor Donie Lee asked if the birds could skip the waiting room and go straight to the farm. Barroso's answer, per Keys Weekly: "
          '"That\'s the question we need answered."',
          '## Why now',
          'For 17 years, the Key West Wildlife Center took in trapped, sick and injured chickens and shipped them to the mainland, roughly 25,000 '
          'birds in all, the Key West Citizen reported in November. That stopped in May after state and federal officials warned that keeping feral '
          'chickens next to wild birds was a disease risk, with avian flu spreading in Lee County. On Oct. 1, the commission voted 7-0 to drop '
          "chicken duty from the center's $7,500-a-month contract.",
          'Since then, the chickens have been doing what chickens do. Commissioner Mark Rossi said in November the population had grown out of '
          'control, the Citizen reported.',
          '## Please stop feeding them',
          'Feeding the chickens is already illegal in Key West. Commissioner Monica Haskell wants signs saying so, and Barroso said staff will work '
          'up a plan for where they go. Commissioner Sarah Compton told the workshop the best population control is controlling the feeding, Keys '
          'Weekly reported.',
          '## And the iguanas',
          'The iguanas get no farm. Florida classifies them as invasive, so they cannot be relocated, and they can be humanely euthanized, an FWC '
          'captain told the workshop. The city already pays for regular removals at the cemetery, Indigenous Park and near the police station, and '
          'Barroso is expected to bring iguana proposals to the January commission meeting.',
          'So the roosters get a ride to the country and the iguanas get a sternly worded meeting. On an island that famously lets chickens cross '
          'the road whenever they want, it turns out the hard part is getting them to cross the Seven Mile Bridge.'],
 'sources': [('Keys Weekly', 'https://keysweekly.com/42/key-west-is-kickin-chicken-out-again/'),
             ('Key West Citizen',
              'https://www.keysnews.com/news/local/walking-on-eggshells-city-of-key-west-looks-for-solution-for-chickens-that-have-grown/article_d52cd9f8-6904-4684-81b0-8eb2c904d1b4.html')],
 'source_name': 'Keys Weekly',
 'source_url': 'https://keysweekly.com/42/key-west-is-kickin-chicken-out-again/'},
{'slug': 'massachusetts-runaway-rodeo-bull-three-days-lassoed-rochester',
 'title': 'Massachusetts Rodeo Bull Escapes, Stays on the Run for Three Days, Gets Lassoed by Its Rodeo-Champ Owner',
 'dek': 'Police tried the rope first. They later admitted five seasons of a cowboy TV show did not qualify them.',
 'state': 'Massachusetts',
 'category': 'Across America',
 'location': 'Rochester, Massachusetts',
 'date': '2026-12-17',
 'emoji': '🐂',
 'color': '#7c2d12',
 'image_prompt': 'Photorealistic, over-the-top night scene at the edge of a frosty New England cranberry bog and pine woods: a huge dark '
                 'two-year-old rodeo bull glaring into flashlight beams, a fictional rugged cowboy in a hat and denim jacket mid-swing with a lasso '
                 'looping toward its horn, several fictional small-town police officers in winter jackets holding tangled ropes and looking '
                 'sheepish, a police drone with a glowing light hovering overhead, an open livestock trailer waiting with its ramp down, a '
                 'bewildered fictional homeowner in a bathrobe on a porch nearby, cinematic cold blue moonlight mixed with red and blue police '
                 'lights, news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A 2-year-old, 1,000-pound rodeo bull escaped from an arena in Middleborough, Massachusetts, on Saturday, Dec. 12, and spent three days '
          'wandering through a cranberry bog and onto railroad tracks in neighboring Rochester, NBC Boston reported. Police found it with a thermal '
          'drone, and its owner, New England Rodeo champ Derrick Costa, lassoed it by the horn and led it into a trailer. Nobody was hurt.',
 'body': ['Florida likes to think it owns the loose-animal beat. But this week, the runaway of the year belongs to Massachusetts, where a bull went '
          'on the lam for three days and the local police learned some things about themselves.',
          'The bull, a 2-year-old weighing more than 1,000 pounds, broke out of an arena in Middleborough on Saturday, according to its owner, '
          'Derrick Costa, a New England Rodeo champ, NBC Boston reported. Nobody, it should be said, was in the arena hoping it would leave.',
          '## The getaway',
          'The next day, the bull was spotted on a Middleborough street. From there, Costa told NBC Boston, it went into a cranberry bog and crossed '
          'into the town of Rochester. Railroad workers later noticed it on the tracks. A bull in a cranberry bog sounds like a Thanksgiving '
          'centerpiece gone wrong, but this one was very much alive and very much not interested in going home.',
          'Middleborough animal control tracked it, and Rochester police joined the hunt at night. Sgt. Connor Ledin flew a drone with thermal '
          'imaging, and officers followed hoofprints into the Connett Woods neighborhood.',
          '## Amateur hour',
          'Officers tried to lasso it themselves, UPI reported. It did not go well. The department later joked on social media that watching five '
          'seasons of a certain cowboy TV drama does not make you a cowboy, and said the suspect had "a serious beef with law enforcement."',
          'Police Chief Michael Assad Jr. told NBC Boston his officers have chased some pretty bad fugitives, but this one weighed 1,000 pounds. He '
          'also pointed out that a loose bull is not a loose dog or cat, which is the kind of public safety message you hope you never need.',
          '## The professional arrives',
          'Then the owner showed up. Costa roped the bull by one horn and walked it into a waiting trailer, NBC Boston reported. Three days of '
          'drones, deputies and bog-stomping, wrapped up with one throw.',
          'Nobody was hurt. One Rochester resident told NBC Boston her dog walk ended with a bull-sized souvenir on her front lawn. Another said he '
          'is used to wildlife around the bogs and trails, but a bull was a surprise.',
          '## The Florida angle',
          'So, Massachusetts: nice work. Next time, call the rodeo champ first. Bring the trailer. Leave the TV show at home.'],
 'sources': [('NBC Boston', 'https://www.nbcboston.com/news/local/runaway-bull-wrangled-in-rochester-days-after-escape-in-middleborough/4065303/'),
             ('UPI via Yahoo News', 'https://www.yahoo.com/news/articles/loose-bull-leads-impromptu-rodeo-150555969.html')],
 'source_name': 'NBC Boston',
 'source_url': 'https://www.nbcboston.com/news/local/runaway-bull-wrangled-in-rochester-days-after-escape-in-middleborough/4065303/'},
{'slug': 'florida-flamingo-state-bird-bill-hb-37-mooney-dethrone-mockingbird-again',
 'title': 'Florida Lawmaker Files Bill to Make the Flamingo the State Bird. Again. The Mockingbird Has Held On Since 1927',
 'dek': 'Fourth straight year, same pink dream. Last time it cleared a committee 6-0, then died quietly in another one.',
 'category': 'Wild Florida',
 'location': 'Tallahassee, Leon County',
 'date': '2026-12-17',
 'emoji': '🦩',
 'color': '#db2777',
 'image_prompt': 'Photorealistic, over-the-top scene inside a grand wood-paneled Florida legislative committee room: a towering bright pink American '
                 'flamingo standing on one leg at the witness table in front of a microphone, looking dignified, while a small gray mockingbird '
                 'perches defiantly on top of a stack of old leather-bound law books at the other end of the table, a tiny blue-gray scrub-jay '
                 'sitting on the shoulder of a fictional lawmaker in a navy suit who is pointing at the flamingo with pride, rows of fictional '
                 'staffers in the gallery holding pink paper fans, palm fronds in tall vases, warm cinematic news-photo lighting, invented fictional '
                 'people only, no logos, no readable text',
 'quick': "State Rep. Jim Mooney (R-Islamorada) has filed HB 37 for the 2027 session to make the American flamingo Florida's state bird and the "
          'Florida scrub-jay the state songbird, replacing the mockingbird, which has held the title since 1927. An identical Senate bill, SB 76, '
          "was filed Dec. 7. Mooney's 2026 version passed a Senate committee 6-0 but died in March without a final vote.",
 'body': ['Florida has a state bird that it shares with four other states, that nobody flies across the country to see, and that does impressions of '
          'car alarms for a living. One lawmaker would like to talk about that.',
          "State Rep. Jim Mooney, a Republican from Islamorada, filed House Bill 37 on Dec. 4, according to the Florida Legislature's bill records. "
          "It would make the American flamingo Florida's official state bird and the Florida scrub-jay the official state songbird, and it says "
          "outright that the flamingo replaces the mockingbird. If you are keeping score at home, this is at least Mooney's fourth swing at it.",
          '## The pitch',
          'Mooney told WUSF the flamingo stands for more than pink feathers. "It\'s not just about a bird," he said, pointing to the bird\'s ties to '
          'the Everglades ecosystem and to restoration work there. The flamingo was once nearly wiped out in Florida, the station reported, so its '
          'return reads like a progress report with legs. Very skinny legs.',
          'He also said he has known nothing but flamingos and palm trees his whole life, which is the most Florida Keys sentence ever spoken under '
          'oath or otherwise.',
          'The scrub-jay piece matters too. WUSF reports it is the only bird species found exclusively in Florida, and Mooney has called it the only '
          'true songbird of the bunch. So the bill gives the flamingo the crown and hands the scrub-jay a consolation trophy that is honestly pretty '
          'nice.',
          '## The incumbent',
          'The mockingbird got the job in 1927, back when the hot new technology was the radio. It is also the state bird of Arkansas, Mississippi, '
          'Tennessee and Texas, according to the Orlando Sentinel. That is a lot of states for one gray bird to represent. Florida has never been '
          'great at sharing.',
          'Dethroning it has been tried for decades. The Sentinel reported a 1998 push to swap in the scrub-jay, a student campaign starting in '
          '1999, a 2021 bill from then-Sen. Jeff Brandes to drop the mockingbird, and several flamingo bills that went nowhere. The mockingbird has '
          'outlasted them all, presumably by mimicking a "no" vote.',
          '## So close last time',
          "Mooney's 2026 attempt got further than most. The Senate version, SB 150, passed the Environment and Natural Resources Committee 6-0 in "
          'November 2025, legislative records show. Then it died in an appropriations subcommittee on March 13, 2026, and the House version died the '
          'same day. Unanimous love, followed by silence. Every Floridian who has dated in Tampa knows the feeling.',
          '## What happens next',
          'An identical Senate bill, SB 76, was filed Dec. 7. Both versions would take effect July 1, 2027, if they pass the session that starts in '
          'March. Being state bird would not give either bird any extra legal protection, the Sentinel noted. It is purely symbolic, which in '
          'Tallahassee can still take four years and counting.',
          'The flamingo, for its part, is already on lottery logos, lawn ornaments and roughly half the souvenirs on Duval Street. It does not need '
          'the title. But it would look great in the official portrait. Standing on one leg, obviously.'],
 'sources': [('WUSF', 'https://wusf.org/politics-issues/2026-12-10/2027-bills-florida-flamingos-prisons-and-tax-breaks'),
             ('Florida Senate: HB 37 (2027)', 'https://flsenate.gov/Session/Bill/2027/37/ByVersion'),
             ('Florida Senate: SB 150 (2026)', 'https://flsenate.gov/Session/Bill/2026/150/ByCategory'),
             ('Orlando Sentinel via Yahoo News', 'https://www.yahoo.com/news/lawmaker-tries-again-dethrone-mockingbird-090000658.html')],
 'source_name': 'WUSF',
 'source_url': 'https://wusf.org/politics-issues/2026-12-10/2027-bills-florida-flamingos-prisons-and-tax-breaks'},
{'slug': 'florida-bear-hunt-opponents-entered-permit-lottery-hold-half-of-193-permits',
 'title': "Florida's Bear Hunt Opponents Say They Won More Than Half the Permits in the Lottery. Their Plan: Don't Use Them",
 'dek': "The tags cost $100 apiece. Opponents say the applications alone put about $800,000 into the state's pocket.",
 'category': 'Wild Florida',
 'location': 'St. Petersburg, Pinellas County',
 'date': '2026-12-17',
 'emoji': '🐻',
 'color': '#78350f',
 'image_prompt': 'Photorealistic, over-the-top scene in a sunny Florida pine forest clearing: a big, calm Florida black bear sitting on a tree stump '
                 'reading a giant oversized paper hunting permit with great interest, while behind it a long line of fictional people in Sierra '
                 'Club-style hiking gear and sun hats proudly hold up matching paper permits and orange tags like winning lottery tickets, one '
                 'fictional man in a full camouflage hunting outfit standing alone off to the side looking baffled with an empty tag, a lottery ball '
                 'machine sitting absurdly in the palmettos, cinematic warm afternoon light, news-photo look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': "Florida's second black bear hunt in two years opened Dec. 6 with 193 lottery permits for state lands. Sierra Club Florida organizer "
          "Michael McGrath says hunt opponents entered the lottery and now hold more than half of those permits, which they don't plan to use; the "
          "state hasn't confirmed the number. FWC reported seven bears killed on state lands on the opening weekend. The season runs through Dec. "
          '27.',
 'body': ["Every lottery has one rule: you can't win if you don't play. Florida's bear hunt opponents read that rule, bought a stack of tickets, and "
          'won. Their prize was the right to go bear hunting. They would like to decline.',
          "Florida's black bear hunt opened Saturday, Dec. 6, with 193 single-use permits handed out by lottery for state lands in four regions, "
          "WUSF reported. Michael McGrath, lead organizer for the Sierra Club's Florida chapter, says people opposed to the hunt applied in large "
          'numbers and now hold more than half of those permits. The plan is simple: keep the tags in a drawer.',
          '## The math',
          'This year, 9,091 people submitted just over 156,000 applications at $5 apiece, according to WUSF. Winners then paid $100 for a Florida '
          'resident permit or $300 for a nonresident one, with no refunds. Each permit is good for one bear in one zone.',
          'McGrath says the effort put about $800,000 into a state fund for black bear conservation. So, to recap, people who do not want bears '
          'hunted paid the state a lot of money for the right to hunt bears, so that they could not hunt bears. In Florida this is called civic '
          'engagement.',
          'State officials have not confirmed the "more than half" figure, FOX 35 reported, and it isn\'t clear how many permit holders are actually '
          'out in the woods. Before the season, WUSF reported opponents were claiming somewhere around 40 to 52 permits, so the count has grown with '
          'the telling.',
          '## Meanwhile, in the woods',
          'Not every permit is sitting in a junk drawer. FWC reported seven bears killed on state lands over the opening weekend of the 23-day '
          'season, with each one checked by agency staff or contractors, FOX 35 said. Six more were taken on private lands, which have their own '
          'separate permits and, this year, allow baiting.',
          'The zones are the eastern Panhandle around Apalachicola, Northeast Florida around Osceola, Central Florida around Ocala, and Southwest '
          'Florida in parts of Lee, Hendry and Collier counties. The South zone alone got 63 permits.',
          '## The fight behind the lottery',
          'Protesters gathered outside FWC\'s office in St. Petersburg on opening day. McGrath argued that a hunt "does nothing to remove the '
          'garbage and attractants" that pull bears into neighborhoods. State Rep. Linda Chaney, a Pinellas Republican, called for banning baiting '
          'and hounding, limiting hunters to one permit each, and barring bows and arrows, WUSF reported.',
          'State wildlife leaders say the hunt is needed to cut down on bear-human conflicts. FWC estimates more than 4,000 black bears statewide, '
          "up from about 300 in the 1970s. Last year's hunt, the first since 2015, took 52 bears from 172 permits. The 2015 hunt took 304 in two "
          'days.',
          '## What happens next',
          'The season on state lands runs through Dec. 27, and FWC will post final numbers after that. Then everyone gets to see who actually went '
          'hunting and who just went shopping. The bears, for the record, did not enter the lottery. Nobody sent them the link.'],
 'sources': [('WUSF',
              'https://www.wusf.org/text/environment/2026-12-06/floridas-black-bear-hunt-begins-as-protesters-claim-theyve-bagged-half-the-permits'),
             ('FOX 35 Orlando', 'https://www.fox35orlando.com/news/floridas-bear-hunt-opens-7-kills-opponents-claim-secured-half-permits'),
             ('WUSF (permits)', 'https://wusf.org/text/environment/2026-11-30/almost-200-permits-have-been-approved-for-floridas-bear-hunt')],
 'source_name': 'WUSF',
 'source_url': 'https://www.wusf.org/text/environment/2026-12-06/floridas-black-bear-hunt-begins-as-protesters-claim-theyve-bagged-half-the-permits'},
{'slug': 'wisconsin-hockey-players-tie-up-intruder-with-hockey-tape-madison',
 'title': 'Wisconsin Hockey Players Find an Intruder in Their House at Midnight and Tie Him Up With Hockey Tape',
 'dek': 'He came in through the sliding glass door. He left in a police car, wrapped like a stick blade.',
 'state': 'Wisconsin',
 'category': 'Across America',
 'location': 'Madison, Wisconsin',
 'date': '2026-12-17',
 'emoji': '🏒',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top late-night scene in a messy college house living room in snowy Madison, Wisconsin: a group of huge '
                 'fictional college hockey players in hoodies, gym shorts and socks standing in a proud semicircle, one holding up a roll of black '
                 'hockey tape like a trophy, while a fictional young man sits on a couch comically mummified from shoulders to ankles in black and '
                 'white hockey tape, an open sliding glass door with snow blowing in, hockey sticks and skate bags piled in the corner, red and blue '
                 'police lights glowing through the window, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': "Madison police say an 18-year-old man walked into a house shared by University of Wisconsin men's hockey players through a sliding glass "
          'door around 12:15 a.m. on Friday, Dec. 11. The players held him down and wrapped him in hockey tape until officers arrived, FOX6 '
          'reported. He was arrested on trespassing, disorderly conduct and bail jumping charges.',
 'body': ['Of all the houses in Madison, Wisconsin, to walk into uninvited at midnight, one full of college hockey players might be the worst. They '
          'are large. They are awake at odd hours. And they own a truly alarming amount of tape.',
          'Police say an 18-year-old man came into the home through a sliding glass door around 12:15 a.m. on Friday, Dec. 11, FOX6 News reported. '
          "The roommates who live there play for the University of Wisconsin men's hockey team. One of them rounded up the others, and they handled "
          'it the way hockey players handle most problems: together, and with tape.',
          '## The wrap job',
          'The players held the man and tied him up with hockey tape until Madison police arrived, according to FOX6. Hockey tape exists to grip '
          'sticks and hold up socks, and it turns out it also holds up 18-year-olds. Nobody tell the equipment manager how much they used.',
          'Wisconsin Athletics said in a statement that the players contacted the authorities and then subdued and detained the man until officers '
          'got there. The department said the players are cooperating with investigators and would not comment further while the case is open.',
          '## The charges',
          'The man was arrested for trespassing, disorderly conduct and bail jumping, police said. That last one suggests he was already supposed to '
          'be on his best behavior, which is a hard look when you are found swaddled on a hockey house floor.',
          'Reports did not say what he was doing inside or whether anyone was hurt. Police did not release his name, and the investigation is '
          'ongoing. He is presumed innocent until a court says otherwise.',
          '## Meanwhile, the hockey',
          'The Badgers lost to Omaha 5-2 later that night, FOX6 noted. Rough game. But the season stats will show at least one clean takedown nobody '
          'will forget. Down here in Florida, we usually settle these things with a pool noodle and a strongly worded HOA letter. Wisconsin just '
          'brings more tape.'],
 'sources': [('FOX6 News Milwaukee', 'https://www.fox6now.com/news/wisconsin-players-hockey-tape-intruder.amp'),
             ('FOX 35 Orlando (FOX6 report)', 'https://www.fox35orlando.com/news/wisconsin-players-hockey-tape-intruder.amp')],
 'source_name': 'FOX6 News Milwaukee',
 'source_url': 'https://www.fox6now.com/news/wisconsin-players-hockey-tape-intruder.amp'},
{'slug': 'california-man-posed-as-sheriffs-captain-to-fight-90-year-old-mothers-parking-ticket',
 'title': "California Man Accused of Posing as a Sheriff's Captain to Fight His 90-Year-Old Mom's Parking Ticket",
 'dek': 'He came back a week later still without a placard. Police found fake badges, a ballistic vest and two pistols, one of them stolen.',
 'state': 'California',
 'category': 'Across America',
 'location': 'Fountain Valley, California',
 'date': '2026-12-17',
 'emoji': '🎫',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top scene at a suburban California police department front counter: a fictional middle-aged man in an '
                 'ill-fitting tactical polo and an obviously oversized shiny badge on a lanyard leaning on the counter and holding up a tiny paper '
                 'parking ticket like evidence in a murder trial, a fictional tiny elderly woman with white hair and big sunglasses peeking over his '
                 'shoulder holding her purse, a fictional civilian clerk behind bulletproof glass raising one skeptical eyebrow, a parking lot with '
                 'a blue disabled parking space visible through the window, bright fluorescent light, news-photo look, invented fictional people '
                 'only, no logos, no readable text',
 'quick': "Orange County prosecutors say a 59-year-old Costa Mesa man showed Fountain Valley police a fake Los Angeles County Sheriff's Department "
          "ID on Nov. 5 while contesting his 90-year-old mother's ticket for parking in a disabled space without a valid placard. He returned Nov. "
          '12, admitted the ID was fake and was arrested; police say his car held fake badges, tactical gear and two 9mm pistols, one reported '
          'stolen. He faces three felonies and six misdemeanors.',
 'body': ['Most people fight a parking ticket with a stern letter and a photo of a faded curb. A Costa Mesa man allegedly went a different route: he '
          "promoted himself to sheriff's captain.",
          'Orange County prosecutors say the 59-year-old walked into the Fountain Valley Police Department on Nov. 5 to contest a citation his '
          '90-year-old mother got for parking in a disabled space without a valid placard. To help make his case, he showed a civilian employee an '
          "ID card with his photo on it identifying him as a captain with the Los Angeles County Sheriff's Department, New Santa Ana reported. He "
          'does not work there.',
          '## The follow-up call',
          'When a police sergeant later contacted him, he repeated the captain claim, according to prosecutors. Prosecutors say he also talked about '
          'an alleged assignment to an eviction task force, and Fountain Valley police are now asking anyone who heard that pitch to call them.',
          'On Nov. 12, he came back to the station. He still did not have a valid placard. He eventually admitted the law enforcement ID was fake, '
          'and he was arrested, MyNewsLA reported. The ticket, meanwhile, remained a ticket.',
          '## What was in the car',
          'Investigators searched his vehicle and found fake badges, tactical equipment, handcuffs, business cards bearing the LASD seal, law '
          "enforcement polo shirts, a green sheriff's ballistic vest, a Taurus 9mm handgun and a Sig Sauer 9mm handgun that had been reported "
          'stolen, according to prosecutors. That is a lot of gear for a disabled parking fine.',
          '## The charges',
          'He faces three felonies: carrying a loaded stolen firearm in public, carrying a concealed firearm in public, and forging a public or '
          'corporate seal. He also faces six misdemeanors, including impersonating a peace officer and exhibiting a badge. The maximum if convicted '
          "on every count is three years and eight months in state prison, the DA's office said.",
          'District Attorney Todd Spitzer said there is "nothing flattering about someone impersonating a law enforcement officer." Bail was set at '
          '$100,000 and he has been released. He is due for arraignment Feb. 10, 2027, and is presumed innocent until proven guilty.',
          '## The lesson',
          "A disabled parking ticket in California is a fine. Pretending to be a sheriff's captain to make it go away is a felony case with a "
          '$100,000 bail. Here in Florida we have plenty of fake cops, but even we usually save the costume for something bigger than a parking '
          'spot. Mom, for the record, was never accused of anything beyond the placard.'],
 'sources': [('New Santa Ana',
              'https://newsantaana.com/costa-mesa-man-allegedly-posed-as-sheriffs-captain-to-fight-his-90-year-old-mothers-parking-ticket'),
             ('MyNewsLA', 'https://mynewsla.com/crime/2026/12/16/costa-mesa-man-accused-of-impersonating-sheriffs-captain/')],
 'source_name': 'New Santa Ana',
 'source_url': 'https://newsantaana.com/costa-mesa-man-allegedly-posed-as-sheriffs-captain-to-fight-his-90-year-old-mothers-parking-ticket'},
{'slug': 'miami-dade-woman-earpiece-cheat-drivers-license-exam-arrested',
 'title': "Florida Woman Accused of Taking Her Driver's License Test With an Earpiece, a Hidden Recorder and a Mobile Router",
 'dek': 'She aced it in 17 minutes. Then the office manager spotted the black cord and a very unusual shirt button.',
 'category': 'Florida Woman',
 'location': 'Northwest Miami-Dade, Miami-Dade County',
 'date': '2026-12-16',
 'emoji': '🎧',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top scene inside a fluorescent-lit Florida government driver license office: a fictional woman seated at '
                 'a testing computer looking innocently at the ceiling while an absurdly obvious tangle of black wires snakes from her ear down into '
                 'her purse, a blinking pocket router and a spare phone peeking out, a giant shiny button on her blouse glinting like a camera lens, '
                 'a fictional office manager in a cardigan leaning over the cubicle wall with narrowed eyes and a magnifying glass, other fictional '
                 'applicants in plastic chairs staring, take-a-number machine in the background, cinematic news-photo look, invented fictional '
                 'people only, no logos, no readable text',
 'quick': "Miami-Dade deputies say a 32-year-old woman used an earpiece and a hidden recording device to cheat on her Florida driver's license exam "
          "at the Miami-Dade Tax Collector's office on NW 27th Avenue on Tuesday, Dec. 15. The office manager grew suspicious after she finished in "
          '17 minutes and spotted a cord and an odd button on her shirt; deputies say they found a recorder, wiring, headphones, a mobile router and '
          'a second phone in her purse. She faces two third-degree felonies and a judge set bond at $5,000.',
 'body': ["Most people prepare for the Florida driver's license test by reading the handbook. Allegedly, one applicant in Miami-Dade prepared by "
          'packing like a spy.',
          "Deputies say a 32-year-old woman walked into the Miami-Dade County Tax Collector's office at 7900 NW 27th Ave. on Tuesday afternoon, Dec. "
          '15, sat down for the knowledge exam and finished it in 17 minutes, missing only three questions, WSVN reported. Impressive. Suspiciously '
          'impressive, according to the people running the room.',
          '## The giveaway',
          'The office manager, who helps run the exams, grew suspicious that the applicant could not read or write English, according to the arrest '
          'report cited by WSVN. When the manager asked her questions in English, she could not answer several of them.',
          'Then the manager noticed an earpiece with a black cord and what the report described as an unusual button on her shirt. That is the thing '
          'about high-tech cheating: it works great right up until somebody looks at your shirt.',
          "The manager called authorities. Miami-Dade Sheriff's Office deputies responded to a report of fraud in progress and detained her as she "
          'left the office.',
          '## What was in the purse',
          'Deputies say they found a black recording device, wiring, headphones, a mobile router and an additional cellphone in her purse, WSVN '
          'reported. That is not a purse. That is a small field office.',
          'After deputies read her rights with help from a translating deputy, she made "several incriminating statements," according to the arrest '
          'report. Reports did not explain who, if anyone, was on the other end of the earpiece.',
          'A deputy described the recording device as a significant effort to mislead examiners, and deputies said the scheme posed a substantial '
          'safety risk to the community. Which is fair. The whole point of the test is to make sure you know what a flashing yellow arrow means '
          'before you meet one on Biscayne Boulevard.',
          '## The charges',
          'She was booked into the Turner Guilford Knight Correctional Center on two third-degree felonies: cheating and unlawful use of a '
          'communications device. At bond court on Wednesday, a judge found probable cause on both counts and set bond at $5,000, or $2,500 per '
          'charge, WSVN reported. Under Florida law, a third-degree felony carries up to five years in prison.',
          '## Not the first time',
          'Miami-Dade Tax Collector Dariel Fernandez praised the Northside office staff and said his office has zero tolerance for fraud. His office '
          'also warned that anyone selling answers, supplying devices or falsifying documents will be pursued, and that driving schools or examiners '
          'caught taking money to pass applicants could lose their testing authority.',
          "It is not the county's first brush with gadget-assisted test taking. In July, the tax collector's office announced three arrests after "
          'investigators said a man used strategically placed cameras and earpieces to help two people through the same knowledge exam outside its '
          'Midway Crossings office.',
          '## What happens next',
          'Her case moves forward in Miami-Dade court. She is presumed innocent until proven guilty.',
          'And the lesson for everyone else in line at the DMV: the earpiece is optional. The handbook is free.'],
 'sources': [('WSVN 7News', 'https://wsvn.com/news/local/florida-woman-cheats-drivers-exam/'),
             ('Miami-Dade County Tax Collector',
              'https://mdctaxcollector.gov/blog/miami-dade-county-tax-collector-dariel-fernandez-reaffirms-zero-tolerance-for-fraud-after-arrest-in-driver-license-exam-case'),
             ('Miami-Dade County Tax Collector (July 2026 case)',
              'https://mdctaxcollector.gov/blog/three-arrested-in-driver-license-exam-cheating-scheme-following-joint-investigation')],
 'source_name': 'WSVN 7News',
 'source_url': 'https://wsvn.com/news/local/florida-woman-cheats-drivers-exam/'},
{'slug': 'florida-kissing-bug-triatoma-ambigua-confirmed-unique-species-uf',
 'title': 'Florida Has Its Very Own Kissing Bug, Scientists Confirm. It Was Hiding in Plain Sight for 115 Years',
 'dek': 'It is smaller, sneakier and eats palmetto bugs. UF researchers say it was mislabeled as its cousin for over a century.',
 'category': 'Wild Florida',
 'location': 'Gainesville, Alachua County',
 'date': '2026-12-16',
 'emoji': '🪲',
 'color': '#9a3412',
 'image_prompt': 'Photorealistic, over-the-top macro nighttime scene inside a Florida living room lit only by a glowing TV: a small dark beetle-like '
                 'insect with bold alternating orange-and-black stripes along the edge of its flat body tiptoeing across a tile floor like a cat '
                 'burglar, casting an enormous dramatic shadow up the wall, a startled palmetto bug fleeing in the foreground, a fictional scientist '
                 'in a lab coat and headlamp peeking around the doorway with a magnifying glass and a specimen jar, a sleeping fictional man on the '
                 'couch in the background with a bag of chips, cinematic movie-still lighting, invented fictional people only, no logos, no readable '
                 'text',
 'quick': 'University of Florida researchers have confirmed that the Florida kissing bug, Triatoma ambigua, is its own species and not a local '
          'version of the eastern bloodsucking conenose it was lumped in with for decades, UF Health reported Dec. 14. Genetic tests and a close '
          'look at 18 body features set it apart: it is smaller, has orange-and-black abdomen markings and close-set eyes. Kissing bugs can carry '
          'the parasite that causes Chagas disease, so the team says knowing exactly which bug is which matters.',
 'body': ['Florida has its own state pie, its own state reptile and its own state everything else. Now, scientists say, it has its own kissing '
          'bug. Nobody asked. Florida got one anyway.',
          'Researchers at the University of Florida have confirmed that the Florida kissing bug, known to science as Triatoma ambigua, is a distinct '
          'species, UF Health announced on Dec. 14. For years it was filed under a much more widespread cousin, Triatoma sanguisuga. Turns out the '
          'cousin was getting the credit for a bug that was quietly doing its own thing in Florida the whole time.',
          '## A 1911 hunch, finally confirmed',
          'The idea is not new. According to UF Health, a Brazilian physician and scientist first described the Florida version back in 1911. It '
          'just never got the respect. Over the decades it was folded back into the bigger species, the scientific equivalent of being called by '
          "your older brother's name at every family reunion.",
          "Dr. Norman Beatty, an associate professor of medicine in UF's infectious diseases division, led the push to settle it. The team used "
          "genetic analysis and found the bugs' genes differed from the original species, with the distinct specimens clustering in Florida. They "
          'also compared 18 physical traits.',
          'The point, Beatty told UF Health, was to prove the Florida bug was a unique species rather than a variation of the original.',
          '## How to tell them apart (from a respectful distance)',
          'According to UF Health, the Florida bug is much smaller than its cousin. The edge of its abdomen has alternating black and orange '
          'markings lined up with its breathing holes. And its eyes sit much closer together. Two of those traits, the abdomen pattern and the space '
          'between the eyes, now anchor a simple identification key.',
          'Its menu is different too. The researchers say it prefers cold-blooded animals like toads, frogs and lizards, while its cousin goes for '
          'birds. The young ones also eat cockroaches, including palmetto bugs. So, yes: Florida finally found a bug that hunts the other bug '
          'everyone hates. Do not get attached.',
          '## The sneaky part',
          'Here is the less charming news. UF Health says the bug tends to slip into homes at night, moves slowly and backs off if it is noticed. '
          'Its bites are largely painless but can leave itchy welts that people find after it is gone. Repeat bites are common.',
          '"They don\'t want you to know that they\'re there," Beatty said.',
          'Kissing bugs are a main carrier of the parasite behind Chagas disease, which can cause heart and digestive problems. According to UF '
          "Health, the disease does not come from the bite itself; the parasite spreads through the bug's droppings. A 2025 study by UF and Texas "
          'A&M researchers, reported by CIDRAP, found that roughly 30% of more than 300 kissing bugs collected in Florida carried the parasite, with '
          'infected bugs turning up in 12 of 23 counties sampled.',
          "That study's authors suggested sealing up entry points in the home and keeping woodpiles away from the house and from where dogs sleep.",
          '## What happens next',
          'Beatty says the work is only at the beginning stages. The team now has its eye on three more possible new species, according to UF '
          'Health.',
          'So the next time something small and stripy strolls across your tile at midnight, do not panic. Do not name it, either. Just know that it '
          'is, officially, a Florida original.'],
 'sources': [('UF Health', 'https://ufhealth.org/news/2026/researchers-confirm-kissing-bug-unique-to-florida'),
             ('CIDRAP (2025 Florida kissing bug study)',
              'https://www.cidrap.umn.edu/chagas-disease/chagas-disease-carrying-kissing-bugs-establish-new-base-florida-homes')],
 'source_name': 'UF Health',
 'source_url': 'https://ufhealth.org/news/2026/researchers-confirm-kissing-bug-unique-to-florida'},
{'slug': 'redland-cattle-company-2000-pounds-beef-stolen-miami-dade',
 'title': "Where's the Beef? Thieves Haul Off 2,000 Pounds of It From a Redland Ranch Business",
 'dek': 'A freezer sensor went off, Mom went to check, and she walked straight into the heist. A $5,000 reward is now on the table.',
 'category': 'Wild Florida',
 'location': 'Redland, Miami-Dade County',
 'date': '2026-12-16',
 'emoji': '🥩',
 'color': '#991b1b',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene at a rural South Florida farm property surrounded by palms and nursery plants: a '
                 'walk-in freezer door flung wide open with cold fog pouring out into the dark, a fictional masked figure in a hoodie staggering '
                 'toward a waiting pickup truck while hugging an absurdly huge stack of frosty butcher-paper-wrapped beef packages piled higher than '
                 'his head, a trail of dropped steaks on the gravel, a fictional older woman in a bathrobe in the background holding a flashlight '
                 'and mid-scream, cattle silhouettes watching from a fence line, cinematic movie-still lighting, invented fictional people only, no '
                 'logos, no readable text',
 'quick': "Thieves stole about 2,000 pounds of beef from a freezer at Redland Cattle Company, a family-run business in Miami-Dade County's Redland "
          "area, on Sunday night, NBC 6 reports. The owner's mother went to check on a sensor alert, ran into the thieves, screamed and ran home. "
          'The family is offering a $5,000 reward; tips go to Miami-Dade Crime Stoppers at 305-471-TIPS.',
 'body': ['Somewhere in South Florida tonight, somebody has a freezer problem. Specifically: they have about a ton of beef and nowhere to put it.',
          'That is roughly the haul thieves walked away with on Sunday night in the Redland, the farm-country corner of Miami-Dade where the mango '
          'groves and plant nurseries live. Not a few steaks. Not a cooler. About 2,000 pounds of beef.',
          '## The heist',
          'The target was Redland Cattle Company, a family business run by Adrian Castellanos and his wife, Ashley, according to NBC 6 South '
          'Florida. The couple runs a cattle ranch in Central Florida and launched the South Florida side of the operation from their home in 2022.',
          'The beef was sitting in a freezer on the property. Castellanos told the station it was a fresh load they had picked up just two days '
          'earlier, on Friday. The thieves, in other words, had excellent timing and presumably a very large vehicle.',
          '## Mom walks in on it',
          "The alarm, so to speak, was a sensor alert. Castellanos's mother went to check on it and bumped right into the thieves, according to the "
          'family. She screamed and ran home, yelling for her son to call the police.',
          'That is the correct response. Experts agree: nobody should arm-wrestle a burglar over brisket.',
          'Deputies arrived after the fact. By then, the family says, the beef was gone. Station coverage also shows a masked suspect caught on '
          'camera.',
          '## How much is a ton of beef?',
          'The family estimates the loss in the tens of thousands of dollars, NBC 6 reported. For perspective, 2,000 pounds is about the weight of a '
          'small car, if that car were made entirely of ribeyes and your Publix butcher had to wave it through the checkout lane.',
          'It is also a lot to move quietly. Beef does not fold. It does not fit in a backpack. Somebody planned this, and somebody now owns a '
          'freezer situation that would make a hurricane-prep shopper weep with envy.',
          "## Not South Florida's first meat caper",
          'Miami-Dade has a strange history with protein heists. In recent years, police have chased trailers full of stolen beef worth hundreds of '
          'thousands of dollars and a six-figure frozen bacon theft. The difference this time is the victim: not a giant distributor, but a family '
          'selling its own cattle from home.',
          '## What happens next',
          'No arrest had been announced as of the latest reports. The family is offering $5,000 for information that leads to one. Anyone with tips '
          'can call Miami-Dade Crime Stoppers at 305-471-TIPS.',
          'So if a neighbor suddenly hosts a backyard cookout for 400 people, with no apparent occasion and a suspiciously large cooler, you know '
          'who to call. The beef has to go somewhere.'],
 'sources': [('NBC 6 South Florida',
              'https://www.nbcmiami.com/news/local/thieves-make-off-with-2000-pounds-of-beef-after-mom-encounters-suspects-in-miami-dade/3901044/'),
             ('NBC 6 South Florida (2023 beef trailer case)',
              'https://www.nbcmiami.com/news/local/miami-man-charged-in-2023-theft-of-trailer-with-200k-worth-of-beef-inside/3702672/')],
 'source_name': 'NBC 6 South Florida',
 'source_url': 'https://www.nbcmiami.com/news/local/thieves-make-off-with-2000-pounds-of-beef-after-mom-encounters-suspects-in-miami-dade/3901044/'},
{'slug': 'marathon-keys-unlicensed-pawn-shop-fishing-rod-sting-cocaine',
 'title': 'A $1,500 Fishing Rod, a $40 Offer and No ID: How a Keys Pawn Sting Turned Into a Cocaine Bust',
 'dek': 'Deputies say the Marathon shop had no pawn license. They also say it had cocaine, mushrooms, edibles and a rifle.',
 'category': 'Florida Man',
 'location': 'Marathon, Monroe County',
 'date': '2026-12-16',
 'emoji': '🎣',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top scene inside a cluttered, sun-faded Florida Keys pawn shop with fishing rods, outboard motor parts, '
                 'conch shells, old guitars and boat cleats crammed on every wall: a fictional undercover detective in a tropical shirt and '
                 "sunglasses sliding a gleaming expensive fishing rod and reel across a glass counter, a fictional older shop owner in a captain's "
                 'hat squinting at it and holding up two fingers with a lowball grin, a ceiling fan spinning, turquoise water visible through the '
                 'front window, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Monroe County deputies say an undercover detective tried to pawn a Shimano rod and reel worth about $1,500 at a Marathon pawn shop with '
          'no ID, and was offered $60 to pawn it or $40 to sell it. A search on Dec. 14 turned up cocaine, marijuana, mushrooms, edibles, oxycodone, '
          'a rifle and about 20 items believed to be illegally pawned; the shop had no pawnbroker license, deputies say. Two men, 68 and 62, were '
          'arrested and are presumed innocent.',
 'body': ['In the Florida Keys, a good fishing rod is close to a religious object. So when a man walks into a pawn shop with a $1,500 rod and reel, '
          'the correct offer is not forty dollars.',
          'Monroe County deputies say that was the offer anyway. And that was only the beginning.',
          '## The setup',
          "The shop is on Overseas Highway in Marathon, according to the Monroe County Sheriff's Office as reported by CBS12 and FOX. Before any "
          'search warrant, an undercover detective walked in and tried to pawn a Shimano rod and reel valued at about $1,500.',
          'Deputies say a 68-year-old man first offered $60 for a 30-day pawn, then $40 to buy the gear outright. The detective said he had no ID. '
          "According to the sheriff's office, the deal went ahead anyway, with no ID collected or recorded.",
          'Florida takes pawn paperwork seriously, because pawn shops are where stolen property tends to surface. Skipping the ID is not a shortcut. '
          'It is the whole crime.',
          '## The license problem',
          'Investigators say the Florida Department of Agriculture and Consumer Services confirmed that neither the man nor the business held an '
          'active pawnbroker license. No business or pawnbroker licenses were on display, either.',
          '## The search',
          "On Monday, Dec. 14, deputies served a warrant. According to the sheriff's office, the field-tested haul included about 2.3 ounces of "
          'cocaine, 4.4 pounds of marijuana, more than 15 ounces of synthetic cannabinoids, marijuana edibles, about 8 ounces of psilocybin '
          'mushrooms, four oxycodone pills and a .22-caliber rifle.',
          'Deputies also found about 20 items they believe were illegally pawned. Their owners have not been identified yet. If you lost a Yeti and '
          'a weed eater in Marathon this year, maybe make a call.',
          '## The charges',
          'The 68-year-old faces cocaine trafficking, drug possession and paraphernalia charges, several counts tied to running a pawn business '
          'without a license and skipping the required ID and paperwork, plus possession of a firearm by a convicted felon and failure to register '
          'as a felon. Deputies say he has prior convictions in Iowa for arson, burglary and larceny.',
          "The sheriff's office says that if he is convicted on everything, he could face 63 years under Florida's sentencing guidelines. CBS12 "
          'headlined it with a nod to Jimmy Buffett: a pirate looks at 63.',
          'A 62-year-old employee was arrested at the scene on warrants tied to earlier sales of cocaine, synthetic opioids and marijuana, plus a '
          'new possession charge.',
          '## What happens next',
          "The sheriff's office says the investigation is ongoing and more charges are expected. Both men are presumed innocent unless proven "
          'guilty.',
          'The moral for the rest of us: in the Keys, never take forty bucks for a $1,500 rod. And if a pawn shop offers you that deal without '
          'asking for ID, that is not a bargain. That is a stakeout.'],
 'sources': [('CBS12 / WPEC',
              'https://cbs12.com/news/crime/marathon-florida-keys-pawn-shop-drug-trafficking-arrests-cocaine-marijuana-gun-jimmy-macs-pawn-shop-monroe-county-sheriff-investigation-2026'),
             ('FOX 35 Orlando',
              'https://www.fox35orlando.com/news/cocaine-mushrooms-rifle-seized-unlicensed-florida-pawn-shop-during-undercover-sting')],
 'source_name': 'CBS12 / WPEC',
 'source_url': 'https://cbs12.com/news/crime/marathon-florida-keys-pawn-shop-drug-trafficking-arrests-cocaine-marijuana-gun-jimmy-macs-pawn-shop-monroe-county-sheriff-investigation-2026'},
{'slug': 'tampa-trucking-company-refused-shipment-78100-marijuana-pre-rolls',
 'title': 'Nobody Wanted This Shipment. It Came Back to Tampa as 78,100 Marijuana Pre-Rolls',
 'dek': 'Five pallets labeled "unknown product" got refused, returned, and sniffed. Deputies put the value at $799,300.',
 'category': 'Wild Florida',
 'location': 'Tampa, Hillsborough County',
 'date': '2026-12-16',
 'emoji': '📦',
 'color': '#166534',
 'image_prompt': 'Photorealistic, over-the-top scene inside a Tampa trucking warehouse with roll-up doors and fluorescent lights: five '
                 'shrink-wrapped pallets of plain brown cardboard boxes with one box torn open and an absurd avalanche of packing peanuts and leafy green plant clippings spilling out '
                 'like a waterfall, fictional warehouse workers in safety vests pinching their noses and '
                 "waving their hands, a fictional sheriff's deputy with a clipboard staring in disbelief, a forklift frozen mid-turn, cinematic "
                 'news-photo lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A Tampa trucking company called deputies on Dec. 10 after five pallets of "unknown product" came back from a refused delivery smelling '
          "strongly of marijuana, the Hillsborough County Sheriff's Office says. With a search warrant, deputies opened 125 boxes and found 78,100 "
          'pre-rolled marijuana cigarettes, about 1,500 pounds, valued at $799,300. No arrests had been announced.',
 'body': ['Every shipping company has a pile of returns nobody wants. A Tampa trucking company just found out its pile could be smelled from the '
          'parking lot.',
          'Hillsborough County deputies say a refused delivery came back to the company as five pallets of "unknown product." It turned out to be '
          'about 1,500 pounds of the most known product in America.',
          '## The return to sender',
          "According to the sheriff's office, as reported by FOX 13, the shipment had been refused at its destination and sent back from a local "
          'address. When it arrived, workers noticed a strong smell of marijuana.',
          'They did what every warehouse manual should say: do not open the mystery boxes, call the deputies. That call came on Dec. 10.',
          '## The paperwork did not help',
          'Deputies say they confirmed the smell and found discrepancies in the shipping paperwork. "Unknown product" on a manifest is the shipping '
          'equivalent of a teenager saying he was "out." Detectives got a search warrant.',
          '## The count',
          'Inside 125 boxes, deputies say, were store-ready pre-rolled marijuana cigarettes. The count: 78,100 of them, weighing roughly 1,500 '
          'pounds and testing positive for high THC content.',
          "The sheriff's office valued the load at $799,300. That is about $10 a joint, or roughly the price of a nice used boat, or in Tampa terms, "
          'one very aggressive Gasparilla weekend.',
          'For context: Florida allows marijuana only through its licensed medical program. Under state law, possessing more than 25 pounds of '
          'cannabis is already trafficking territory. This shipment cleared that line about sixty times over.',
          '## Who ordered it?',
          "That is the question nobody has answered publicly. The sheriff's office has not named a sender or a recipient, and no arrests had been "
          'announced as of the latest reports. The case remains under investigation.',
          'Somewhere out there is a person who placed an order, then refused to sign for it. It is the rare case where turning down a delivery may '
          'have been the smartest move in the whole chain, right up until the boxes boomeranged back to a warehouse full of people with working '
          'noses.',
          '## What happens next',
          "Deputies are asking anyone with information to call the Hillsborough County Sheriff's Office at 813-247-8200.",
          'As for the trucking company, it did everything right. It got a mystery return, smelled a problem and let the professionals sort it out. '
          'Most of us just let the returns pile up in the garage.'],
 'sources': [('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/hillsborough-deputies-marijuana-tampa-shipment')],
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/hillsborough-deputies-marijuana-tampa-shipment'},
{'slug': 'wisconsin-man-pet-alligator-kallie-bathtub-every-winter-vesper',
 'title': 'Wisconsin Man Moves His 8-Foot Pet Alligator Into the Farmhouse Bathtub Every Winter. The Neighbors Come to Watch',
 'dek': 'Kallie is 350 pounds, 26-plus years old and a boy, despite the name. He cost $100 from a classified ad.',
 'state': 'Wisconsin',
 'category': 'Across America',
 'location': 'Vesper, Wisconsin',
 'date': '2026-12-16',
 'emoji': '🛁',
 'color': '#0369a1',
 'image_prompt': 'Photorealistic, over-the-top cozy winter scene inside an old Midwestern farmhouse bathroom with frosted windows and snow falling '
                 'outside on a red barn: a huge eight-foot alligator lounging serenely in a too-small clawfoot bathtub, tail draped over the edge '
                 'onto a braided rug, a rubber duck floating near its snout, a fictional older farmer in a flannel shirt and knit cap kneeling '
                 'beside the tub like a proud dad, a crowd of fictional neighbors in winter coats peeking in through the doorway with mugs of cocoa, '
                 'warm lamplight, cinematic movie-still look, invented fictional people only, no logos, no readable text',
 'quick': 'Every winter, Carl Schunke of Vesper, Wisconsin, moves his roughly 8-foot, 350-pound alligator, Kallie, from an outdoor pond into a '
          'bathtub in his farmhouse, WSAW reports. He bought the gator for $100 from a college student in Marshfield more than 26 years ago, when it '
          'was about a foot long. The annual move now draws dozens of onlookers.',
 'body': ['In Florida, an alligator in the house is an emergency. In central Wisconsin, apparently, it is a party.',
          'Every year when the cold sets in, Carl Schunke of Vesper moves his pet alligator out of the backyard pond and into the farmhouse bathtub. '
          'And every year, more people show up to watch.',
          '## Meet Kallie',
          "The gator is named Kallie, and he is a he, according to WSAW NewsChannel 7. Schunke's daughter, Christina, picked the name, and it stuck "
          'long after everyone figured out the details.',
          'Kallie is now more than 8 feet long and weighs about 350 pounds. That is roughly a Florida golf-course gator, living in a state better '
          'known for cheese curds and ice fishing.',
          '## The $100 classified ad',
          'Schunke has had Kallie for more than 26 years, the station reported. He saw an ad, paid a college student in Marshfield $100, and went '
          'home with a baby alligator about 10 to 12 inches long.',
          "Most impulse buys from the year 2000 are in a landfill by now. Schunke's is in the bathtub, and it is bigger than he is.",
          '## Why the bathtub',
          'Once the daytime and nighttime temperatures both hover around freezing, Kallie moves indoors. Alligators go into brumation in the cold, a '
          'hibernation-like slowdown in which the heart rate can drop to one to three beats per minute, WSAW explained.',
          'That sluggishness, it turns out, is a feature. Kallie gets slower and less energetic before the move, which makes him easier to relocate. '
          'Moving an alligator is still moving an alligator, but at least this one is half asleep.',
          '## The crowd',
          'What started as a family chore has turned into a neighborhood event. Schunke told the station that every year more people come; last year '
          'he invited six or seven people, and it grew from there. A neighbor described him as someone who happily explains everything he knows '
          'about the animal to anyone who asks.',
          'Kallie also has a school connection. Christina first brought him to her "Critter Companion" class at Auburndale High School for show and '
          'tell, and Auburndale students now take field trips to the farm.',
          '## A note from the swamp',
          'Florida would like to point out that we have about 1.3 million alligators and none of them have ever been invited to a bathtub party. '
          'Ours show up uninvited, sit on doormats and wander through Publix parking lots. Wisconsin, somehow, has made it wholesome.',
          'Schunke has no plans to end the tradition. So somewhere in Vesper this winter, a 350-pound reptile is soaking in a farmhouse tub, heart '
          'beating once or twice a minute, waiting for spring. Honestly, same.'],
 'sources': [('WSAW NewsChannel 7', 'https://www.wsaw.com/2026/12/13/see-you-later-alligator/'),
             ('Parade', 'https://parade.com/news/wisconsin-man-moves-his-pet-alligator-into-his-bathtub-every-winter')],
 'source_name': 'WSAW NewsChannel 7',
 'source_url': 'https://www.wsaw.com/2026/12/13/see-you-later-alligator/'},
{'slug': 'illinois-man-12-hours-inside-lake-forest-home-for-sale-burglary',
 'title': "Illinois Man Accused of Spending 12 Hours Inside a Lake Forest House for Sale, Then Driving Off in the Owner's Car",
 'dek': 'Police say he targets listings. A real estate agent noticed the car was gone. License plate cameras did the rest.',
 'state': 'Illinois',
 'category': 'Across America',
 'location': 'Lake Forest, Illinois',
 'date': '2026-12-16',
 'emoji': '🏡',
 'color': '#7c2d12',
 'image_prompt': 'Photorealistic, over-the-top scene inside an elegant staged suburban home that is clearly for sale, with neutral furniture, fresh '
                 'flowers and a stack of glossy brochures on the kitchen island: a fictional man in a borrowed oversized bathrobe lounging on the '
                 'designer sofa with his feet up, eating cereal from a mixing bowl and watching the big TV, a duffel bag stuffed with clothes and a '
                 'laptop by the door, car keys dangling from his finger, a wall clock showing it is morning, a for-sale sign visible on the lawn '
                 'through the window, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'Lake Forest police say a 29-year-old Chicago man broke into a vacant home listed for sale on Aug. 7, stayed about 12 hours, and left in '
          "the owner's 2018 Chevrolet Trax with clothes, electronics, alcohol and a laptop. License plate cameras tracked the car to Wisconsin, "
          'where he was stopped Aug. 11. He has now been indicted on burglary and theft charges and is presumed innocent.',
 'body': ['Open houses are supposed to last a couple of hours on a Sunday. Police in Lake Forest, Illinois, say one visitor stretched his to about '
          'twelve, and did not bother with an appointment.',
          "And when he left, they say, he took the owner's car.",
          '## The empty house',
          'The home on North Western Avenue was listed for sale, and the owner had left town, according to NBC Chicago and the Lake and McHenry '
          "County Scanner. A real estate agent showed the house on Aug. 6 and noticed the owner's Chevrolet sitting in the garage.",
          'Police say a 29-year-old Chicago man arrived around 10:30 p.m. on Aug. 7 and stayed roughly 12 hours.',
          '## What went missing',
          "When the agent returned on Aug. 8, the car was gone. According to court coverage, the haul included the owner's clothing, a toolbox, a "
          "bicycle, alcohol, electronics and a son's HP laptop, all apparently loaded into the owner's black 2018 Chevrolet Trax.",
          'Lake Forest Deputy Police Chief Kevin Zelk told NBC Chicago the man is "known to target homes that are listed for sale." Every real '
          'estate agent in America just double-checked their lockboxes.',
          '## The cameras',
          'License plate reader cameras picked up the stolen SUV after the burglary, first in North Chicago and then in Wisconsin, police said. On '
          "Aug. 11, officers in Jefferson, Wisconsin, stopped him driving it with another state's plate, according to the Scanner. Police say he "
          "handed them a fake Pennsylvania ID in another man's name. The owner's things were in the car.",
          '## A long résumé',
          'Prosecutors say he has six warrants pending in three states and theft cases in seven states over 10 years. He is wanted in connection '
          'with a June burglary in Montgomery County, Maryland, too. One prosecutor called him "a menace basically all across the country."',
          'His defense noted the Lake Forest home was vacant at the time and said several of the other warrants are minor.',
          '## The charges',
          'He served time in Wisconsin after pleading no contest to driving the car without consent, then waived extradition. In Lake County, he was '
          'recently indicted on residential burglary, a Class 1 felony, and theft. A separate case charges him with two counts of identity theft. A '
          'judge ordered him held pending trial, and he is due for arraignment on Dec. 17.',
          'He is presumed innocent unless proven guilty.',
          '## The Florida angle',
          'Florida, a state with more vacation homes than people who remember to check on them, would like to thank Illinois for this public service '
          'announcement. If your house is for sale, the open house should end when the agent leaves. Nobody needs a 12-hour showing.'],
 'sources': [('NBC Chicago',
              'https://www.nbcchicago.com/news/local/illinois-man-wanted-in-several-states-spends-12-hours-inside-home-he-burglarized/4029757/'),
             ('Lake and McHenry County Scanner',
              'https://www.lakemchenryscanner.com/2026/12/13/man-wanted-in-several-states-allegedly-burglarizes-lake-forest-home-spends-12-hours-inside-steals-owners-car-clothes-and-laptop/')],
 'source_name': 'NBC Chicago',
 'source_url': 'https://www.nbcchicago.com/news/local/illinois-man-wanted-in-several-states-spends-12-hours-inside-home-he-burglarized/4029757/'},
{'slug': 'yulee-meth-hidden-inside-taxidermy-bobcat-nassau-traffic-stop',
 'title': 'Deputies Find Meth Hidden Inside a Stuffed Bobcat During a Nassau County Traffic Stop',
 'dek': 'It started with headlights that were off. It ended with a taxidermy wildcat, a hidden handgun and a $65,004 bond.',
 'category': 'Florida Man',
 'location': 'Yulee, Nassau County',
 'date': '2026-12-15',
 'emoji': '🐆',
 'color': '#92400e',
 'image_prompt': 'Photorealistic, over-the-top nighttime roadside scene on a dark two-lane Florida highway lined with pine trees, lit by flashing '
                 "red and blue patrol lights: a fictional sheriff's deputy with a flashlight leaning into the open back door of a pickup truck and "
                 'locking eyes with a snarling, glassy-eyed taxidermy bobcat posed on the back seat, mid-pounce, its belly seam slightly open with a '
                 'small clear plastic bag peeking out, a second fictional deputy behind him doing a double take, moths swirling in the headlight '
                 'beams, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Nassau County deputies say they pulled over a pickup truck on State Road 200 just after 11 p.m. on Dec. 5 because its headlights were '
          'off, then found a bag of methamphetamine hidden inside a stuffed taxidermy bobcat riding in the truck. A handgun was also found behind '
          'the back seat. A 37-year-old Yulee man who was a passenger faces drug and felon-with-a-gun charges and is presumed innocent.',
 'body': ['Florida has seen drugs stashed in a Cookie Monster doll and in a safe somebody insisted was mere collateral. Nassau County would like to '
          'submit a new entry to the museum of bad hiding places: a bobcat.',
          'Not a live one. A stuffed one. Mounted by a taxidermist, frozen forever mid-snarl, and, deputies say, carrying a bag of meth in places no '
          'bobcat was ever meant to carry anything.',
          '## The stop',
          'Shortly after 11 p.m. on Saturday, Dec. 5, a Nassau County deputy pulled over a pickup truck on State Road 200, according to the '
          "sheriff's office as reported by Cox Media Group. The reason was about as ordinary as it gets: the driver didn't have her headlights on.",
          'Then the deputies noticed the passenger in the back. It had fur, fangs and glass eyes.',
          "The bobcat, it turns out, was a taxidermy piece. Body camera video shared by the sheriff's office captures one deputy summing up the mood "
          'on the shoulder of SR 200: "The taxidermy bobcat is kinda tripping me out." A man in the truck reportedly chuckled.',
          '## The search',
          'Deputies got consent to search the truck, according to the reports. Inside the bobcat, they say, was a bag of methamphetamine. Behind the '
          'back seat, they say, was a semiautomatic handgun.',
          'A records check showed the 37-year-old Yulee man riding in the truck had a previous conviction, deputies said, which turned a gun behind '
          'a seat into a much bigger problem. The driver was not identified in the reports.',
          'Sheriff Bill Leeper said deputies have found drugs in a lot of places, but never inside a bobcat, and called it a reminder to pay '
          "attention to the details. The sheriff's office called the whole thing a wild discovery on social media, which is what happens when a "
          'press office gets a bobcat for Christmas.',
          '## The charges',
          'The man was arrested Dec. 6 and charged with possession of a controlled substance and possession of a weapon by a convicted felon. In '
          'Florida, simple meth possession is generally a third-degree felony, punishable by up to five years in prison, and a convicted felon '
          'caught with a firearm faces a second-degree felony, punishable by up to 15 years.',
          'He was booked into the Nassau County Jail and Detention Center with bond set at $65,004, which is a lot of money to put up for a ride '
          'with a bobcat.',
          '## A word for the bobcat',
          'Real bobcats are native to Florida and famously shy. They do not, as a rule, run errands. This one was a victim of circumstance: stuffed '
          'once by a taxidermist, then allegedly stuffed again by somebody with worse intentions.',
          '## What happens next',
          'The case moves through Nassau County court. The man is presumed innocent unless proven guilty.',
          'As for the bobcat, it has no comment. It has had the same expression for years, and frankly, after this week, it has earned it.'],
 'sources': [('WFTV / Cox Media Group',
              'https://www.wftv.com/news/trending/wild-discovery-deputies-discover-meth-hidden-stuffed-bobcat-during-traffic-stop/ABZOM6MGTBCKTF7DOWJ2D2EOYI/'),
             ('WWSB ABC7 Sarasota', 'https://www.mysuncoast.com/2026/12/15/wild-discovery-florida-deputies-find-meth-hidden-inside-stuffed-bobcat/')],
 'source_name': 'WFTV / Cox Media Group',
 'source_url': 'https://www.wftv.com/news/trending/wild-discovery-deputies-discover-meth-hidden-stuffed-bobcat-during-traffic-stop/ABZOM6MGTBCKTF7DOWJ2D2EOYI/'},
{'slug': 'orange-county-78-year-old-lawyer-jailed-since-march-hoa-fight-wont-name-clients',
 'title': "A 78-Year-Old Lawyer Has Been in Jail Since March Over an HOA Lawsuit. He Still Won't Name Two Neighbors",
 'dek': 'The fines are $500 a day and past $140,000. The HOA says he holds the keys. He says it is about client confidentiality.',
 'category': 'Florida Man',
 'location': 'Orlando, Orange County',
 'date': '2026-12-15',
 'emoji': '⚖️',
 'color': '#334155',
 'image_prompt': 'Photorealistic, over-the-top scene: a fictional silver-haired older man in an orange jail jumpsuit sitting calmly on a narrow jail '
                 'cot with his arms folded and chin raised in stubborn defiance, a giant old-fashioned brass key hanging on a hook just outside the '
                 'cell bars within easy reach, through a window behind him a perfectly manicured Florida HOA subdivision with identical beige '
                 'houses, palm trees and a lake with a fountain, a towering stack of paper legal files beside the cot, cinematic dramatic lighting '
                 'like a courtroom movie still, invented fictional person only, no logos, no readable text',
 'quick': 'A 78-year-old attorney has been held in the Orange County jail since March 4 for civil contempt in a lawsuit against the North Shore at '
          'Lake Hart Homeowners Association, News 6 reports. A judge ordered him to reveal the real names of two neighbors who sued under the '
          'pseudonyms Jane and Joe Doe; he refuses, citing client confidentiality, and his $500-a-day fines now top $140,000. A new judge just '
          'denied a request to end the contempt order.',
 'body': ['Every Florida HOA fight eventually becomes about something bigger than the original complaint. Usually it is a mailbox color or a boat in '
          'the driveway. This one has become about a 78-year-old lawyer, a jail cell and two people known only as Jane and Joe Doe.',
          'And nine months in, nobody is blinking.',
          '## How it started',
          'The lawyer and his wife own a home in North Shore at Lake Hart, a community in southeast Orange County, according to WKMG News 6. In 2020 '
          'he represented three neighbors in a lawsuit accusing the homeowners association of mismanagement. One plaintiff sued under her own name. '
          'The other two sued as Jane Doe and Joe Doe.',
          'In 2023 a judge dismissed the sixth amended version of the complaint, calling it incoherent, News 6 reported. Six versions. That is more '
          'drafts than most HOAs give a fence permit.',
          'After the dismissal, the HOA went after its legal costs. It says it has spent more than $500,000 defending the case, and it says it needs '
          'the real names of the two Does in order to try to collect.',
          '## The contempt',
          'Circuit Judge John Jordan ordered the lawyer to identify Jane and Joe Doe. He repeatedly refused, News 6 reported. In February the judge '
          'found him in civil contempt; the lawyer missed that hearing because he was on a cruise.',
          "He has been jailed since March 4. Under the order, he can walk out any time he hands over the two plaintiffs' names, addresses and phone "
          'numbers. Until then, a $500 daily fine keeps running. It has now passed $140,000, and paying it is not required for release.',
          "## Why he won't budge",
          'The lawyer argues that naming the two would break a Florida Bar rule that protects confidential client information. An appeals court '
          'denied his habeas corpus petition, according to News 6.',
          'Earlier this month his attorney asked the court to toss the contempt order, arguing that more jail time was not going to change his mind '
          'and that the growing fines had become punishment rather than pressure. Judge Kevin Weiss, who took over the case after Judge Jordan '
          'recused himself, denied the motion. The order says the jailing and fines end when he complies.',
          'The HOA\'s attorney, Todd Hoepker, told News 6 the lawyer "has the keys to his jail cell." His wife told the station she worries about '
          'his health; he has had COVID and repeated respiratory infections behind bars.',
          '## What happens next',
          "Nothing is scheduled that would end the standoff. Civil contempt is not a criminal conviction; it is a judge's tool to force someone to "
          'follow an order, which is why the cell door is technically unlocked from his side.',
          'Somewhere in southeast Orange County, Jane and Joe Doe are still Jane and Joe Doe. And a dispute over how a neighborhood was run has '
          'turned into a nine-month jail stay for the guy who filed the lawsuit.'],
 'sources': [('WKMG News 6',
              'https://www.clickorlando.com/news/local/2026/12/14/he-has-the-keys-to-his-jail-cell-78-year-old-jailed-over-hoa-fight-wont-budge/'),
             ('ABA Journal',
              'https://www.abajournal.com/news/article/florida-attorney-remains-jailed-for-refusing-to-disclose-anonymous-plaintiffs-in-hoa-lawsuit')],
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/14/he-has-the-keys-to-his-jail-cell-78-year-old-jailed-over-hoa-fight-wont-budge/'},
{'slug': 'speakerphone-bandit-middletown-rhode-island-honda-dealership-three-cars',
 'title': 'Massachusetts Man Accused of Breaking Into a Honda Dealership While Narrating It on Speakerphone',
 'dek': 'He wore a tie, opened a drink and told someone on the phone he was "trying to upgrade the truck." Three Hondas left the lot.',
 'state': 'Rhode Island',
 'category': 'Across America',
 'location': 'Middletown, Rhode Island',
 'date': '2026-12-15',
 'emoji': '📱',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top nighttime security-camera-style scene inside a car dealership service bay: a fictional man in a black '
                 'knit cap, long overcoat, dress shirt and necktie casually sipping a canned drink while chatting on a glowing phone held on '
                 'speaker, strolling past shiny new sedans and SUVs with a shattered window glinting on the floor, harsh fluorescent and blue '
                 'security lighting, grainy surveillance look with dramatic cinematic exaggeration, invented fictional person only, no logos, no '
                 'brand badges on cars, no readable text, no timestamp text',
 'quick': 'Saccucci Honda in Middletown, Rhode Island, says a man in a cap, overcoat and tie broke into its service area overnight Dec. 11-12, '
          'opened a drink and chatted on speakerphone on camera, saying he was trying to "upgrade the truck." A Honda Accord, CR-V and Pilot were '
          'taken. North Providence police arrested a 32-year-old Fall River, Massachusetts, man that Saturday night after a plate reader flagged the '
          'stolen Accord; he is presumed innocent.',
 'body': ['Most car thieves try to be quiet. They wear dark clothes, keep their heads down and definitely do not provide live commentary.',
          'Then there is the man Rhode Island now calls the "Speakerphone Bandit," who, according to surveillance video, dressed for a job '
          'interview, cracked open a drink and narrated his own alleged break-in to someone on the phone.',
          '## The break-in',
          'Saccucci Honda, a family-owned dealership on West Main Road in Middletown, posted the footage after three vehicles disappeared overnight '
          'Friday into Saturday, Dec. 11 to 12, according to Newport Buzz.',
          'The video shows a man in a black knit cap, an overcoat, a dress shirt and a tie checking car doors, then smashing a window to get in. '
          'Once inside, he opened a drink and chatted on his phone. At one point he says he will put the caller on speaker and slip the phone in his '
          'pocket. At another, he announces: "I\'m literally breaking into a dealership, trying to upgrade the truck."',
          'Around 3:45 a.m. Saturday, cameras caught three people crouching in the service area. A Honda Accord, a CR-V and a Pilot were gone.',
          '## Putting out the call',
          'The dealership shared the video on Facebook with a line that deserves an award: he put the call on speaker, so now they were putting the '
          'call out to Rhode Island. Footage went to Middletown police.',
          '## The arrest',
          'It did not take long. Saturday night, North Providence police stopped a 32-year-old Fall River, Massachusetts, man after an automated '
          'license plate reader flagged the stolen Accord, Newport Buzz reported. Police say he had returned to the dealership early Saturday with '
          'two other people.',
          'He faces two counts of breaking and entering with felonious intent, larceny over $10,000, possession of a stolen vehicle and felony '
          'conspiracy. According to Newport Buzz, he was sentenced in Massachusetts in 2021 after pleading guilty to a spree involving eight stolen '
          'vehicles, and prosecutors there documented similar convictions in six states.',
          '## What happens next',
          'He was expected to be arraigned Tuesday. Police are still asking for tips on the other two people and the remaining vehicles. He is '
          'presumed innocent unless proven guilty.',
          'Florida would like to note, respectfully, that even our most chaotic suspects usually hang up the phone first. Usually.'],
 'sources': [('Newport Buzz', 'https://thenewportbuzz.com/speakerphone-bandit-middletown-honda-dealership-cars-stolen/78229'),
             ('Newport Buzz (arrest)', 'https://thenewportbuzz.com/speakerphone-bandit-busted-alexander-amaral-car-theft/78233'),
             ('Yahoo News', 'https://www.yahoo.com/news/articles/honda-dealership-hunts-speakerphone-bandit-171042412.html')],
 'source_name': 'Newport Buzz',
 'source_url': 'https://thenewportbuzz.com/speakerphone-bandit-middletown-honda-dealership-cars-stolen/78229'},
{'slug': 'pinellas-park-man-gta-vi-truck-burglary-tired-of-being-poor',
 'title': "Florida Man Tells Police He Broke Into a Truck to Reenact GTA VI Because He Was 'Tired of Being Poor'",
 'dek': 'He also thought the officers chasing him were part of the game. Then came the Taser, and a question: "Am I having a bad dream?"',
 'category': 'Florida Man',
 'location': 'Pinellas Park, Pinellas County',
 'date': '2026-12-15',
 'emoji': '🎮',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top midnight scene on a quiet Pinellas Park residential street lit by orange streetlights and the '
                 'neon-pink and teal glow of a giant imaginary video-game sunset sky: a fictional sweaty young man in a tank top and flip-flops '
                 'halfway inside the driver door of an old dented white pickup truck, frozen mid-step, while a fictional homeowner in a bathrobe and '
                 'slippers storms down the driveway pointing at him, and two fictional police officers with flashlights sprint around the corner, '
                 'palm trees silhouetted against the glowing sky, cinematic movie-still look like a video game loading screen come to life, invented '
                 'fictional people only, no logos, no readable text, no on-screen game graphics',
 'quick': 'Pinellas Park police say a 29-year-old man was caught trying to break into a parked 2004 Chevy pickup around midnight on Sunday, Dec. 6, '
          'elbowed the owner who chased him down, ran, and was stopped with a Taser. At the hospital, police say, he explained he had been playing '
          'Grand Theft Auto, was "tired of being poor" and wanted to reenact the game in real life. He is charged with burglary of a conveyance, '
          'battery and resisting an officer, and is presumed innocent.',
 'body': ['Every Florida gamer has had the thought. The new Grand Theft Auto is set in a sunburned, swampy, neon version of our state. The cops are '
          'cartoonish. The consequences reset when you reload. What if you just... went outside?',
          'One Pinellas Park man allegedly tried it, and discovered that real life has no respawn button, no cheat codes and a very angry truck '
          'owner in the driveway.',
          '## The mission',
          "Around 12:07 a.m. on Sunday, Dec. 6, Pinellas Park police say a 29-year-old man was found in the driver's side door frame of a 2004 "
          "Chevrolet 2500 pickup parked in front of its owner's home on the 5400 block of 100th Avenue North. According to arrest affidavits "
          'reported by IONTB, he was trying to burglarize it.',
          'The owner did what any Floridian does when somebody messes with his truck. He went after him, caught up a few houses away and tried to '
          'hold him. Police say the man elbowed the owner in the cheek and lower lip area. No injuries were reported, which in this situation counts '
          'as a win for everyone involved.',
          'Then he ran. Officers chased him down and used a Taser to take him into custody. In the game, that is when you hit "retry." In Pinellas '
          'Park, it is when you go to the hospital for a medical check.',
          '## The confession',
          'At Northside Hospital, after he was read his rights, police say the man explained himself. He had been playing GTA, robbing banks and '
          'stealing vehicles, he reportedly said. He told officers he was tired of being poor and wanted to reenact the game in real life.',
          'He also said that because he had been drinking, he was not sure whether he was playing the game or living it, and that when officers '
          'chased him, he thought he was still inside it. At one point, police say, he asked a question that deserves to be printed on a T-shirt: '
          '"Am I having a bad dream?"',
          'Police documented that he had little or no memory of what happened and listed alcohol as a suspected factor. Experts agree: a 2004 Chevy '
          "is not the kind of loot that changes anyone's tax bracket, in the game or out of it.",
          '## The charges',
          'He faces burglary of an unoccupied conveyance, a third-degree felony in Florida, plus simple battery and resisting an officer without '
          'violence, both first-degree misdemeanors. A third-degree felony in Florida can carry up to five years in prison. Hits 96 / WDOD reported '
          'he posted a $16,000 bond and pleaded not guilty.',
          '## Not the first',
          'Florida has a long and proud tradition of people treating the state like an open-world game. Last month, a Virginia man allegedly told a '
          "victim he was the new game's main character after a break-in, and a pair of Miami pigs named after its stars got a holiday pardon. The "
          'game is fiction. The Pinellas County jail is not.',
          '## What happens next',
          'The case moves through Pinellas County court. He is presumed innocent unless proven guilty.',
          'And for everyone else who just bought the game: enjoy it. On the couch. Where the truck you steal is made of pixels and the only bond you '
          'post is with your controller.'],
 'sources': [('IONTB', 'https://iontb.com/pinellas-park-man-accused-of-vehicle-burglary-told-police-he-thought-he-was-playing-grand-theft-auto/'),
             ('Hits 96 / WDOD-FM', 'https://www.hits96.com/florida-man-arrested-after-trying-to-live-out-gta-vi-in-real-life/')],
 'source_name': 'IONTB',
 'source_url': 'https://iontb.com/pinellas-park-man-accused-of-vehicle-burglary-told-police-he-thought-he-was-playing-grand-theft-auto/'},
{'slug': 'loose-sailboat-hits-power-line-seven-mile-bridge-blacks-out-florida-keys',
 'title': 'One Loose Sailboat Snags a Power Line at the Seven Mile Bridge and Blacks Out the Entire Florida Keys',
 'dek': 'All 30,000 Keys Energy customers, Marathon to Key West, went dark at lunchtime. Crews had to cut the mast off to set the boat free.',
 'category': 'Wild Florida',
 'location': 'Marathon, Monroe County',
 'date': '2026-12-15',
 'emoji': '⛵',
 'color': '#0369a1',
 'image_prompt': 'Photorealistic, over-the-top midday scene in the turquoise water beside a long low concrete Florida Keys bridge: a white sailboat '
                 'tipped at a dramatic angle with its tall aluminum mast tangled in sagging high-voltage power lines strung between tall concrete '
                 'poles, sparks flying, choppy current pushing the hull against the bridge pilings, a sheriff marine patrol boat and an orange '
                 'utility work boat circling, fictional lineworkers in hard hats on a bucket truck on the bridge, pelicans watching from a piling, '
                 'dark windy clouds over bright blue water, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Around 12:15 p.m. on Monday, Dec. 14, a sailboat broke loose near the Seven Mile Bridge south of Marathon and its mast hit the main '
          'transmission line feeding the Lower Keys, knocking out power to all 30,000 Keys Energy Services customers. Generators brought hospitals, '
          'businesses and the airport back first, and crews cut the mast and towed the boat away around 3 p.m., when the line was re-energized. No '
          'injuries were reported.',
 'body': ['Hurricanes knock out power in the Keys. So do lightning, transformers and the occasional iguana. On Monday, it was a sailboat.',
          'One boat. One mast. Thirty thousand customers, from Marathon all the way to Key West, suddenly eating lunch in the dark.',
          '## What happened',
          'Around 12:15 p.m. on Monday, Dec. 14, a sailboat broke loose near the Seven Mile Bridge, which runs between Marathon and Little Duck Key, '
          'the Miami Herald reported. Strong currents moved it, and its mast struck the transmission line in the water. Keys Energy Services put the '
          "strike at about 12:11 p.m. on the tie line south of Marathon, according to an update shared by the Monroe County Sheriff's Office and "
          'reported by CBS12.',
          "The fault took out power to every one of the utility's roughly 30,000 customers. The boat ended up lodged under the bridge, wedged in "
          "place by the current, like the world's most expensive bookmark.",
          '## The fix',
          'Keys Energy started local generators around 1 p.m. and brought power back to hospitals, businesses and the airports over the next hour '
          'and a half, according to the Herald. Most of Key West and parts of Stock Island ran on that local generation for the afternoon, WLRN '
          'reported.',
          "Meanwhile, out on the water, a small armada went to work. The U.S. Coast Guard said Station Marathon, FWC and the Sheriff's Office "
          'responded and worked to stabilize the vessel because it was so close to the overhead lines and the tide was coming in. FWC took the lead '
          'on scene, WLRN reported.',
          "In the end, crews from Keys Energy, the Sheriff's Office, the Coast Guard and Florida Keys Electric Cooperative cut the mast and towed "
          'the boat away around 3 p.m., the Herald reported. The line was re-energized just before 3 p.m., and the utility worked through the '
          'evening to get everyone back on.',
          '## Deja vu',
          'If this sounds familiar, it is because the Keys have seen this movie before. In April 2021, a sailboat got stuck in transmission lines '
          'about a half mile from the north end of the Seven Mile Bridge and knocked out power to about 30,000 customers then, too, CBS Miami '
          'reported at the time.',
          'Two sailboats, one bridge, the same 30,000 customers. At this point the power lines should come with a "no parking" sign for masts.',
          '## What we still do not know',
          'Officials have not said who owned the boat, whether anyone was aboard or how it broke loose. No injuries were reported.',
          'So to the sailboat, wherever it is tied up tonight: you had one job, which was to float. Next time, try doing it a little farther from '
          'the bridge.'],
 'sources': [('Miami Herald (via Yahoo News)',
              'https://www.yahoo.com/news/weather-news/articles/sailboat-hits-electric-line-knocking-190231617.html'),
             ('WLRN', 'https://www.wlrn.org/south-florida/2026-12-14/sailboat-crash-off-seven-mile-bridge-hits-power-supply-in-florida-keys'),
             ('CBS12',
              'https://cbs12.com/news/florida/sailboat-strikes-keys-energy-tieline-south-marathon-causing-power-outage-all-30000-customers-seven-mile-bridge-florida-keys-news'),
             ('CBS News Miami (2021 incident)', 'https://cbsnews.com/miami/news/30000-florida-keys-power-outage-sailboat-transmission-lines')],
 'source_name': 'Miami Herald (via Yahoo News)',
 'source_url': 'https://www.yahoo.com/news/weather-news/articles/sailboat-hits-electric-line-knocking-190231617.html'},
{'slug': 'havana-leaflet-pilot-arrested-walking-dog-i-4-off-ramp-polk',
 'title': 'Havana Leaflet Pilot Who Vanished in the Everglades Turns Up Walking His Dog on an I-4 Off-Ramp. Then Comes the Struggle',
 'dek': 'Before the arrest, deputies say, he told a motel he was Jesus Christ and refused to put the dog down at a Waffle House. The dog is now in '
        'county care.',
 'category': 'Florida Man',
 'location': 'Davenport area, Polk County',
 'date': '2026-12-15',
 'emoji': '🐕',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top early-morning scene at a sprawling Central Florida interstate interchange with orange groves and '
                 'empty billboards: a fictional scruffy man in a rumpled flight jacket walking a small mixed-breed dog on a leash down a highway '
                 "off-ramp shoulder, cars streaming past, a fictional sheriff's deputy in a green uniform stepping out of a patrol car with lights "
                 'flashing, a few paper leaflets fluttering in the wind, a tiny prop plane far overhead in the pink sunrise sky, cinematic long-lens '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Steven Mylrea, the 37-year-old Canadian pilot who dropped pro-democracy leaflets over Havana on Dec. 4 and later landed in the '
          'Everglades, was arrested around 8 a.m. Saturday, Dec. 12, while walking his dog on an I-4 off-ramp at U.S. 27 near Davenport, the Tampa '
          "Bay Times reported. Deputies say he refused to identify himself, clutched the dog, grabbed a deputy's waist and kicked at the patrol car "
          'door. He faces battery on a law enforcement officer and resisting charges and is presumed innocent.',
 'body': ['Some people go missing and turn up on a beach in Mexico. The Havana leaflet pilot turned up on an I-4 off-ramp in Polk County, walking '
          'his dog, at 8 in the morning.',
          'Of all the places to resurface in Florida, he picked the one patrolled by Sheriff Grady Judd. Bold choice.',
          '## How we got here',
          'Quick recap. On Dec. 4, a small plane carrying a man and his dog flew over Havana and dropped leaflets calling for free elections and '
          'free speech in Cuba, then belly-landed back in the Lower Keys. Two days later, Mylrea made an emergency landing in Everglades National '
          'Park and stayed with his disabled plane, livestreaming on Facebook and saying he did not want to be found. Federal authorities eventually '
          'confiscated the plane, and he avoided federal charges. Then he left South Florida.',
          'Next stop, apparently: Davenport.',
          '## The morning, according to deputies',
          'Around 5:30 a.m. Saturday, Dec. 12, deputies say they were called to a Ramada Inn, where Mylrea told them his name was Jesus Christ and '
          'called to complain the motel would not take cash. Deputies told him to leave, the Tampa Bay Times reported.',
          'Around 7 a.m., deputies say, he was at a Waffle House, where he refused staff requests to put the dog on the floor. Deputies again told '
          'him to leave. Sheriff Grady Judd summed up the motel encounter in a video statement: "told us that\'s who he was and off he wandered."',
          '## The off-ramp',
          'About an hour later, a deputy found him walking the dog down the I-4 off-ramp at U.S. 27, which has a sign prohibiting pedestrians. He '
          'refused to give ID, according to the report. When the deputy tried to take him into custody, deputies say, he knelt and clutched the dog '
          "to his chest, then grabbed the deputy's waist. After a struggle, the deputy got him in handcuffs, and the report says he kicked his legs "
          'and braced his feet against the patrol car door frame.',
          '## The charges',
          'He faces battery on a law enforcement officer, resisting with violence, resisting without violence and a citation for walking in a '
          'restricted area, the Times reported. WSVN reported he was being held without bond at the Polk County jail. In Florida, battery on a law '
          'enforcement officer is a third-degree felony.',
          '## The dog',
          'Her name is Mexicali, a female mixed-breed and veteran of at least one international flight. Polk County Animal Control is caring for her '
          'until Mylrea is released or someone he chooses picks her up, a county spokesman told the Times. If nobody claims her, she will eventually '
          'go up for adoption.',
          '## What happens next',
          'His case goes through Polk County court. Mylrea is presumed innocent unless proven guilty.',
          'Mexicali, meanwhile, has done nothing wrong except pick a co-pilot with a complicated December. She has flown over Havana, landed in the '
          'Everglades and been to a Waffle House. Most Florida dogs never get past the dog park.'],
 'sources': [('Tampa Bay Times (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/pilot-dropped-leaflets-over-cuba-212716400.html'),
             ('WSVN 7News', 'https://wsvn.com/news/us-world/canadian-pilot-arrested-florida/'),
             ('FOX 13 (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/man-evaded-authorities-everglades-flying-120358844.html')],
 'source_name': 'Tampa Bay Times (via Yahoo News)',
 'source_url': 'https://www.yahoo.com/news/us/articles/pilot-dropped-leaflets-over-cuba-212716400.html'},
{'slug': 'oregon-gps-detour-strands-30-drivers-snowy-forest-road-52-ukiah',
 'title': 'Oregon Drivers Follow GPS Around a Closed Interstate. It Sends More Than 30 of Them Up a Snowy Forest Road',
 'dek': 'I-84 was shut for snow, the apps suggested a shortcut, and a dozen vehicles ended up stuck two dozen miles from the nearest town.',
 'state': 'Oregon',
 'category': 'Across America',
 'location': 'Ukiah, Oregon',
 'date': '2026-12-15',
 'emoji': '🗺️',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top night scene on a narrow snow-covered forest road in the Oregon mountains lined with tall dark pine '
                 'trees: a long line of a dozen ordinary sedans, minivans and a small hatchback stuck in deep snow with headlights glowing, a giant '
                 'glowing blue navigation arrow hovering absurdly in the air pointing deeper into the woods, a tracked snowcat and four-wheel-drive '
                 'rescue trucks with orange lights arriving, fictional bundled-up travelers holding up phones, falling snow in the headlight beams, '
                 'cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'When snow closed Interstate 84 in northeast Oregon on Sunday, Dec. 13, GPS navigation sent drivers onto U.S. Forest Service Road 52 near '
          'Ukiah, where more than 30 people in about a dozen vehicles got stuck in the snow, including an infant. Search and rescue crews from '
          'several counties reached them with four-wheel-drive and tracked vehicles and escorted everyone out. Nobody was hurt.',
 'body': ['Here in Florida, the GPS occasionally sends you into a retention pond. In Oregon, it sends you up a mountain in a snowstorm.',
          'On Sunday night, more than 30 travelers found out the hard way that "fastest route" and "route that exists in winter" are not always the '
          'same thing.',
          '## The shortcut',
          'Winter weather temporarily closed Interstate 84 in eastern Oregon on Sunday, Dec. 13. GPS navigation then pointed drivers to U.S. Forest '
          "Service Road 52 near Ukiah, in Umatilla County, as an alternate route, according to the Umatilla County Sheriff's Office as reported by "
          'OPB.',
          'It was not an alternate route. It was a remote, snow-covered forest road about two dozen miles from the nearest town, OregonLive '
          'reported.',
          '## The rescue',
          'Deputies got the first report just before 7 p.m. One stranded traveler reached 911 with an emergency SOS satellite text, according to '
          'OregonLive. The first group was one adult and nine young people, including a 5-year-old and an infant.',
          'While deputies were on the way, more cars kept arriving behind them, following the same directions. By the end, more than a dozen '
          'vehicles and over 30 people were stuck. Temperatures in nearby Ukiah were in the low 30s.',
          'Search and rescue crews and agencies from Umatilla, Morrow and Union counties responded with four-wheel-drive and tracked vehicles. The '
          'county road department plowed and graded enough of the road to get vehicles out, and emergency crews escorted everyone to safety. No '
          'injuries or medical emergencies were reported.',
          '## The lesson',
          'The sheriff\'s office said Forest Service roads and rural routes "should not be relied upon as alternate routes" when highways close. '
          'Check road conditions, follow official detours, do not rely only on GPS, and carry winter gear and emergency supplies.',
          'This is not new for the Northwest. Oregon has a long, chilly history of navigation apps sending drivers down roads that are fine in July '
          'and a trap in December.',
          "Florida's version of this story usually ends with a car in a canal and a gator watching. Oregon's ends with a snowcat. Either way, the "
          'robot voice in your dashboard does not have to dig you out.'],
 'sources': [('OPB', 'https://www.opb.org/article/2026/12/14/gps-detours-strand-dozens-oregon-forest-service-road-i-84-closure/'),
             ('OregonLive (via Yahoo News)', 'https://www.yahoo.com/news/weather-news/articles/over-30-stranded-including-infant-232827108.html')],
 'source_name': 'OPB',
 'source_url': 'https://www.opb.org/article/2026/12/14/gps-detours-strand-dozens-oregon-forest-service-road-i-84-closure/'},
{'slug': 'minnesota-man-fake-ice-agent-bowling-alley-icefed-plates-fairmont',
 'title': "Minnesota Man Shows Up at a Bowling Alley in an 'ICE Federal Agent' Hat. Police Say He Bought the Badge Online",
 'dek': 'His truck had "ICEFED" plates and a pile of stickers. He told officers he is not an agent and the badge lives in a safe at home.',
 'state': 'Minnesota',
 'category': 'Across America',
 'location': 'Fairmont, Minnesota',
 'date': '2026-12-15',
 'emoji': '🎳',
 'color': '#334155',
 'image_prompt': 'Photorealistic, over-the-top late-night scene inside a retro small-town Midwest bowling alley with glowing lanes and neon lights: '
                 'a fictional man in a plain black cap and dark shirt standing awkwardly beside a ball return while two fictional local police '
                 'officers calmly question him, bowling pins scattered mid-strike in the background, regulars in bowling shoes watching from the '
                 'snack bar, through the front window a white pickup truck covered in blank generic stickers in the snowy parking lot, cinematic '
                 'news-photo look, invented fictional people only, no logos, no readable text, no badges or insignia',
 'quick': 'Police in Fairmont, Minnesota, say a 31-year-old man from Trimont showed up at Bowlmor Lanes on a Saturday night wearing a hat and shirt '
          'reading "ICE Federal Agent," talked about being an agent and asked a regular if he was Mexican, suggesting handcuffs. His pickup had '
          '"ICEFED" plates; officers found a badge and handcuff case, and he told them the badge was fake and bought online. He was charged with '
          'impersonating a peace officer and is presumed innocent.',
 'body': ['Bowling night has rules. Rent the shoes. Do not cross the foul line. And, apparently, do not show up dressed as federal law enforcement '
          'when you are not federal law enforcement.',
          'A small-town Minnesota bowling alley learned that last one the hard way on a Saturday night.',
          '## The outfit',
          'Fairmont police were called to Bowlmor Lanes on South State Street at 10:14 p.m., CBS Minnesota reported. Inside was a 31-year-old man '
          'from nearby Trimont wearing a hat and shirt that read "ICE Federal Agent."',
          'Outside was his white Chevrolet Silverado, with license plates reading "ICEFED" and several ICE and Border Patrol stickers. Subtlety was '
          'not part of the uniform.',
          '## What witnesses told police',
          'Witnesses said he talked about being an "ICE Agent" and complained about the regulars. One man told police he was asked if he was '
          'Mexican, and that the man suggested he might need to grab his handcuffs. The witness is Native American, according to FOX 9.',
          'The manager told police that about six months earlier, the same man claimed to be an ICE agent, showed a Homeland Security badge and said '
          'he was armed, police said.',
          '## His side',
          'He denied telling anyone that night that he was an agent. Police say he admitted telling one witness before that he was with ICE, said he '
          'is not one and only wished he was, and explained that the badge was a fake he ordered online and keeps in a safe at home.',
          'With his permission, officers searched the truck and found a badge and a handcuff case. Police said he was not armed Saturday, did not '
          'resist, and nobody was hurt.',
          '## What happens next',
          'He was booked into the Martin County Jail and charged with felony impersonation of a peace officer. Police said the Department of '
          'Homeland Security was notified and the case file will be forwarded to DHS for review. He is presumed innocent unless proven guilty.',
          'Florida, take note: in Minnesota, the vanity plate can be the evidence. Bowling alleys everywhere would like to remind customers that the '
          'only badge you need there is the one that says you rolled a 200.'],
 'sources': [('CBS Minnesota', 'https://www.cbsnews.com/minnesota/news/fairmont-police-arrest-man-impersonating-ice-agent-bowlmor-lanes/'),
             ('FOX 9', 'https://www.fox9.com/news/southern-minnesota-man-charged-impersonating-ice-agent-bowling-alley')],
 'source_name': 'CBS Minnesota',
 'source_url': 'https://www.cbsnews.com/minnesota/news/fairmont-police-arrest-man-impersonating-ice-agent-bowlmor-lanes/'},
{'slug': 'charlie-crist-44-story-lighthouse-tropicana-field-site',
 'title': "St. Pete's Next Mayor Reportedly Wants a 44-Story Lighthouse at the Trop Site. One Story for Each Governor Number",
 'dek': "At roughly 440 feet it would edge out the world's tallest lighthouse, in Saudi Arabia. There is no rendering, no price tag and no ocean "
        'next to it.',
 'category': 'Florida Man',
 'location': 'St. Petersburg, Pinellas County',
 'date': '2026-12-14',
 'emoji': '🗼',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top golden-hour scene over a sprawling downtown Florida city on a bay: an absurdly gigantic red-and-white '
                 'striped lighthouse, taller than every skyscraper around it, rising out of a huge empty dirt construction lot next to a low '
                 'tilted-dome stadium, its beacon blazing a beam across the bay like a searchlight, pelicans circling the lantern room, tiny '
                 'fictional construction workers in hard hats craning their necks at the base, palm trees and a sailboat in the foreground for '
                 'scale, cinematic movie-still lighting, vivid Florida color, invented fictional people only, no logos, no readable text',
 'quick': 'St. Petersburg Mayor-elect Charlie Crist wants a lighthouse on the redeveloped Tropicana Field site, and he wants it 44 stories tall, a '
          "nod to his time as Florida's 44th governor, Florida Politics reported Sunday, Dec. 13, citing people who met with him. At about 440 feet "
          "it would top the world's tallest lighthouse. No design, rendering or cost has been made public, and Crist takes office Jan. 7.",
 'body': ['Every great city has a landmark. Paris has the Eiffel Tower. Seattle has the Space Needle. And St. Petersburg, if its next mayor gets his '
          'way, may get a lighthouse so tall the ships in Tampa Bay will need sunglasses.',
          'Not a cute little lighthouse, either. A 44-story one.',
          '## The pitch',
          'Mayor-elect Charlie Crist wants a lighthouse on the redeveloped Tropicana Field site, Florida Politics publisher Peter Schorsch reported '
          "Sunday, citing people who met with Crist and asked not to be named. The height is the headline: 44 stories, a tribute to Crist's run as "
          "Florida's 44th governor.",
          'That would put it at roughly 440 feet. The tallest lighthouse in the world right now is the 436-foot Jeddah Light in Saudi Arabia, '
          'according to the report. So St. Pete would not just get a lighthouse. It would get the lighthouse, by about four feet. Florida has always '
          'loved winning by a nose.',
          'Crist has reportedly called the idea "the Eiffel Tower of St. Petersburg" and wants it visible across the city, if not across Tampa Bay.',
          '## The details (or lack of them)',
          'Schorsch wrote that he first pictured something more like 44 feet, the kind of lighthouse you could put on a postcard or a mini-golf '
          'course. Crist, he says, turned down smaller ideas like urban lighthouses and illuminated towers.',
          'No rendering or design has been made public. Schorsch believes at least one developer has shown Crist a drawing. Neither Crist, the city '
          "nor any developer has released a cost estimate. Schorsch's own back-of-the-napkin guess: $100 million to $175 million for a hollow tower "
          'you ride to the top, and $250 million to $400 million if those 44 stories are real floors. Those are his estimates, not official numbers. '
          'Crist was reportedly planning to ask at least one state lawmaker about money.',
          "For the record, Schorsch has acknowledged a falling-out with Crist. His wife quit the mayor-elect's transition team on Dec. 3. He says "
          'his reporting aims to keep the lighthouse from slowing down redevelopment, not to settle a score.',
          '## The site it would sit on',
          'The Trop site is 86 acres that have been in limbo since the Rays backed out of a ballpark deal. In July, outgoing Mayor Ken Welch picked '
          'Blake Investment Partners, whose bid offers $275 million for 58 acres and more than 3,600 income-restricted homes. City Council still has '
          'to approve any deal, and Crist has said he wants to hear from the other bidders too.',
          'Crist also told Florida Politics he does not care for the official name, the Historic Gas Plant District. To him, it is the Trop site. He '
          'also still insists the Rays are staying, even as the team pursues a new stadium in Tampa. Asked whether he had given up on that, he '
          'reportedly answered by saying never give up, twice.',
          '## The money problem',
          'There is one small wrinkle. Amendment 3, the homestead exemption increase voters approved Nov. 3, is expected to cost the city about $33 '
          'million in property tax revenue next budget year. Crist has already announced a hiring freeze and asked departments to plan for 4% and 8% '
          'cuts. A record-breaking lighthouse is a big line item for a city looking for spare change in the couch cushions.',
          '## What happens next',
          'Crist is sworn in Jan. 7 and inherits the Trop decision, the budget squeeze and, apparently, a dream. Any request for state money would '
          "go to the Legislature in the session that starts in March. Until someone unveils an actual plan, the world's tallest lighthouse exists in "
          "one place only: the mayor-elect's imagination.",
          'Which, to be fair, is where every lighthouse starts. Most of them just stop at about 15 stories.'],
 'sources': [('Florida Politics',
              'https://floridapolitics.com/archives/837114-charlie-crist-wants-his-tropicana-field-lighthouse-to-be-44-stories-tall/'),
             ('The Florida Press (summary of the Florida Politics report)',
              'https://www.thefloridapress.com/news/charlie-crist-wants-a-44-story-lighthouse-on-the-tropicana-field-site-florida-po'),
             ('Florida Politics: Crist wants a lighthouse at Tropicana Field',
              'https://floridapolitics.com/archives/836404-charlie-crist-wants-a-lighthouse-at-tropicana-field/')],
 'source_name': 'Florida Politics',
 'source_url': 'https://floridapolitics.com/archives/837114-charlie-crist-wants-his-tropicana-field-lighthouse-to-be-44-stories-tall/'},
{'slug': 'boulder-mountain-lion-naps-apartment-stairwell-grocery-run',
 'title': 'Colorado Woman Comes Home From the Grocery Store. A Mountain Lion Is Napping on Her Stairs',
 'dek': 'It hissed, she screamed, and then everybody waited about five hours for the big cat to finish its nap.',
 'state': 'Colorado',
 'category': 'Across America',
 'location': 'Boulder, Colorado',
 'date': '2026-12-14',
 'emoji': '🦁',
 'color': '#a16207',
 'image_prompt': 'Photorealistic, over-the-top midday scene in an outdoor concrete stairwell of a modern Colorado apartment complex with snowy '
                 'foothills in the background: a huge tawny mountain lion stretched out fast asleep across the stair landing like a house cat on a '
                 'sofa, one paw dangling over the edge, while a fictional young woman in a puffy winter coat stands frozen at the bottom of the '
                 'stairs clutching overflowing reusable grocery bags with a baguette and celery sticking out, a wildlife officer in a uniform jacket '
                 'peeking around a corner, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A University of Colorado Boulder art student came home from grocery shopping around 12:15 p.m. on Tuesday, Dec. 8, and found a mountain '
          'lion napping on the stairwell landing of her Boulder apartment complex, Cox Media Group reported. The cat hissed, she screamed and called '
          'police, and Colorado Parks and Wildlife officers waited it out. It left a little after 5 p.m., and nobody was hurt.',
 'body': ['Florida has gators on the doormat. Colorado, it turns out, has something with whiskers on the stairs.',
          'In Boulder this week, the most dangerous part of a grocery run was not the checkout line. It was the landing outside the apartment.',
          '## The encounter',
          'Around 12:15 p.m. on Tuesday, Dec. 8, a University of Colorado Boulder art student was walking back into her apartment complex with her '
          'groceries when she found a mountain lion napping on the stairwell landing, according to Cox Media Group, which cited Denver TV stations.',
          'She described it as a giant mountain lion. It hissed at her. She screamed, backed away and called police as she retreated. That is '
          'exactly the order of operations experts would approve of, except possibly the screaming, which is understandable.',
          'She said the cat seemed calm and curious while she was on the phone, and she credited her own pet cat for helping her keep her cool. '
          'Living with a housecat is, apparently, solid training for meeting the much larger, wilder version that does not use a litter box.',
          '## The longest nap in Boulder',
          'Colorado Parks and Wildlife officers came out to the complex. The plan, she said, was to let the lion leave on its own. So everyone '
          'waited. And waited.',
          'The lion finally left a little after 5 p.m., she said. That is about five hours of a wild predator treating an apartment stairwell like a '
          'sunny window seat. ABC News reported that wildlife officers eventually scared it off. Either way, no one was hurt.',
          'Somewhere in that building, a neighbor had a very good excuse for being late to everything that afternoon.',
          '## Why now',
          'The timing was not a total surprise. Colorado Parks and Wildlife had warned the day before that mountain lion activity near Boulder would '
          'pick up as the weather turns colder. Lions have lived along the Front Range for thousands of years, the agency says, and they are '
          'solitary and territorial.',
          '## What to do if it happens to you',
          'Wildlife officials say do not approach a lion, and give it a way out. Stay calm, talk firmly, stand tall and back away slowly while '
          'facing it. Do not run. Make yourself look bigger by raising your arms or opening your jacket, and pick up small children. Around the '
          'house, outdoor lighting, keeping pets inside and putting away pet food all help.',
          'Meanwhile in Florida, we will keep checking the doormat for gators. Colorado can check the stairs. Everybody, please check before you put '
          'the groceries down.'],
 'sources': [('WDBO / Cox Media Group',
              'https://www.wdbo.com/news/trending/mountain-lion-discovered-snoozing-stairwell-colorado-apartment-complex/2NHQBR3HYZAVBHZSTYKDV7OU34/'),
             ('ABC15 / Scripps',
              'https://www.abc15.com/news/local-news/mountain-lion-spotted-in-boulder-apartment-stairwell-days-after-cpw-warns-of-increased-activity')],
 'source_name': 'WDBO / Cox Media Group',
 'source_url': 'https://www.wdbo.com/news/trending/mountain-lion-discovered-snoozing-stairwell-colorado-apartment-complex/2NHQBR3HYZAVBHZSTYKDV7OU34/'},
{'slug': 'flagler-beach-open-cockpit-biplane-flips-surf-father-son-unhurt',
 'title': 'Open-Cockpit Biplane Lands on Flagler Beach, Flips Into the Surf. Father and Son Climb Out Fine',
 'dek': 'A woman filming dolphins and spinner sharks got a very different nature video. The pilot reportedly swerved to miss people on the sand.',
 'category': 'Wild Florida',
 'location': 'Flagler Beach, Flagler County',
 'date': '2026-12-14',
 'emoji': '🛩️',
 'color': '#ca8a04',
 'image_prompt': 'Photorealistic, over-the-top late-morning scene on a wide Atlantic Florida beach: a bright yellow vintage open-cockpit biplane '
                 'lying completely upside down in the foamy shallow surf, wheels pointing at the sky, waves washing over its wings, a soaked '
                 'fictional middle-aged man in an aviator jacket standing beside it with his hands on his hips, a fictional young man next to him '
                 'scratching his head, a fictional beachgoer woman running toward them still holding up her phone, dolphins arcing out of the water '
                 'in the background, beach houses and palm trees behind the dunes, cinematic news-photo look, vivid Florida color, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'A yellow 2001 Waco open-cockpit biplane carrying a father and son made an emergency landing on Flagler Beach near 14th Street South on '
          'Saturday, Dec. 12, then hit ruts in the sand and flipped into the surf, Fox News reported. Both climbed out on their own and nobody was '
          'hurt. The FAA was notified and the Florida Highway Patrol is helping with the investigation.',
 'body': ['Florida beaches have seen it all: sea turtles, spring breakers, the occasional washed-up bale of something. On Saturday, Flagler Beach '
          'added a yellow biplane, parked upside down in the surf like a beach chair that lost a fight with a wave.',
          'Here is the good news up front: the father and son inside it walked away. Wet, bummed out and short one airplane, but fine.',
          '## The flight',
          'The single-engine 2001 Waco Classic open-cockpit biplane took off from Ormond Beach Municipal Airport at 11:26 a.m. on Saturday, Dec. 12, '
          'according to flight data reported by Fox News. It was last tracked about nine minutes later near Palm Coast.',
          'Witnesses said they heard the engine sputtering as the plane came down. It touched down on the shoreline near Ocean Shore Boulevard and '
          '14th Street South. No official cause has been released.',
          '## The landing',
          'This is the part where the pilot deserves a round of applause. He reportedly adjusted his approach to avoid people standing on the '
          'shoreline, which is the aviation version of steering around the kids building a sandcastle.',
          'Then the wheels hit ruts in the sand, and the biplane flipped over into the surf, witnesses told Fox News. One second you are a flying '
          'machine from a vintage postcard. The next, you are a very expensive pool float.',
          '## The accidental filmmaker',
          'Diane Parker, who lives nearby, was on the beach filming dolphins and spinner sharks when the plane came in, Fox News reported. She kept '
          'recording. Parker, a former medical assistant, then ran to the plane to check on the people inside.',
          '"Usually you don\'t see a plane coming that low and close," Parker told Fox News. Experts agree: usually you do not.',
          'Both the father and son climbed out of the open cockpits on their own. The father was soaked from the surf. Parker said the pair were '
          'mostly upset about the plane, and the father was reportedly trying to work out how to move it before the tide changed. Nothing says '
          'Florida dad like treating a flipped biplane as a tide-chart problem.',
          '## The cleanup',
          "The Flagler County Sheriff's Office closed one southbound lane of Ocean Shore Boulevard at 14th Street South while deputies, firefighters "
          'and towing crews worked the scene. Video from the scene showed crews hauling the wreckage out of the surf. The FAA was notified, and the '
          'Florida Highway Patrol is assisting with the initial investigation.',
          'So to recap: one plane, two pilots, zero injuries and one very lucky dolphin video that turned into the best beach footage of the year. '
          'The dolphins, for the record, have not commented.'],
 'sources': [('Fox News', 'https://www.foxnews.com/us/open-cockpit-biplane-flips-emergency-landing-flagler-beach-father-son-walk-away-unhurt'),
             ('FOX 35 Orlando', 'https://www.fox35orlando.com/video/fmc-8wtyk778ov3d43ny')],
 'source_name': 'Fox News',
 'source_url': 'https://www.foxnews.com/us/open-cockpit-biplane-flips-emergency-landing-flagler-beach-father-son-walk-away-unhurt'},
{'slug': 'cocoa-woman-honks-at-drivers-stopping-at-stop-signs-arrested',
 'title': 'Florida Woman Honks at Drivers for Stopping at Stop Signs. Police Say She Ran Two Herself, Then Fled',
 'dek': 'She also got a ticket for improper horn use, which is a real thing you can be cited for in Florida, apparently.',
 'category': 'Florida Woman',
 'location': 'Cocoa, Brevard County',
 'date': '2026-12-14',
 'emoji': '📯',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top night scene at a quiet suburban Florida intersection with a red octagonal stop sign with no readable '
                 'text: a line of ordinary cars politely stopped at the sign while a pickup truck behind them blares its horn, visible cartoonish '
                 'sound shockwaves rippling the air, a fictional woman leaning on the steering wheel with both palms, the other drivers turning '
                 'around in disbelief, blue and red police lights glowing far down the palm-lined street, cinematic movie-still lighting, vivid '
                 'Florida color, invented fictional people only, no logos, no readable text',
 'quick': 'Cocoa police say a 40-year-old woman repeatedly honked at drivers who stopped at stop signs on the night of Dec. 5, ran two stop signs '
          "herself, then ignored an officer's lights and siren for about half a mile, according to an arrest affidavit reported by Guessing "
          'Headlights. Officers say they found an open beer within her reach and that she knew her license was suspended. She faces a felony fleeing '
          'charge and is being held without bond.',
 'body': ['Every driver in Florida has a pet peeve. For some it is the left-lane camper. For others it is the guy who merges at 35 mph. And for one '
          'Cocoa driver, police say, it was people who stop at stop signs.',
          'You know. The thing the sign says to do.',
          '## The horn concerto',
          'Around 10:33 p.m. on Dec. 5, a Cocoa police officer was near North Fiske Boulevard and West Highland Drive when she saw a driver '
          'repeatedly honking at drivers who had come to a full, legal, textbook stop at stop signs, according to an arrest affidavit reported by '
          'Guessing Headlights.',
          'Then, police say, the honker ran two stop signs herself. Which is one way to show everyone how it is done.',
          '## The half-mile getaway',
          'The officer turned on her emergency lights and siren. The 40-year-old driver kept going for about half a mile, police say, and did not '
          'stop until she reached her own home. Technically, that is pulling over. Legally, it is called fleeing.',
          'A second officer who speaks Spanish helped with the stop. Officers say they smelled alcohol and spotted an open 24-ounce Modelo in a Wawa '
          'bag within her reach. She declined field sobriety exercises, according to the affidavit. Police say her license was suspended and that '
          'she knew it.',
          '## The charges',
          'She was charged with felony fleeing or attempting to elude, driving on a suspended license and having an open container, Guessing '
          'Headlights reported. She also got citations for running a stop sign and for improper use of a horn. No new DUI charge was filed in this '
          'case.',
          'The horn ticket is the cherry on top. Somewhere in Brevard County, a horn is finally being held accountable.',
          '## The earlier case',
          "This is not her first trip through the system this year. In May, a Brevard County Sheriff's deputy stopped her truck near Melbourne after "
          'reports of slow, swerving driving on I-95, and she was charged with DUI, refusing a breath test and driving without a valid license, '
          'according to Guessing Headlights. She pleaded not guilty in June.',
          'She had been out on $3,000 in bonds in that case. A judge revoked them on Dec. 6 because of the new arrest, and she is now being held '
          'without bond. Her next court dates are Jan. 7 and Jan. 27.',
          'She is presumed innocent until proven guilty in court. And for everyone else in Cocoa: keep stopping at the stop signs. Let them honk.'],
 'sources': [('Guessing Headlights via NewsBreak',
              'https://www.newsbreak.com/guessing-headlights-373736147/5067497993222-florida-woman-honks-at-drivers-stopping-at-stop-signs-winds-up-in-jail-herself-police-say')],
 'source_name': 'Guessing Headlights via NewsBreak',
 'source_url': 'https://www.newsbreak.com/guessing-headlights-373736147/5067497993222-florida-woman-honks-at-drivers-stopping-at-stop-signs-winds-up-in-jail-herself-police-say'},
{'slug': 'former-fhp-captain-gps-tracker-off-duty-billing-arrested-again-polk',
 'title': 'Ex-FHP Captain Accused of Billing for Security Shifts a GPS Tracker Says She Skipped Gets Arrested Again',
 'dek': 'First Osceola County, now Polk. This time the list of charges includes "public servant falsifying official records."',
 'category': 'Florida Woman',
 'location': 'Polk County',
 'date': '2026-12-14',
 'emoji': '🛰️',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top scene at the gated entrance of a manicured Central Florida golf resort community at dusk: an empty '
                 'folding chair and a little sign-in table with an empty coffee cup where a security guard should be, a single tumbleweed of palm '
                 'frond blowing past, while in the sky above a cartoonishly huge glowing satellite beams a spotlight down onto the empty chair, a '
                 'fictional investigator in a windbreaker crouched behind a hedge holding a tablet showing a map dot, golf carts parked nearby, '
                 'cinematic movie-still lighting, vivid Florida color, invented fictional people only, no logos, no readable text',
 'quick': 'A 64-year-old former Florida Highway Patrol captain who was charged in June with billing a ChampionsGate community district for off-duty '
          'security shifts she allegedly never worked has been arrested again, WKMG News 6 reported. Polk County jail records show she was booked '
          'Dec. 11 on grand theft, fraud and record-falsifying charges and released the next day on $21,000 bond.',
 'body': ['Here is a career tip for anyone who bills by the shift: if investigators slap a GPS tracker on your car, the GPS tracker becomes your '
          'timesheet.',
          'That is the lesson from the June case against a former Florida Highway Patrol captain. And now, News 6 reports, she has been arrested '
          'again, in a different county, on a fresh stack of charges.',
          '## The new arrest',
          'Polk County jail records obtained by WKMG News 6 show the 64-year-old was booked on Friday, Dec. 11, and released Saturday on a $21,000 '
          'bond.',
          'The new charges are uttering a false instrument, falsifying public or court records, public servant falsifying official records, grand '
          'theft of $5,000 to $10,000, and scheming to defraud. News 6 said it did not know whether the new case is connected to the first one.',
          '## The first case',
          'Back in June, she was booked in Osceola County, accused of billing the ChampionsGate Community Development District for off-duty security '
          'work she did not perform, News 6 reported.',
          'According to the arrest affidavit, investigators put a covert GPS tracker on her car. It showed she was at the district on only 10 of the '
          '19 days she billed in March and April 2026. Investigators say she overbilled the district $3,517, and the district had paid her $2,600 '
          'before it stopped payments.',
          'Her attorney entered a not guilty plea in that case, where she faces grand theft, fraud and falsifying an official record charges.',
          '## The background',
          'She spent 21 years with FHP and had been the Orlando District 2 commander for Troop D, News 6 reported. Off-duty police work is allowed '
          'under FHP rules and is common all over Florida. Community districts hire officers to watch their gates and roads. The problem, '
          'prosecutors say, was the billing, not the moonlighting.',
          'Think of it like a Publix sub order: you can absolutely pay someone to make it. You just have to get a sandwich.',
          '## What happens next',
          'The Polk County case is just getting started, and the Osceola case is still pending. No court dates for the new charges were listed in '
          'the News 6 report.',
          'She is presumed innocent until proven guilty in court. The GPS tracker, for its part, has not been charged with anything.'],
 'sources': [('WKMG News 6 (ClickOrlando)', 'https://www.clickorlando.com/news/local/2026/12/14/ex-fhp-captain-arrested-in-central-florida-again/'),
             ('WKMG News 6: June arrest',
              'https://www.clickorlando.com/news/local/2026/06/17/central-florida-troopers-arrested-in-major-overtime-fraud-case/')],
 'source_name': 'WKMG News 6 (ClickOrlando)',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/14/ex-fhp-captain-arrested-in-central-florida-again/'},
{'slug': 'maine-man-stolen-decommissioned-police-cruiser-140-mph-i-95-new-hampshire',
 'title': 'Maine Man Accused of Stealing a Retired Police Cruiser and Taking It to 140 MPH on I-95',
 'dek': 'The car was being retired from police work. Troopers say it ended up in one last chase, with a 24-year-old at the wheel this time.',
 'state': 'New Hampshire',
 'category': 'Across America',
 'location': 'Greenland, New Hampshire',
 'date': '2026-12-14',
 'emoji': '🚓',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top cinematic shot of a fully marked black-and-white police muscle sedan with a light bar on the roof, '
                 'screaming up a snowy New England interstate at dawn with motion blur, pine trees whipping past, while a real state trooper cruiser '
                 'with flashing blue lights chases it close behind, a fictional young man in a hoodie gripping the wheel with wide eyes visible '
                 'through the windshield, frosty pink sunrise sky, spray of slush off the tires, shot like a big-budget action movie still, invented '
                 'fictional people only, no logos, no badges, no readable text',
 'quick': 'New Hampshire State Police say a 24-year-old York, Maine, man stole a fully marked Woodstock, N.H., police cruiser that was being '
          'decommissioned and drove it north on I-95 at more than 140 mph on Sunday morning, Dec. 13. He pulled over in Greenland, ran, and was '
          'caught after a short foot chase, WMTW and Boston 25 News reported. He faces charges including felony reckless conduct, receiving stolen '
          'property and aggravated DWI, and is due in Portsmouth District Court on Monday.',
 'body': ['Most police cruisers retire quietly. They get their decals peeled off, their light bars unbolted, and they spend their golden years as '
          "somebody's commuter car.",
          'Not this one. New Hampshire State Police say a 2019 Dodge Charger from the Woodstock Police Department got one last high-speed chase '
          'before retirement. The twist: it was the car being chased.',
          '## The heist',
          "The fully marked Charger was sitting in a service provider's parking lot in New Hampshire, where it was being decommissioned, when it was "
          'stolen overnight, Boston 25 News reported. Somewhere in that same overnight window, the cruiser was also reported driving recklessly in '
          'Lawrence, Massachusetts.',
          'Think about that for a second. A police car, lights and all, was reportedly the problem driver on the road. The neighbors must have been '
          'very confused about who to call.',
          '## The 140-mph commute',
          'Around 7:57 a.m. Sunday, Massachusetts State Police told New Hampshire troopers the cruiser was heading north on I-95 and had crossed the '
          'state line, according to Boston 25 News. About a minute later, a trooper spotted it in Hampton Falls doing 140 mph or more, officials '
          'said.',
          'For our Florida readers: that is I-4 at 2 a.m. speed, except on a public interstate in New England in December, in a car that had more or '
          'less been handed its retirement papers.',
          'Troopers caught up with the cruiser in Greenland. Police say the driver pulled over, then hopped out and ran. The foot chase was brief, '
          'and troopers took him into custody, WMTW and Boston 25 News reported. Turns out a stolen police car does not come with a head start.',
          '## The charges',
          'The driver, a 24-year-old man from York, Maine, faces felony charges of reckless conduct with a deadly weapon and receiving stolen '
          'property, according to WMTW. He is also charged with aggravated driving while intoxicated, driving while intoxicated, disobeying an '
          'officer, resisting arrest and reckless driving.',
          'Officials said he also had an active warrant from Portsmouth police on an unrelated charge. He declined to see a bail commissioner and '
          'was being held at the Rockingham County Jail, with arraignment set for Monday in Portsmouth District Court. Boston 25 News reported that '
          'the investigation is ongoing.',
          '## The Florida angle',
          'Down here, we like to think we have cornered the market on questionable getaway vehicles. Golf carts, riding mowers, the occasional '
          'airboat. But stealing an actual police cruiser that still says police on the side, and then flooring it past real troopers? That is a '
          'bold move even by our standards.',
          'He is presumed innocent until proven guilty in court. And the Woodstock Charger can finally retire knowing it went out the way every '
          'cruiser dreams of: at the center of a chase on I-95.'],
 'sources': [('WMTW', 'https://www.wmtw.com/article/york-man-arrested-after-stealing-decommissioned-police-cruiser-officials-say/74689419'),
             ('Boston 25 News',
              'https://www.boston25news.com/news/local/maine-man-arrested-after-allegedly-driving-stolen-police-cruiser-140-mph-i-95/6A2SREC6M5BIDHCHZP3GUK5BGA/')],
 'source_name': 'WMTW',
 'source_url': 'https://www.wmtw.com/article/york-man-arrested-after-stealing-decommissioned-police-cruiser-officials-say/74689419'},
{'slug': 'georgia-man-footballs-stuffed-prison-contraband-alabama-bibb-correctional',
 'title': 'Georgia Man Accused of Bringing Contraband-Stuffed Footballs to an Alabama Prison',
 'dek': 'Officers say the footballs held suspected chemically altered paper. The car around them held nine smartphones and nine charging cords.',
 'state': 'Alabama',
 'category': 'Across America',
 'location': 'Brent, Alabama',
 'date': '2026-12-14',
 'emoji': '🏈',
 'color': '#7c2d12',
 'image_prompt': 'Photorealistic, over-the-top cinematic scene at dusk in piney woods outside a tall chain-link prison fence topped with razor wire: '
                 'a police K-9 handler and an alert German shepherd standing beside a parked sedan with its trunk open, two slit-open footballs on '
                 'the trunk lid spilling folded paper, beside a neat row of nine smartphones and a tangle of charging cords laid out like evidence, '
                 'flashlight beams cutting through the trees, a guard tower glowing in the background, dramatic movie-still lighting, invented '
                 'fictional people only, no logos, no badges, no readable text',
 'quick': 'The Alabama Department of Corrections says officers spotted a man in the woods near Bibb Correctional Facility on Dec. 8, and Brent '
          'police stopped a suspicious car nearby the next day. ADOC K-9 officers searched it and found two footballs holding 28.8 grams of '
          'suspected chemically altered paper, plus drugs, nine smartphones, two knives and nine charging cords, WSB-TV and AL.com reported. A '
          'Carrollton, Georgia, man was booked into the Bibb County jail on charges including first-degree conspiracy to promote prison contraband.',
 'body': ['Football season in Alabama is serious business. But officials say one visitor from Georgia took the idea of a care package to a whole new '
          'level.',
          'The Alabama Department of Corrections says a Carrollton, Georgia, man was arrested near Bibb Correctional Facility with two footballs '
          'that had something other than air inside them.',
          '## The man in the woods',
          'It started on Dec. 8, when ADOC K-9 officers spotted an unknown man in the woods near the prison, WSB-TV reported. They passed his '
          'description along to local law enforcement.',
          'The next afternoon, Brent police got a report of a suspicious vehicle near the facility. An officer stopped the car and identified the '
          'driver as a man who matched the description of the trespasser from the day before, according to the department.',
          'Pro tip from absolutely no one: if you get spotted lurking in the woods outside a prison, maybe do not come back the next day.',
          '## The footballs',
          'ADOC K-9 officers searched the car and found two footballs containing about 28.8 grams of suspected chemically altered paper, AL.com and '
          'WSB-TV reported. The reports do not say what the plan for the footballs was. We will leave that part to your imagination and your '
          'quarterback.',
          'The footballs were not alone. Officers say the car also held 12.44 grams of marijuana, 84 grams of suspected promethazine, three '
          'oxycodone/acetaminophen tablets, nine smartphones, two knives, nine charging cords and two SIM card removal tools.',
          'Nine phones and nine chargers. Whatever else you say about the operation, someone was thinking about battery life.',
          '## The charges',
          'The man was booked into the Bibb County jail on charges of first-degree conspiracy to promote prison contraband, unlawful possession of '
          'marijuana and two counts of possession of a controlled substance, according to WSB-TV. Neither outlet reported his age or a bond amount.',
          'ADOC Commissioner Greg Lovelace said the arrests were "the result of ADOC\'s continued efforts" working with local law enforcement to '
          'keep contraband out of Alabama prisons.',
          '## The Florida angle',
          'Florida likes to think it invented the creative hiding spot. Ask anyone who has ever packed a cooler for a beach that bans coolers. But '
          'smuggling by pigskin? That is a trick play even the Gators might study on film.',
          'He is presumed innocent until proven guilty in court. And if anyone needs a football this holiday season, maybe stick to the kind that '
          'only holds air.'],
 'sources': [('WSB-TV',
              'https://www.wsbtv.com/news/local/footballs-found-stuffed-with-prison-contraband-carrollton-man-charged/A22PSAU3N5EWRCYP2BYOC5NKQQ/'),
             ('AL.com (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/georgia-man-accused-using-footballs-201023708.html')],
 'source_name': 'WSB-TV',
 'source_url': 'https://www.wsbtv.com/news/local/footballs-found-stuffed-with-prison-contraband-carrollton-man-charged/A22PSAU3N5EWRCYP2BYOC5NKQQ/'},
{'slug': 'clermont-woman-christmas-jeep-11000-lights-ticketed-sheriff-drops-citations',
 'title': 'Florida Woman Gets Ticketed for Driving a Jeep Wrapped in 11,000 Christmas Lights. The Sheriff Now Wants the Tickets Gone',
 'dek': 'Her Jeep is named "Purty Durty," it has been glowing for a decade, and the Grinch turned out to be a misread statute.',
 'category': 'Florida Woman',
 'location': 'Clermont, Lake County',
 'date': '2026-12-13',
 'emoji': '🎄',
 'color': '#166534',
 'image_prompt': 'Photorealistic, over-the-top night scene on a palm-lined Central Florida road: an off-road SUV completely wrapped bumper to bumper in '
                 'thousands of glowing multicolored Christmas lights, green, gold, white and purple, so bright it lights up the whole street like a parade '
                 "float, a wreath on the spare tire, pulled over on the shoulder while a fictional sheriff's deputy in a tan uniform stands at the driver "
                 'window shielding his eyes from the glare, a fictional smiling woman in a Santa hat behind the wheel, kids on the sidewalk pointing and '
                 'cheering, cinematic movie-still lighting, vivid Florida color, invented fictional people only, no logos, no readable text',
 'quick': 'Clermont resident Jennifer Morris has decorated her Jeep, nicknamed "Purty Durty," with about 11,000 Christmas lights every season for a decade. '
          'This year, on her first drive after Thanksgiving, Lake County deputies pulled her over and she got two citations, WESH reported. The Lake County '
          "Sheriff's Office now says holiday lights are legal and is seeking to have the citations dismissed.",
 'body': ['Some people hang a wreath. Some people put antlers on the car. And then there is a Jeep in Clermont that wears about 11,000 Christmas lights and '
          'has been doing it for ten years.',
          'Its name is "Purty Durty." This season it got something new under the tree: two traffic citations from Lake County deputies, according to WESH 2 '
          "News. Then, in a twist worthy of a Hallmark movie, the sheriff's office decided the tickets should go back to the North Pole.",
          '## The stop',
          'Owner Jennifer Morris told WESH she was pulled over on her very first drive after Thanksgiving. She saw blue lights behind her, which is a little '
          'ironic when your own vehicle is generating enough light to be seen from Orlando.',
          'She said she left with two citations. WESH did not list exactly what each one was for, and no fine amounts were reported.',
          'For context, Morris has wrapped the Jeep in roughly 11,000 holiday lights every season for about a decade, according to WESH. That is not a '
          'decoration. That is a utility bill on wheels.',
          '## The law, explained',
          'The relevant rule is Florida Statute 316.2397, which bars driving a vehicle that shows red, red and white, or blue lights visible from directly in '
          'front, with certain exceptions. Lights that flash or strobe are also a problem.',
          'In other words, the state is not anti-Christmas. It is anti-anything-that-looks-like-a-police-car-coming-up-behind-you. "The statute prohibits red '
          'or blue lights," Sgt. James Vachon of the Lake County Sheriff\'s Office told WESH.',
          'Vachon said holiday lights themselves are legal, and other colors are allowed as long as they do not flash or strobe. He said deputies are asked to '
          'use discretion, and the real question is whether a driver is trying to impersonate an officer or just has Christmas lights.',
          'Experts agree: a Jeep named "Purty Durty" covered in 11,000 lights is rarely mistaken for an undercover unit.',
          '## The happy ending',
          "On Friday, Dec. 11, the sheriff's office confirmed it is seeking to dismiss both citations, WESH reported. Morris thanked the town for rallying "
          'around the Jeep, saying Clermont had wrapped its arms around "Purty Durty" in a way she never imagined, according to WESH.',
          'Somewhere in Lake County, a cup of cocoa is being raised in her honor.',
          '## Before you deck out your own ride',
          "The sheriff's office offered some free holiday advice for anyone tempted to copy her: do not cover your license plate, do not block your view out "
          'the windows, and do not hide your brake lights, backup lights or turn signals, Vachon told WESH. And skip the red and blue up front.',
          'Follow those rules and you too can drive around Florida looking like a rolling holiday light show. Just maybe start with 500 lights. Working up to '
          '11,000 takes a decade and a very patient alternator.'],
 'sources': [('WESH 2 News', 'https://www.wesh.com/article/clermont-christmas-jeep-citations-lake-county/74681365'),
             ('Hyperlocal Loop', 'https://hyperlocalloop.com/lake-county-sheriffs-office-moves-to-dismiss-christmas-light-citations/')],
 'source_name': 'WESH 2 News',
 'source_url': 'https://www.wesh.com/article/clermont-christmas-jeep-citations-lake-county/74681365'},
{'slug': 'michigan-coast-guard-cutter-suspect-arrested-walking-mackinac-bridge',
 'title': 'Illinois Man Accused of Flooding a Michigan Coast Guard Icebreaker Gets Arrested Again, This Time for Walking the Mackinac Bridge',
 'dek': 'Pedestrians get one day a year on the bridge. Police say he picked a random day in December and accepted a ride from a stranger halfway across.',
 'state': 'Michigan',
 'category': 'Across America',
 'location': 'St. Ignace, Michigan',
 'date': '2026-12-13',
 'emoji': '🌉',
 'color': '#0c4a6e',
 'image_prompt': 'Photorealistic, over-the-top wintry scene on a gigantic green-and-ivory suspension bridge over icy blue water: a lone fictional man in a '
                 'hoodie trudging along the edge of the roadway against the wind while a small sedan slows beside him with the passenger door swung open in '
                 'invitation, steel cables soaring overhead, chunks of ice floating far below, a distant toll plaza ahead with fictional state troopers '
                 'waiting beside patrol cars, gray December sky, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Michigan State Police say a 27-year-old Chicago man was arrested on Dec. 8 after he was seen walking northbound on the Mackinac Bridge, where '
          'pedestrians are banned, and accepted a ride from a passing stranger, the Mining Journal reported. Police say he is the same man accused days '
          'earlier of breaking into the Coast Guard cutter Biscayne Bay and setting off its sprinklers. He faces a felony trespassing charge on a key facility '
          'and is held on $25,000 bond.',
 'body': ['Last week, Michigan introduced us to a man accused of boarding a Coast Guard icebreaker and making it rain on deck. We assumed that was the season '
          'finale. It was not.',
          'Michigan State Police say the same 27-year-old Chicago man was arrested again this week, this time for strolling across the Mackinac Bridge, one of '
          'the longest suspension bridges in the world and a place where walking is very much not allowed.',
          '## The walk',
          'Troopers from the St. Ignace post were called to the bridge around noon on Dec. 8 after a report of a man walking northbound, according to the '
          'Mining Journal. Signs at the bridge entrance prohibit pedestrians and trespassing.',
          'Then came the most Midwestern part of the story. A motorist who did not know him pulled over and offered him a ride across the rest of the span, '
          'and he took it, the Mining Journal reported. Nice people, Michiganders. Maybe a little too nice.',
          'Troopers did not stop the car mid-bridge. Lt. Benjamin Eckola told WCMU they waited until it got close to the toll plaza for safety. He said the '
          "man went peacefully. Where he was trying to go is anybody's guess.",
          '## Why a walk is a felony',
          'The bridge is designated a key facility under Michigan law, which turns trespassing on it into a felony, according to the Mining Journal and WCMU. '
          'He was arraigned in the 89th District Court in Cheboygan, and bond was set at $25,000 cash or surety.',
          'For the record, there is a legal way to walk the Mighty Mac. It is called the annual Labor Day Bridge Walk, and it happens in September, with '
          'thousands of other people, not alone in December.',
          '## Previously, on the Straits of Mackinac',
          'Police say this is the same man accused of breaking windows at a public works building in St. Ignace on the night of Dec. 4 and then getting aboard '
          "the Coast Guard icebreaking tug Biscayne Bay, where the ship's sprinkler system was set off. Early reports of a fire were wrong: there was no fire, "
          'but crews are still assessing water damage, WCMU reported.',
          'The Coast Guard says it is investigating him for possible federal crimes. He is due back in Mackinac County court on Dec. 17, according to WCMU.',
          '## The Florida angle',
          'Florida has a long and proud tradition of people walking where they should not, on interstates, runways and the occasional causeway. But a '
          'five-mile bridge over icy water in December, followed by hitchhiking with the first friendly stranger? That is a level of commitment usually '
          'reserved for Florida Man himself.',
          'He is presumed innocent until proven guilty in court. And if you ever find yourself on the Mackinac Bridge on foot, take the ride. Just know that '
          'troopers will be waiting at the toll booth.'],
 'sources': [('The Mining Journal', 'https://www.miningjournal.net/news/front-page-news/2026/12/chicago-man-arrested-after-trespassing-on-mackinac-bridge'),
             ('WCMU Public Media', 'https://www.wcmu.org/local-regional-news/2026-12-10/man-arrested-for-walking-on-mackinac-bridge')],
 'source_name': 'The Mining Journal',
 'source_url': 'https://www.miningjournal.net/news/front-page-news/2026/12/chicago-man-arrested-after-trespassing-on-mackinac-bridge'},
{'slug': 'tesla-cybercab-held-hostage-by-cat-miami-musk-improvements-coming',
 'title': "Tesla's Driverless Cybercab Meets Its First Miami Obstacle: A Cat Who Would Not Move",
 'dek': 'Two hundred robotaxis, a $5 launch fare and zero steering wheels. The cat was not impressed. Elon Musk replied with a laughing emoji.',
 'category': 'Wild Florida',
 'location': 'Miami, Miami-Dade County',
 'date': '2026-12-13',
 'emoji': '🐈',
 'color': '#1e293b',
 'image_prompt': 'Photorealistic, over-the-top scene on a narrow, leafy Miami side street at golden hour: a sleek futuristic two-seat silver robotaxi with no '
                 'steering wheel stopped dead in the road, its headlights glowing, while a smug orange tabby cat sits perfectly upright in the middle of the '
                 'street directly in front of the bumper, staring it down like a gunslinger, a couple of curious roosters strutting on the sidewalk, a '
                 'fictional young passenger inside pressing his palms to the glass in disbelief, an old sedan honking behind, cinematic movie-still lighting, '
                 'vivid Florida color, invented fictional people only, no logos, no readable text',
 'quick': 'Tesla began driverless Cybercab rides in Miami on Dec. 10, and within about a day a rider posted video of his Cybercab stopped on SW 13th Avenue '
          'because a cat sat in its path and refused to move, Teslarati reported. He joked in his caption that the Cybercab was being held hostage by a cat. '
          'Elon Musk replied with a laughing emoji and "Improvements are coming."',
 'body': ['Miami has seen everything on its roads. Iguanas falling out of trees. Roosters with right-of-way. Thirty Waymos at one driveway at 2 a.m. And now, '
          'a robotaxi with no steering wheel losing a staring contest to a house cat.',
          "Tesla launched its Cybercab ride service in Miami on Thursday, Dec. 10, NBC 6 reported. By that night, one rider's trip had become a hostage "
          'situation, according to Teslarati. The hostage taker weighed maybe ten pounds.',
          '## The standoff',
          'Rider Dylan Barket posted video of his two-seat Cybercab stopped on a narrow street, which he later said was SW 13th Avenue. A cat was sitting in '
          "the car's path and was not going anywhere. His caption declared the Cybercab a hostage of the cat, Teslarati reported.",
          'Somebody honked. It was not the Cybercab. Teslarati noted the horn came from the human driver stuck behind it, which is the most Miami detail in '
          'this entire story.',
          'Barket did not get out to shoo the cat, according to Teslarati, because he was not sure whether opening the door would end his ride, and he was '
          'only a few minutes from where he was going. Experts agree: never negotiate with a cat. You will lose.',
          '## The neighborhood',
          'In replies, Barket said the street also has chickens, and that roosters sometimes refuse to move until a car inches toward them, Teslarati '
          'reported. So the Cybercab did not wander into a quiet cul-de-sac. It wandered into a livestock zone with a feline bouncer.',
          '## The boss weighs in',
          'Elon Musk replied to the video on Saturday with a laughing emoji and three words: "Improvements are coming." Teslarati said he did not explain what '
          "would change or when. Tesla's Robotaxi account had not commented.",
          'In fairness to the car, it did exactly what you want a two-ton robot to do when a cat is in the road: nothing. Shortly before the Miami clip, a '
          'Dallas rider credited his Cybercab with braking for a black cat at night, and Musk said Tesla worked hard to make sure its robotaxis do not run '
          'over pets, according to Teslarati.',
          '## The fine print',
          'The Cybercab has no steering wheel or pedals, seats two on a bench seat, and launched with $5 rides across parts of Miami-Dade including Wynwood, '
          'Miami Beach, Doral and parts of Hialeah and South Miami, NBC 6 reported. More than 200 are operating in the county, and Tesla says it hopes to add '
          'trips between cities like Miami and Orlando next year.',
          'Miami is the first city outside Texas to get Cybercab rides, according to Teslarati. Welcome to Florida, Cybercab. The cat was here first.',
          'If you see a cat holding a robotaxi hostage, do not call 911. Just wait. It will leave when it is ready, and not one second sooner.'],
 'sources': [('Teslarati', 'https://www.teslarati.com/tesla-cybercab-cat-miami-elon-musk/'),
             ('NBC 6 South Florida', 'https://www.nbcmiami.com/news/local/tesla-launches-cybercab-service-in-miami-with-5-rides/3899184/')],
 'source_name': 'Teslarati',
 'source_url': 'https://www.teslarati.com/tesla-cybercab-cat-miami-elon-musk/'},
{'slug': 'polk-dui-church-parking-lot-dont-kill-my-dog-threatened-deputies',
 'title': 'Florida Man Found Passed Out in a Closed Church Lot at 2 a.m. Yells "Don\'t Kill My Dog!" The Dog Was Fine',
 'dek': "Deputies say he blew a .142 and threatened to kill them. The dog, the calmest one there, went home with the car's owner.",
 'category': 'Florida Man',
 'location': 'Winter Haven area, Polk County',
 'date': '2026-12-13',
 'emoji': '🐕',
 'color': '#4c1d95',
 'image_prompt': 'Photorealistic, over-the-top night scene in the empty parking lot of a small white Florida country church under a single orange sodium '
                 "streetlight: a dented sedan parked crooked across two spaces with its dome light on, two fictional sheriff's deputies with flashlights "
                 'standing at the driver door, and in the passenger seat a perfectly calm, sleepy-eyed golden mutt sitting upright like the most reasonable '
                 'one present, palm trees and a dark highway in the background, red and blue lights washing over the church wall, cinematic movie-still '
                 'lighting, invented fictional people only, no logos, no readable text',
 'quick': 'Polk County deputies say they found a 39-year-old Haines City man passed out behind the wheel in the parking lot of a closed church east of Winter '
          'Haven around 2:18 a.m. Thursday, Dec. 10, with a dog in the car. When they asked him to step away, he yelled "Don\'t kill my dog!" and threatened '
          'them, the Tampa Free Press reported. He blew a .142 and faces charges of threatening a public servant, DUI, and loitering or prowling.',
 'body': ['There are many good reasons to be in a church parking lot. Sunday service. A potluck. Bingo. At 2:18 on a Thursday morning, asleep behind the '
          'wheel, with your dog riding shotgun? Polk County deputies say that one is harder to explain.',
          "It happened Thursday, Dec. 10, east of Winter Haven, according to the Polk County Sheriff's Office, as reported by the Tampa Free Press. By "
          'sunrise, a 39-year-old Haines City man was facing a felony, and the only one at the scene with a clean record was the dog.',
          '## The call',
          'Deputies were sent to a report of an unconscious man near U.S. 27 and Waverly Road, according to the Tampa Free Press. They found his vehicle in '
          'the parking lot of Iglesia Bautista Biblica El Faro on County Road 540, with the driver passed out behind the wheel and a dog inside.',
          'Deputies said he had slurred speech and smelled of alcohol.',
          '## The outburst',
          'When deputies asked him to step away from the driver\'s door, the sheriff\'s office says he became belligerent and shouted, "Don\'t kill my dog!" '
          'Nobody was trying to. Deputies say he then clenched his fists and threatened to kill all of them.',
          'They handcuffed him and say they found brass knuckles concealed on him. He told deputies he had only had one drink. Asked why he was parked outside '
          'a closed church in the middle of the night, he said he did not know, according to the report.',
          'Honestly, that is the most relatable thing anybody has said to Polk County deputies all year.',
          '## The numbers',
          "At the Sheriff's Processing Center, his breath tests came back at .142, deputies said. Florida's legal limit is .08, so that is nearly double, or "
          'roughly one drink, if the drink was a Big Gulp.',
          '## The dog',
          "The dog stayed calm the entire time, the Tampa Free Press reported. It was not arrested and was handed over to the vehicle's owner. Somewhere in "
          'Polk County tonight, a good boy is asleep, having handled a stressful situation better than everyone else involved.',
          '## The charges',
          'He faces charges of threatening a public servant, a third-degree felony, plus DUI and loitering or prowling, both misdemeanors. In Florida, a '
          'third-degree felony can carry up to five years in prison.',
          'He is presumed innocent until proven guilty in court. And for the record, deputies never laid a finger on the dog. The dog would like that noted.'],
 'sources': [('Tampa Free Press',
              'https://www.tampafp.com/dont-kill-my-dog-florida-man-accused-of-dui-threatening-polk-county-deputies-in-church-parking-lot/')],
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/dont-kill-my-dog-florida-man-accused-of-dui-threatening-polk-county-deputies-in-church-parking-lot/'},
{'slug': 'throwback-ocala-man-i-like-to-steal-cars-took-deputy-patrol-suv-20-years',
 'title': 'Throwback: Florida Man Warned Deputies "I Like to Steal Cars." Then He Stole Their Patrol SUV',
 'dek': 'Throwback: He told them to lock their doors. One deputy did not. A PIT maneuver and a jury later, he got 20 years.',
 'category': 'Florida Man',
 'location': 'Ocala, Marion County',
 'date': '2026-12-13',
 'emoji': '🚓',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top scene on a sunny Ocala road lined with live oaks and horse-farm fences: a white sheriff patrol SUV with its '
                 'light bar flashing being driven away at speed by a fictional grinning man in a T-shirt, while two fictional deputies in tan uniforms stand '
                 'in a grassy field behind it frozen in disbelief, one holding up an open hand as if to say "we warned ourselves," a second patrol car already '
                 'giving chase with dust flying, cinematic movie-still lighting, vivid Florida color, invented fictional people only, no logos, no readable '
                 'text',
 'quick': 'Throwback: On Oct. 26, 2024, a 41-year-old man found lying in a field in Marion County told deputies to lock their doors because "I like to steal '
          'cars," then jumped into an unlocked patrol SUV with an agency rifle inside and drove off, according to deputies. A PIT maneuver ended the chase. '
          'MotorBiscuit reports that a jury convicted him and a judge sentenced him to 20 years.',
 'body': ['Throwback time. On Oct. 26, 2024, Marion County deputies got one of the most honest warnings in the history of Florida law enforcement. And then, '
          'like the rest of us with a smoke detector chirping, they did not act on it fast enough.',
          'Deputies were called to a report of a suspicious person lying in a field near Southeast 59th Street in Ocala, MotorBiscuit reported, citing the '
          "sheriff's office arrest report. The man told them he needed medical help. Then he gave them some free advice.",
          '## The warning',
          'According to WESH and the arrest report, the 41-year-old told deputies: "You better have your doors locked. I like to steal cars."',
          'That is not a threat so much as a product disclosure. Most criminals keep their hobbies to themselves. This one put it in the terms and conditions.',
          '## The heist',
          "He then ran to the deputies' parked vehicles, climbed into a patrol SUV that had been left unlocked, and drove away, according to deputies. WESH "
          "reported an agency-issued rifle was sitting next to the driver's seat. Somewhere, a deputy felt every hair on his neck stand up at once.",
          'Deputies chased the SUV through Ocala, down South Pine Street and west on 10th Street, WESH reported. A first PIT maneuver attempt did not finish '
          'the job. A second sent the stolen cruiser spinning near State Road 200 and Martin Luther King Jr. Avenue, and deputies surrounded it and took him '
          'into custody. Police1 noted the arrest ended without injury.',
          '## The trial',
          'He was originally charged with grand theft of a motor vehicle, fleeing and eluding, and aggravated battery on a law enforcement officer, WESH '
          'reported. According to MotorBiscuit, the battery count was later dropped, a burglary of an authorized emergency vehicle charge was part of the '
          'case, and a jury convicted him after a one-day trial.',
          "Judge Peter M. Brigham sentenced him to 20 years in prison in December 2025, MotorBiscuit reported, citing court records and the State Attorney's "
          'Office.',
          '## The lesson',
          'Florida has been here before. MotorBiscuit noted a separate February 2024 Marion County case also involving a stolen deputy vehicle. So consider '
          'this your annual reminder, deputies: when a man in a field announces he likes to steal cars, that is not small talk. Lock the car. Then lock it '
          'again.',
          'As for him, he got his ride. It just came with a 20-year round trip.'],
 'sources': [('MotorBiscuit', 'https://www.motorbiscuit.com/florida-man-told-deputies-i-like-to-steal-cars-then-took-their-patrol-suv-he-got-20-years/'),
             ('WESH 2', 'https://www.wesh.com/article/man-stealing-sheriffs-cruiser-marion-county/62742110'),
             ('Police1', 'https://www.police1.com/body-camera/i-like-to-steal-cars-fla-man-warns-deputy-he-might-steal-cruiser-then-steals-cruiser')],
 'source_name': 'MotorBiscuit',
 'source_url': 'https://www.motorbiscuit.com/florida-man-told-deputies-i-like-to-steal-cars-then-took-their-patrol-suv-he-got-20-years/'},
{'slug': 'california-thieves-steal-6-foot-gingerbread-man-brewery-drive-by-taunt',
 'title': "California Thieves Swipe a Brewery's 6-Foot Gingerbread Man, Then Drive Back by With Him Hanging Out the Window",
 'dek': 'His name is Gingy. He has a pink bow tie and gumdrop buttons. He was supposed to be guest of honor at "Whoville After Dark."',
 'category': 'Across America',
 'state': 'California',
 'location': 'San Luis Obispo, California',
 'date': '2026-12-13',
 'emoji': '🍪',
 'color': '#9a3412',
 'image_prompt': 'Photorealistic, over-the-top night scene on a small-town California street outside a rustic brewery with string lights: a beat-up hatchback '
                 'cruising slowly past with a giant six-foot foam gingerbread man with a pink bow tie and colorful gumdrop buttons hanging halfway out the '
                 'rear window, arms flopping in the wind, a fictional young man in a backwards cap leaning out waving, while a fictional brewery security '
                 'guard on the sidewalk throws up his hands, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A group of men walked out of Libertine Brewing Company in San Luis Obispo around 9 p.m. Dec. 9 with "Gingy," a 6-foot Styrofoam gingerbread man, '
          'according to security footage described by the San Luis Obispo Tribune. About 70 minutes later, the group drove past the brewery with Gingy hanging '
          'out a car window, taunting staff. Police were notified, and as of the latest reports, Gingy was still missing.',
 'body': ["Run, run, as fast as you can. You can't catch me, I'm the gingerbread man. Usually that is a nursery rhyme. In San Luis Obispo this week, it was "
          'basically a police report.',
          'On Wednesday night, Dec. 9, someone walked out of Libertine Brewing Company with "Gingy," a 6-foot-tall Styrofoam gingerbread man with a pink bow '
          'tie and gumdrop buttons, according to the San Luis Obispo Tribune, as republished by cleveland.com and Yahoo News.',
          '## The setup',
          'Around 6:30 p.m., a group showed up and flashed out-of-state and military IDs, according to Wisevoter, citing the Tribune. The brewery waived their '
          'cover, even though they did not seem interested in the line dancing going on that night.',
          'Around 9 p.m., security footage shows two men propping a door open, pulling Gingy off the wall and leaving in a waiting vehicle, according to the '
          'reports.',
          '## The victory lap',
          'This is where most thieves would lie low. Instead, about 70 minutes later, the group drove past the brewery with Gingy hanging out of a car window, '
          'taunting the staff, event manager John Pranjic told the Tribune.',
          '"It was a bigger elaborate scheme, not just a funny joke or a prank," Pranjic said, according to Wisevoter. Gingy was designed by Scott Chedester '
          'and Mark Dillon Luna, according to Wisevoter.',
          'Here in Florida we have seen a lot of getaway cars. We have never seen one with the loot waving at the victims.',
          '## The search',
          'The brewery first asked online for Gingy to come home without getting police involved. When that did not work, staff reported the theft to San Luis '
          'Obispo police on Dec. 10, according to the reports. No one had been identified or arrested.',
          'Gingy was supposed to be the guest of honor at the brewery\'s "Whoville After Dark" party on Saturday, Dec. 12. The party went on without him. As '
          'of the latest reports, he had not been recovered, and the brewery said it hopes he makes it home for Christmas.',
          'If you see a 6-foot cookie riding around the Central Coast, he is not on a road trip. He is a hostage. Bring him back, and nobody gets dunked in '
          'milk.'],
 'sources': [('San Luis Obispo Tribune via Yahoo News', 'https://www.yahoo.com/news/articles/california-brewery-giant-christmas-decoration-215755915.html'),
             ('Wisevoter', 'https://wisevoter.com/world/us/ca/san-luis-obispo/2026/12/11/gingerbread-man-stolen-san-luis-obispo-brewery')],
 'source_name': 'San Luis Obispo Tribune via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/articles/california-brewery-giant-christmas-decoration-215755915.html'},
{'slug': 'texas-kangaroo-named-jack-hops-loose-through-harris-county-neighborhood',
 'title': 'Texas Kangaroo Named Jack Goes for a Hop Through a Houston-Area Neighborhood. Deputies Give Chase',
 'dek': 'Constables say kangaroo wrangling was not covered at the academy. Jack went home, and no kangaroos were booked into jail.',
 'category': 'Across America',
 'state': 'Texas',
 'location': 'Spring, Texas',
 'date': '2026-12-13',
 'emoji': '🦘',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top suburban Texas street scene in bright afternoon light: a tall red kangaroo mid-hop down the middle of a tidy '
                 "cul-de-sac lined with brick homes and inflatable Christmas decorations, two fictional sheriff's deputies in tan uniforms jogging behind it "
                 'with arms wide like they are herding a runaway calf, patrol SUVs with lights flashing parked at angles, neighbors filming from driveways, '
                 'cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': "Harris County Precinct 4 constable's deputies were called to the 22300 block of Highlandgate Drive in the Spring area after reports of a kangaroo "
          'hopping through a neighborhood, CBS Austin reported. The kangaroo, named Jack, was reunited with his owner. The office joked that no kangaroos were '
          'booked into the Harris County Jail.',
 'body': ['In Florida, the loose animals in our neighborhoods are mostly reptiles, and they do not hop. Texas, it turns out, has upgraded to marsupials.',
          "Deputies with the Harris County Precinct 4 Constable's Office were called this week to reports of a kangaroo hopping through a neighborhood in the "
          'Spring area north of Houston, KBTX and CBS Austin reported.',
          '## The suspect',
          'His name is Jack, according to CBS Austin and UPI. He was spotted in the 22300 block of Highlandgate Drive. The office posted a photo of the '
          'kangaroo standing in the street next to patrol vehicles with their lights flashing, KBTX reported.',
          'The reports did not say how Jack got out. The first rule of kangaroo ownership is apparently the same as the first rule of HOA living: something '
          'will always find a way over the fence.',
          '## The response',
          "The constable's office leaned all the way into it. Its post bragged that deputies are trained to handle just about anything, then admitted that "
          'kangaroo wrangling was not part of the academy curriculum, according to KBTX.',
          'Deputies helped reunite Jack with his owner, CBS Austin reported. The office added that "no kangaroos were booked into the Harris County Jail" and '
          'suggested Jack set up a ride-along next time.',
          '## The verdict',
          'No charges, no injuries, no paperwork. Jack is home. Florida remains proud of its iguanas, which fall out of trees, and its pythons, which never go '
          'home. But we have to admit it: a kangaroo named Jack bouncing down a cul-de-sac is a strong entry. Texas, you are on the board.'],
 'sources': [('CBS Austin', 'https://cbsaustin.com/news/local/loose-kangaroo-reunited-with-owner-after-hopping-through-harris-county-neighborhood'),
             ('KBTX', 'https://www.kbtx.com/2026/12/11/kangaroo-loose-draws-deputies-harris-county-neighborhood/'),
             ('UPI', 'https://www.upi.com/Odd_News/2026/12/11/harris-county-houston-kangaroo/8931797008927/')],
 'source_name': 'CBS Austin',
 'source_url': 'https://cbsaustin.com/news/local/loose-kangaroo-reunited-with-owner-after-hopping-through-harris-county-neighborhood'},
{'slug': 'pompano-beach-hamster-wheel-man-624-day-ocean-crossing-taiwan-to-florida',
 'title': "Florida's 'Hamster Wheel' Man Is Back. This Time He Wants to Run From Taiwan to Florida. It Takes 624 Days",
 'dek': 'The Coast Guard has turned him back four times off the U.S. coast. So the Pompano Beach runner moved his launch to the other side of the planet.',
 'category': 'Florida Man',
 'location': 'Pompano Beach, Broward County',
 'date': '2026-12-12',
 'emoji': '🐹',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top scene on a choppy blue open ocean at sunrise: a fictional determined middle-aged runner in a sweatband jogging '
                 'inside a giant clear plastic drum-shaped paddle wheel, the wheel mounted in a metal frame floating on two huge rings of bright orange buoys, '
                 'small solar panels and a satellite dish bolted on top, a hammock and stacked jugs of water strapped inside, a massive cargo ship looming far '
                 'behind and a curious seagull perched on the frame, spray flying, cinematic movie-still lighting, invented fictional people only, no logos, '
                 'no readable text',
 'quick': 'Reza Baluchi, a 54-year-old long-distance runner from Pompano Beach known as "Captain Bubble," plans to leave Taiwan as soon as Dec. 19 in a '
          'pedal-powered floating wheel and run it all the way back to Florida, a trip he expects to take 624 days, USA Today reported. His last big attempt, '
          'in 2023, ended with the Coast Guard stopping him off Georgia and federal charges he resolved with a pretrial diversion deal. His first try from '
          'Taiwan, in late October, ended against a breakwater.',
 'body': ['Most Floridians who want to see the world book a cruise out of Port Canaveral. Reza Baluchi wants to run home from Taiwan. On water. Inside a giant '
          'wheel.',
          'The Pompano Beach runner, 54, who goes by "Captain Bubble," is preparing a 624-day, human-powered ocean crossing from Taiwan back to Florida, with '
          'a tentative start date of Dec. 19, USA Today reported this week. The only engine is his own two feet.',
          '## The vessel',
          'His new craft is called Bubble 360°. According to USA Today, it is about 12 feet long, with a 7-foot-high chamber inside, and weighs just over '
          '3,000 pounds fully loaded. A drum works as a paddle wheel inside a metal frame, and the whole thing floats on two rings of fender buoys.',
          'He told the paper it cost about $100,000 to build and outfit. It was built by a Taiwanese company, Haifeng Precision Co., with help from a local '
          'supporter who found sponsors.',
          'The gear list reads like a hurricane-prep run at Publix that got out of hand: solar panels, Starlink, a transponder, batteries, a rudder, a small '
          "anchor and survival suits. For food and water, USA Today listed 120 liters of water, a rainwater filter, a year's worth of homemade energy bars, "
          'beef jerky, energy drinks and canned tuna. He plans to catch fish and sleep in a covered hammock.',
          '## The route',
          'The plan, as described to USA Today: leave Taiwan, pass Malaysia, cross the Indian Ocean, go through the Mediterranean and then cross the Atlantic '
          'to Florida. He hopes to average about 30 miles a day and never touch land. A shipping company has offered to tow him 12 miles offshore to get past '
          'the coastal currents.',
          'He says the trip is meant to raise awareness of hardships Iranians face and raise money for first responders and the homeless. His message is '
          'simple. "If you have a dream, you chase your dream," he told USA Today.',
          '## The history',
          'This is not his first lap. Baluchi tried to reach Bermuda in 2014 and again in 2016, and the Coast Guard stopped him both times. In 2021 he tried '
          'to ride the Gulf Stream to New York and wound up back on a Florida beach.',
          'In August 2023, he was spotted in his wheel about 70 nautical miles off Tybee Island, Georgia, as Hurricane Franklin churned offshore. He said he '
          'was headed for London. CBS News Miami reported that the standoff with the Coast Guard lasted days, and that he threatened to set off a bomb before '
          'admitting he had none.',
          'He was charged federally with obstructing a boarding and violating a Coast Guard captain of the port order. According to USA Today, he agreed to a '
          'yearlong pretrial diversion deal that barred more voyages and building another vessel, and the government destroyed his first hydropod. The year is '
          'up. The wheel is back.',
          '## The test run',
          'The Taiwan chapter has already had one splashdown. In late October, after being towed into the Taiwan Strait, the craft sat too low in the water, '
          'and wind and currents pushed it onto a rocky breakwater, USA Today reported. He rebuilt it with better steering and more flotation.',
          'Experts are not exactly lining up to cheer. A veteran sailor quoted by USA Today said he was not sure how it would handle high seas, and the paper '
          'listed the risks: breakdowns, ship traffic, exposure, storms and military vessels in the South China Sea. The U.S. Coast Guard has called his past '
          'trips "manifestly unsafe" for him and for rescuers.',
          '## Meanwhile, on TV',
          'His saga is famous enough that HBO\'s "It\'s Florida, Man" built an episode around it, titled "Hamster Wheel," with Mo Amer playing Baluchi and '
          'Patton Oswalt as a Coast Guard officer, according to USA Today.',
          'So here is where things stand: the Coast Guard turned him back off Bermuda, off New York and off Georgia, so he moved the starting line to the '
          'other side of the planet. If all goes to plan, he will jog up to a Florida beach sometime in 2028, sunburned, out of beef jerky and still, '
          'technically, running.'],
 'sources': [('USA Today via Yahoo News', 'https://www.yahoo.com/news/us/articles/why-florida-man-wants-cross-100620214.html'),
             ('CBS News Miami', 'https://www.cbsnews.com/miami/news/florida-man-charged-for-attempting-to-cross-atlantic-in-giant-hamster-wheel/'),
             ('Wisevoter', 'https://wisevoter.com/world/2026/12/11/reza-baluchi-624-day-ocean-crossing')],
 'source_name': 'USA Today via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/us/articles/why-florida-man-wants-cross-100620214.html'},
{'slug': 'davie-pantsless-woman-tries-to-get-into-strangers-lexus-dui-285',
 'title': "Florida Woman With No Pants Tries to Climb Into a Stranger's Lexus. Her Breath Test: .285",
 'dek': 'The Lexus driver had locked all four doors. Police say she slipped her handcuffs later, which is more than she managed with the Lexus.',
 'category': 'Florida Woman',
 'location': 'Davie, Broward County',
 'date': '2026-12-12',
 'emoji': '🚗',
 'color': '#7c2d12',
 'image_prompt': 'Photorealistic, over-the-top night scene in a brightly lit Florida strip-plaza parking lot with palm trees and neon storefront glow: a shiny black '
                 'luxury sedan with all its doors locked and a wide-eyed fictional middle-aged man gripping the steering wheel inside, while a fictional woman wrapped '
                 'from the waist down in a hastily tied beach towel tugs with both hands on the driver door handle, a small gray hatchback parked crookedly one car '
                 'length ahead with its headlights on and driver door flung open, police lights beginning to flash in the distance, cinematic movie-still lighting, '
                 'invented fictional people only, no logos, no readable text',
 'quick': 'Davie police say a 31-year-old Hollywood woman, nude from the waist down, jumped out of a gray Kia in the Pine Island Plaza parking lot on the night of Dec. '
          "8, banged on a stranger's locked Lexus and yanked on its door handles. She later blew .280 and .285 on breath tests, according to an arrest affidavit "
          'reported by Guessing Headlights and WPLG Local 10. She faces six charges, including burglary of an occupied conveyance and DUI with a blood alcohol level '
          'above .15.',
 'body': ['Every Florida driver knows the parking-lot rules. Watch for runaway carts. Watch for the guy backing out without looking. And, as one Davie man learned this '
          'week, watch for a woman with no pants trying to get into your car.',
          'It happened on the night of Tuesday, Dec. 8, in the parking lot of Pine Island Plaza in Davie, according to an arrest affidavit obtained by Guessing '
          'Headlights and also reported by WPLG Local 10. By the end of it, police had a pantsless driver, a pair of breath tests north of .28 and a set of handcuffs '
          'that did not stay on.',
          '## The approach',
          'The driver of a black Lexus told police that a gray Kia "floored it" toward him in the lot. A woman got out. She was, in the words of the affidavit as '
          'reported, nude from the waist down.',
          "She banged on his window, opened and slammed a rear door on that side, then pulled hard on the driver's door handle, police said. The driver had locked all "
          'four doors.',
          'Experts agree: in Florida, "lock your doors" is not paranoia. It is a lifestyle.',
          '## The field sobriety tests',
          'When officers arrived, the 31-year-old Hollywood woman was back in her 2024 Kia with the ignition on, parked about one car length in front of the Lexus, '
          'according to the report.',
          'The officer wrote that she talked at length without answering his questions, smelled strongly of alcohol and leaned on a police vehicle to stay upright. On '
          'the walk-and-turn test, he said, she missed heel-to-toe on every step and took 17 steps on the way back instead of nine. On the one-leg stand, police said, '
          'she rose up on her toes, and neither foot ever left the pavement. That is technically a two-leg stand.',
          '## The handcuffs',
          'She was arrested for DUI at 12:03 a.m. on Dec. 9 and placed in the back of a police car. Then, police say, she slipped out of her handcuffs. When told to get '
          'out, she refused and pulled away several times before the officer took her to the ground and cuffed her again after a brief struggle.',
          'A search of the Kia turned up two brown cigarettes that smelled of burnt cannabis and field-tested positive, weighing 1.60 grams together, according to the '
          'report.',
          "At the station, her breath samples came back at .280 and then .285, Davie police said. Florida's legal limit is .08. That is roughly three and a half times "
          'the limit, or, in Publix terms, the entire deli line ahead of you.',
          '## The charges',
          'Jail records list six charges: unarmed burglary of an occupied conveyance (for the Lexus encounter), resisting an officer without violence, indecent public '
          'nudity, possession of 20 grams or less of cannabis, DUI, and DUI with a blood alcohol level above .15. Under Florida law, burglary of an occupied conveyance '
          'is a second-degree felony.',
          'Bond on the burglary charge was listed at $1,000 plus pretrial release; the other charges showed pretrial release with no money bond, according to the '
          'report.',
          'She is presumed innocent until proven guilty. The Lexus driver, meanwhile, has earned the right to tell this story at every Thanksgiving for the rest of his '
          'life, and to never, ever unlock his doors in a plaza parking lot again.'],
 'sources': [('Guessing Headlights via AOL', 'https://www.aol.com/articles/florida-woman-tried-stranger-lexus-200155000.html'),
             ('WPLG Local 10', 'https://www.local10.com/news/local/2026/12/09/davie-driver-encounters-pantsless-woman-trying-to-enter-his-lexus-police-say/')],
 'source_name': 'Guessing Headlights via AOL',
 'source_url': 'https://www.aol.com/articles/florida-woman-tried-stranger-lexus-200155000.html'},
{'slug': 'nassau-county-pond-78-pound-blue-catfish-florida-state-record',
 'title': 'A 78-Pound Blue Catfish Came Out of a Nassau County Pond. It Broke a Record Set Just 10 Months Ago',
 'dek': "Florida's blue catfish record has now fallen twice in one year. The latest giant did not come from a mighty river. It came from a pond near Hilliard.",
 'category': 'Wild Florida',
 'location': 'Hilliard, Nassau County',
 'date': '2026-12-12',
 'emoji': '🐟',
 'color': '#1e40af',
 'image_prompt': 'Photorealistic, over-the-top scene at a quiet North Florida pond ringed with pine trees and Spanish moss at golden hour: a fictional grinning angler '
                 'in a ball cap and fishing shirt straining to lift an absolutely enormous blue-gray catfish with long whiskers that stretches nearly the length of his '
                 'body, a bent fishing rod and tackle box on the grassy bank, a small wooden dock and a curious heron watching, water splashing dramatically, cinematic '
                 'movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'Angler Thomas Etheridge reeled in a 78-pound, 5-ounce blue catfish from a pond near Hilliard in Nassau County on Nov. 20, and the Florida Fish and Wildlife '
          'Conservation Commission certified it this month as the new state record for the species on rod and reel, Action News Jax and WCTV reported. It beats a '
          '73.6-pound fish certified in February. Blue catfish are not native to Florida, and the FWC encourages anglers to catch, keep and eat them.',
 'body': ['Somewhere near Hilliard, there is a pond. It does not look like a record book. It looks like a place you would take a folding chair and a cooler. And on Nov. '
          '20, it gave up a catfish roughly the weight of a fourth grader.',
          'Angler Thomas Etheridge landed a 78-pound, 5-ounce blue catfish on rod and reel from that Nassau County pond, according to Action News Jax. The Florida Fish '
          'and Wildlife Conservation Commission certified it in December as the new Florida record for the largest blue catfish caught on rod and reel.',
          '## A record with a short shelf life',
          'Here is the part that should worry every catfish record holder in the state: the mark he broke was barely 10 months old.',
          'The previous record, a 73.6-pound blue catfish, came out of the Suwannee River in Dixie County on Feb. 21, 2026, and was certified by the FWC that spring, '
          'FOX 13 reported at the time. That fish measured 48.5 inches long with a 36.75-inch girth. It had replaced a 69.5-pound blue cat caught in 2015 in the '
          'Choctawhatchee River in Washington County.',
          'So in one calendar year, the record went from a famous river to a different famous river to, apparently, a pond. Somebody check the retention ponds at the '
          'Publix.',
          '## How a record gets certified',
          'You cannot just put a fish on the bathroom scale and call Tallahassee. For a state record, the FWC says an agency employee has to witness the official '
          'weigh-in on a certified scale and take measurements, and for species other than largemouth bass, an FWC fisheries biologist must inspect the fish in person '
          'to confirm what it is.',
          '## The catfish that should not be here',
          'Blue catfish are not native to Florida. The FWC encourages anglers to catch, keep and eat nonnative fish to help keep their numbers in check, and says most '
          'nonnative fish make excellent table fare, according to Action News Jax.',
          'The agency also reminds anglers that it is illegal to release aquarium fish into the wild or to move nonnative fish from one water body to another, because '
          'they can harm native fish and ecosystems.',
          'In other words, the official state position on a 78-pound invasive catfish is: congratulations, now fire up the fryer.',
          '## What happens next',
          "Etheridge's name now sits at the top of the blue catfish list on the FWC's state records page. Given how 2026 went, he may want to enjoy it quickly. At this "
          'rate, the next record will be pulled out of a birdbath in Yulee.'],
 'sources': [('Action News Jax', 'https://www.actionnewsjax.com/news/local/nassau-county-angler-lands-new-florida-state-record-blue-catfish/QOJXHC4YJVEGFKONUMROBDOK3A/'),
             ('WCTV', 'https://www.wctv.tv/2026/12/11/florida-angler-sets-new-state-record-fwc-says/'),
             ('FOX 13 Tampa Bay (previous record)', 'https://www.fox13news.com/news/cats-out-bag-record-blue-catfish-makes-florida-history')],
 'source_name': 'Action News Jax',
 'source_url': 'https://www.actionnewsjax.com/news/local/nassau-county-angler-lands-new-florida-state-record-blue-catfish/QOJXHC4YJVEGFKONUMROBDOK3A/'},
{'slug': 'jacksonville-beach-cotton-swab-cell-tower-pier',
 'title': "A Giant 'Cotton Swab' Just Sprouted Near the Jacksonville Beach Pier. It's a Cell Tower",
 'dek': 'Residents guessed alien apartment and drone deterrent. The mayor confirmed it is cell service, and says state law keeps the city from doing anything about it.',
 'category': 'Wild Florida',
 'location': 'Jacksonville Beach, Duval County',
 'date': '2026-12-12',
 'emoji': '📡',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top daytime scene on a sunny Florida beach-town street corner near a fishing pier: a tall, skinny white pole with a fat '
                 'rounded cylinder on top that looks exactly like a giant cotton swab towering over a casual beach bar with surfboards leaning outside, fictional '
                 'beachgoers in flip-flops and sunglasses stopping to stare up at it, one pointing, one tilting his head in confusion, seagulls circling the top, bright '
                 'blue sky and ocean in the background, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A new cell phone tower shaped like a giant cotton swab popped up this week near the Jacksonville Beach pier, at 1st Street and 5th Avenue North by the Flask '
          '& Cannon, First Coast News reported. Mayor Chris Hoffman confirmed it is a cell tower and said there has been citizen concern, but state law keeps the city '
          'from acting on the towers. A similar one has appeared at Hodges Boulevard and Atlantic Boulevard.',
 'body': ["Jacksonville Beach has sand, surf, a pier and, as of this week, what appears to be the world's largest Q-tip.",
          'A tall pole topped with a rounded cylinder went up near the Jacksonville Beach pier, at 1st Street and 5th Avenue North at the base of the Flask & Cannon, '
          "First Coast News reported. Beachgoers took one look at it and reached the same conclusion: somebody planted a cotton swab big enough to clean a giant's ears.",
          '## What is it?',
          'It is a cell phone tower. Jacksonville Beach Mayor Chris Hoffman confirmed it, according to First Coast News.',
          'That did not stop the theories. Residents floated other possibilities to the station, including an "alien apartment" and a drone deterrent. Passersby called '
          'it odd, jarring and unusual. One said they were glad they could not see everything that is floating around in the air. Another joked that maybe the tower '
          'would finally bring the Jaguars a Super Bowl.',
          'Mock-serious note for the record: there is no evidence the swab has any effect on NFL playoff outcomes. There is also no evidence it does not.',
          '## Not the only one',
          'The beach swab has a sibling. First Coast News reported that a similar tower appeared at Hodges Boulevard and Atlantic Boulevard. So if you thought you were '
          'seeing double on your commute, you were not. Northeast Florida is apparently getting a matching set.',
          '## Can the city do anything?',
          'Not much, according to the mayor. Hoffman said there has been "citizen concern," but state laws prevent the city from taking action on the towers, First '
          'Coast News reported.',
          'Which leaves Jacksonville Beach in a very Florida position: a beach town that can regulate your umbrella, your dog and your beach bonfire, staring up at a '
          'two-story swab it cannot touch.',
          '## The upside',
          'To be fair to the swab, it has a job, and that job is better cell service near one of the busiest stretches of beach in Duval County. The next time you are '
          'trying to post a pier sunset and your bars actually show up, you will know who to thank.',
          'Just do not try to use it. It is not that kind of cotton swab.'],
 'sources': [('First Coast News via Yahoo News', 'https://www.yahoo.com/news/articles/cotton-swab-shaped-cell-phone-004308994.html'),
             ('First Coast News',
              'https://www.firstcoastnews.com/article/news/community/cell-phone-tower-pops-up-jacksonville-beach/77-029de949-8030-4ffe-a650-e1975b220cfc')],
 'source_name': 'First Coast News',
 'source_url': 'https://www.firstcoastnews.com/article/news/community/cell-phone-tower-pops-up-jacksonville-beach/77-029de949-8030-4ffe-a650-e1975b220cfc'},
{'slug': 'new-mexico-man-accused-claiming-federal-judge-wiped-out-car-loan',
 'title': 'New Mexico Man Accused of Telling His Credit Union a Federal Judge Wiped Out His Car Loan',
 'dek': 'Prosecutors say no judge did. Now the man with a prior counterfeiting conviction faces up to 30 years, which is a lot longer than most car loans.',
 'category': 'Across America',
 'state': 'New Mexico',
 'location': 'Cochiti, New Mexico',
 'date': '2026-12-12',
 'emoji': '⚖️',
 'color': '#334155',
 'image_prompt': 'Photorealistic, over-the-top scene inside a bright, ordinary credit union branch office with a teller counter and potted plants: a fictional man in a '
                 "slightly-too-large black judge's robe over a hoodie proudly slapping an official-looking document with a big gold seal on the counter, a gavel "
                 'sticking out of his back pocket, while a fictional loan officer peers over her reading glasses with deep skepticism, a dusty pickup truck visible '
                 'through the front window, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A 40-year-old Cochiti, New Mexico, man is charged with fraud and identity theft after federal prosecutors say he told Nusenda Federal Credit Union in '
          'February 2026 that a federal district judge had ordered his auto loan cleared, KRQE and Moneywise reported. Prosecutors say no such order existed and that he '
          "also used another person's identifying information. He faces up to 30 years in prison if convicted.",
 'body': ['Everybody has fantasized about a car payment simply disappearing. A federal indictment says one New Mexico man tried to make it happen by bringing in a '
          'judge. A judge who, prosecutors say, never actually said anything.',
          'The U.S. Attorney\'s Office for the District of New Mexico has charged a 40-year-old Cochiti man with fraud and identity theft in what it calls "an alleged '
          'scheme to eliminate an outstanding auto loan by falsely claiming it had been discharged by court order," Moneywise reported. KRQE first reported the case.',
          '## The pitch',
          'According to the indictment, in February 2026 the man told Nusenda Federal Credit Union that a federal district judge had ordered his outstanding auto loan '
          "debt cleared. Prosecutors say that was false, and that he also used another person's identifying information as part of the scheme.",
          'For the record, federal judges do have a lot of power. "Personally cancels your truck note" is not usually how it gets used.',
          '## The charges',
          'He faces two counts of making false statements to a financial institution and two counts of aggravated identity theft, Moneywise reported. Prosecutors say '
          'the charges carry up to 30 years in prison plus five years of supervised release. The FBI and the U.S. Marshals Service investigated, according to the '
          'report.',
          '## A familiar line of work',
          'This is not his first federal case involving paperwork that was not what it claimed to be. In 2016, he was convicted of being a felon in possession of '
          'firearms and of federal counterfeiting offenses and was sentenced to 84 months, according to Moneywise. He later served six months in 2024 and 12 months in '
          '2025 for supervised release violations.',
          'The reports did not say how the credit union figured it out, how much was owed on the loan, or which judge was supposedly involved. Neither the U.S. '
          "Attorney's Office nor the Marshals Service responded to Moneywise's requests for comment.",
          '## Florida, take notes',
          "Down here, we usually see people try to beat a car loan the old-fashioned way: by hiding the car in a cousin's garage in Hialeah. Inventing a federal court "
          'order is a bold, paperwork-forward approach. It is also, prosecutors would like everyone to know, a crime.',
          'He is presumed innocent until proven guilty. If he wants his debt erased by a federal judge, he will now have the chance to meet a real one.'],
 'sources': [('Moneywise', 'https://moneywise.com/news/top-stories/new-mexico-man-impersonating-judge-auto-loan-fraud-prison'),
             ('KRQE via Yahoo News', 'https://www.yahoo.com/news/us/articles/cochiti-man-accused-impersonating-judge-214654312.html')],
 'source_name': 'Moneywise',
 'source_url': 'https://moneywise.com/news/top-stories/new-mexico-man-impersonating-judge-auto-loan-fraud-prison'},
{'slug': 'arizona-artist-fake-speed-cameras-carefree-street',
 'title': 'Arizona Man Fed Up With Speeders Builds His Own Fake Speed Cameras. The Town Wants Them Gone',
 'dek': 'The first one got vandalized three times. He built a second. Carefree officials put up a "Hidden Driveway" sign and politely asked him to take the cameras '
        'down.',
 'category': 'Across America',
 'state': 'Arizona',
 'location': 'Carefree, Arizona',
 'date': '2026-12-12',
 'emoji': '📸',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top scene on a winding desert road lined with saguaro cactuses and boulders in golden afternoon light: a homemade gray box '
                 "mounted on a pole at the edge of a desert home's front yard, styled to look like an official traffic speed camera with a big lens, a fictional artist "
                 'in a paint-splattered shirt standing beside it with arms crossed and a proud grin, a fictional sports car slamming on its brakes in a cloud of dust, a '
                 'pickup driver behind it ducking low, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'Artist Sam Rodriguez put up two fake speed cameras on his property along Stagecoach Pass in Carefree, Arizona, to slow drivers on the 25 mph road, AZFamily '
          'reported. The first went up in May and was vandalized three times. The town says it has no automated speed cameras, installed "Hidden Driveway" warning '
          'signs, and asked homeowners to remove the privately installed camera displays.',
 'body': ['Some people complain about speeders at the HOA meeting. Some people write a sternly worded post on Nextdoor. And one Arizona artist built his own speed '
          'cameras.',
          'Sam Rodriguez has lived on Stagecoach Pass in Carefree, Arizona, with his wife for nine years, and for seven of them, he says, they have dealt with speeding '
          'drivers and car haulers on their residential road, AZFamily reported. The posted limit is 25 mph, and signs tell trucks to stay off it. Rodriguez says '
          'drivers ignore both and go "60, 70 miles an hour," though he admitted he has no device to clock them.',
          '## The cameras',
          'So he made two fake photo radar devices and put them on his property. The town describes them as a "cardboard camera display." They do not take pictures. '
          'They do not issue tickets. Their only job is to make a driver think a real camera is watching, Guessing Headlights reported.',
          "The first one went up in May. It was vandalized three times, according to AZFamily. A few weeks before the station's Dec. 8 report, Rodriguez added a second "
          'one.',
          'He told the station the devices had been "working really good." There was no before-and-after speed data to back that up, which means the most accurate '
          'review so far comes from the vandals, who clearly felt something.',
          '## The town weighs in',
          "The Town of Carefree says it has no automated speed cameras and that the Maricopa County Sheriff's Office handles speed enforcement, AZFamily reported. The "
          'town said it installed "Hidden Driveway" warning signs at its own expense and asked homeowners to remove their privately installed signs and camera displays. '
          'Officials acknowledged the displays are on private property.',
          'Rodriguez also built a second exit from his home to make it easier to pull out of the driveway, according to the report. That is commitment.',
          '## The internet votes',
          'Some YouTube commenters cheered the idea, Guessing Headlights reported. Another pointed out the obvious flaw in the plan: telling the evening news that your '
          'speed cameras are fake.',
          '## A note from Florida',
          'Florida drivers would like Carefree to know that a cardboard camera would last about four minutes on I-4 before someone tried to fight it. Still, there is '
          'something deeply relatable about a man so tired of traffic that he went full arts-and-crafts on it.',
          'No word yet on whether the cameras are coming down. For now, the drivers on Stagecoach Pass have a choice: slow down, or keep wondering.'],
 'sources': [('AZFamily via KOLD', 'https://www.kold.com/2026/12/09/carefree-homeowner-installs-fake-photo-radar-devices-slow-drivers/'),
             ('Guessing Headlights via Yahoo News', 'https://www.yahoo.com/news/articles/arizona-artist-built-fake-speed-165627556.html')],
 'source_name': 'AZFamily via KOLD',
 'source_url': 'https://www.kold.com/2026/12/09/carefree-homeowner-installs-fake-photo-radar-devices-slow-drivers/'},
{'slug': 'cape-coral-fake-cia-agent-walks-into-police-interview-gold-bar-scam',
 'title': "Fake 'CIA Agent' Shows Up to Cape Coral Scam Victim's Home While Real Police Are Inside",
 'dek': 'She came with fresh "warrants," a badge on a lanyard and a mobile printer. Cape Coral detectives were already in the living room.',
 'category': 'Wild Florida',
 'location': 'Cape Coral, Lee County',
 'date': '2026-12-11',
 'emoji': '🕵️',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top scene at the front door of a tidy Florida ranch house with a palm tree and a screened lanai: a fictional woman in a dark '
                 'blazer and sunglasses proudly holding up a homemade-looking badge on a lanyard and a stack of official-looking papers, freezing mid-step as the door '
                 'swings open to reveal two fictional uniformed police officers and a detective with a notepad staring back at her, a small mobile printer tucked under '
                 'her arm, a gold bar glinting from her tote bag, golden late-afternoon Florida light, cinematic movie-still lighting, invented fictional people only, '
                 'no logos, no readable text',
 'quick': 'Cape Coral police say a 27-year-old woman carrying a badge that called her an "active field agent for the CIA" walked into a scam victim\'s home on '
          'Wednesday, Dec. 9, while officers were there interviewing the victim about losing more than $1.5 million. She was arrested and charged with impersonating a '
          'federal officer, WBBH and FOX 13 reported. The victim had handed $550,000 in gold bars to a stranger at a 7-Eleven and sent about $1 million in '
          'cryptocurrency, police say.',
 'body': ['Some criminals case the joint first. Some watch the house for days. And some, police say, ring the doorbell while the cops are sitting on the couch.',
          "On Wednesday, Dec. 9, Cape Coral officers were at a resident's home doing a follow-up interview about a fraud that had drained more than $1.5 million. Then a "
          '27-year-old woman showed up with more paperwork for the victim, WBBH reported. She was not expecting the audience.',
          '## The scam',
          "According to Cape Coral police, it started with a call from someone claiming to be with American Express. The caller said an account opened in the victim's "
          'name had been used to buy eight firearms and 10 boxes of ammunition.',
          'The victim was then handed off to a person posing as an FBI agent, who said there was a money laundering warrant out for them. The fake agent told the victim '
          "to buy a new cellphone and send photos of their passport, driver's license, home and vehicle, police said.",
          "Then came the gold. At the fake agent's direction, the victim bought $550,000 in gold bars and handed them to a man at a 7-Eleven on Pine Island Road, "
          'according to police. WBBH reported he put the bars in a backpack and left.',
          'The victim was also told several times to turn money into cryptocurrency and send it to a digital wallet they could not access. Police say about $1 million '
          'more disappeared that way.',
          'A quick public service announcement, delivered with the straight face it deserves: no real federal agency collects gold bars outside a convenience store. Not '
          'even one with good Slurpees.',
          '## The house call',
          'Officers first went to the home around 7 p.m. Monday, FOX 13 reported. Two days later, with police back for the follow-up, the woman arrived. WBBH reported '
          'she told them she was delivering more paperwork and claimed the victim would be arrested if they did not comply.',
          'Officers spotted what looked like fraudulent federal paperwork with an official seal in her vehicle, police said. Detectives brought her in for an interview '
          'and searched the car.',
          '## What was in the car',
          'Inside, police say, they found two cellphones, a laptop, a mobile printer and two documents with New York State insignia referring to a freeze warrant and an '
          "arrest warrant, both bearing the victim's name and license number.",
          'There was also a lanyard with a badge carrying her photo. It identified her, under a different name, as an "active field agent for the CIA."',
          'A mobile printer is a bold piece of spy gear. James Bond had an exploding pen. This operation apparently had a portable inkjet and a dream.',
          'According to WBBH, she told officers that someone claiming to be a federal agent had contacted her and told her to fly across several states to serve people '
          'with the papers. She said she had done it several times, was being constantly monitored and had to check in regularly.',
          '## What happens next',
          'She was booked into the Lee County Jail on a felony charge of impersonating a federal officer, according to police and FOX 13.',
          'The investigation is still open. Police have not identified the man who took the gold at the 7-Eleven or the people who made the first calls, and detectives '
          'say they are following leads.',
          'A rule of thumb worth taping to the fridge: if a caller claiming to be a federal agent wants gold, gift cards or crypto, hang up and call your local police '
          'department yourself.',
          'She is presumed innocent until proven guilty. But as undercover work goes, walking into a room full of real police while wearing a homemade CIA badge is '
          'about as covert as a golf cart in a Publix fire lane.'],
 'sources': [('WBBH Gulf Coast News', 'https://www.gulfcoastnewsnow.com/article/cape-coral-cia-agent-scam-arrest/74666755'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/fake-cia-agent-accused-scamming-florida-woman-out-1-5m-walks-police-interview-victims-home')],
 'source_name': 'WBBH Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/cape-coral-cia-agent-scam-arrest/74666755'},
{'slug': 'jacksonville-winn-dixie-boa-constrictor-checkout-line-shopper',
 'title': 'Boa Constrictor Joins Jacksonville Winn-Dixie Checkout Line, Brushes Shopper Mid-Purchase',
 'dek': 'She came for groceries. She left for the ER, where staff checked her for venom. Boas do not have any, but try telling that to your heart rate.',
 'category': 'Wild Florida',
 'location': 'Jacksonville, Duval County',
 'date': '2026-12-11',
 'emoji': '🐍',
 'color': '#4d7c0f',
 'image_prompt': 'Photorealistic, over-the-top scene at a bright, ordinary Florida grocery store checkout lane with a conveyor belt full of bread, bananas and a '
                 'rotisserie chicken: a fictional middle-aged woman shopper leaping backward in shock, crashing into a shopping cart, as a huge patterned boa '
                 'constrictor drapes over the shoulders of a fictional person standing behind her in line, its head reaching toward her arm, a fictional cashier frozen '
                 'mid-scan, other fictional shoppers gasping, harsh fluorescent supermarket lighting with cinematic drama, invented fictional people only, no logos, no '
                 'readable text',
 'quick': 'A shopper told News4JAX that a large boa constrictor brushed her arm while she waited to pay at the Winn-Dixie on Moncrief Road in Jacksonville. She said '
          'people in line were carrying snakes, and she jumped, ran into a cart and later went to an emergency room, where she was tested for venom. Winn-Dixie says '
          'employees asked for the animal to be removed once they knew it was there.',
 'body': ['Florida grocery lines come with hazards. Coupon disputes. The guy with 40 items in the express lane. The price check on a single lime. At one Jacksonville '
          'Winn-Dixie, the hazard was a boa constrictor.',
          'A shopper told News4JAX she was getting ready to pay for her groceries at the Winn-Dixie on Moncrief Road when she felt something brush her left forearm. She '
          'turned around. It was a large constrictor, held by a young person in line behind her, with its head out and very much awake.',
          '## The checkout',
          'She jumped, tried to run and slammed into a grocery cart, according to News4JAX. The station reported she said an adult and a teenager were also in the '
          'checkout line with snakes.',
          'So to be clear, this was not one snake. This was a snake situation. Somewhere, a cashier was calmly asking, "Paper or plastic?" to a reptile.',
          '## The ER trip',
          'She told the station she was not sure whether the snake bit her. She went to an emergency room, where staff tested her for venom. She showed police a bruise '
          'she said came from the needle marks at the hospital.',
          'The incident report said a bite mark was not visible because she was wearing clothing, News4JAX reported.',
          'For the record, boa constrictors are not venomous. They squeeze. Which is excellent news for science and very little comfort for a woman holding a loaf of '
          'bread.',
          '## The store responds',
          "The shopper said signs at the store's entrance say pets are not allowed, and she told the station she holds Winn-Dixie responsible.",
          'A Winn-Dixie spokesperson told News4JAX the company takes the incident seriously and that employees asked for the animal to be removed as soon as they '
          'learned it was there.',
          'News4JAX did not report any charges, and the article does not say who owned the snakes or what kind of snakes the others were.',
          '## The aftermath',
          'The shopper told the station she has been afraid of snakes since she was a kid, and this did not help.',
          'Fair enough. Most of us have a grocery store fear: running out of the good Cuban bread, forgetting the reusable bags, the self-checkout yelling about an '
          'unexpected item in the bagging area. She now has one the rest of us never considered. Unexpected item in the checkout area: a whole lot of snake.'],
 'sources': [('News4JAX', 'https://www.news4jax.com/news/local/2026/12/11/woman-says-boa-constrictor-slithered-onto-her-at-jacksonville-winn-dixie-checkout-line/')],
 'source_name': 'News4JAX',
 'source_url': 'https://www.news4jax.com/news/local/2026/12/11/woman-says-boa-constrictor-slithered-onto-her-at-jacksonville-winn-dixie-checkout-line/'},
{'slug': 'gainesville-burrito-famous-rooftop-christmas-inflatables-code-violation',
 'title': 'Gainesville Tells Burrito Shop Its Rooftop Grinch Has to Go by Friday',
 'dek': "City code enforcement says the restaurant's holiday inflatables count as tethered promotional devices. The customers say there is no snow in Florida anyway.",
 'category': 'Wild Florida',
 'location': 'Gainesville, Alachua County',
 'date': '2026-12-11',
 'emoji': '🎄',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top late-afternoon scene on a busy Florida commercial road lined with palm trees: the flat roof of a small, cheerful burrito '
                 'restaurant crowded with giant Christmas inflatables, including a towering green grumpy furry holiday villain figure, a puffy snowman in sunglasses and '
                 'a wobbling reindeer, all tied down with ropes and swaying in the breeze, while a fictional city code inspector in a polo shirt and clipboard stares up '
                 'at them from the parking lot, fictional customers holding foil-wrapped burritos watching and laughing, cinematic movie-still lighting, warm Florida '
                 'sunset colors, invented fictional people only, no logos, no readable text',
 'quick': "Gainesville code enforcement told Burrito Famous on West University Avenue that the Christmas inflatables on its roof, including a Grinch, violate the city's "
          'sign ordinance and must come down by Friday, WCJB TV20 reported. The ordinance bans moving signs and tethered inflatable promotional devices. The manager '
          'says the restaurant will comply, while regulars told TV20 the city should leave the decorations alone.',
 'body': ['In most of America, the thing that ruins Christmas is a green, grumpy guy who hates the holidays. In Gainesville, the green guy is the one getting kicked '
          'out.',
          'Burrito Famous, a restaurant on West University Avenue, decorated its roof with Christmas inflatables this season, including a Grinch. On Wednesday, the '
          "city's code enforcement office told the restaurant to take them down by Friday, WCJB TV20 reported.",
          '## The violation',
          'According to TV20, the notice cites Gainesville\'s sign ordinance, which prohibits "moving signs and tethered inflatable promotional devices." City officials '
          'say the rooftop display falls under that rule.',
          'In other words, a balloon Grinch tied to a burrito shop is, legally speaking, in the same family as the giant waving tube man at a used car lot. Somewhere a '
          'wacky inflatable arm-flailing figure is feeling very validated.',
          "TV20 said it asked Gainesville's Code Enforcement Division for more detail on the violation and how the ordinance applies, but had not heard back.",
          '## The customers weigh in',
          'A Facebook post about the order drew extra attention, and some people questioned why the city was spending its energy on holiday decorations, TV20 reported.',
          'Regular customer Melinda Wilson told the station that if the decorations are tied down well, they should be allowed to stay. Anna Sorento, who says she eats '
          'there at least once a week, had a simpler argument: there is no snow in Florida. Her advice to the city was to leave people alone.',
          'It is a fair point. In a state where Santa arrives on a jet ski and the snowmen wear sunglasses, an inflatable on a roof may be the most wintry thing for 200 '
          'miles.',
          '## What happens next',
          "The restaurant's manager told TV20 the business will comply with the city's request. No fines were mentioned.",
          'This is not the first time a Florida holiday display has run into paperwork this month. In Viera, a homeowners association lawyer recently sent a family a '
          "cease-and-desist letter over its Christmas light show. The Sunshine State's official holiday tradition appears to be the code citation.",
          'So the Grinch is coming down. For once, he did not steal Christmas. The sign ordinance did.'],
 'sources': [('WCJB TV20', 'https://www.wcjb.com/2026/12/11/gainesville-restaurant-told-remove-rooftop-christmas-inflatables/')],
 'source_name': 'WCJB TV20',
 'source_url': 'https://www.wcjb.com/2026/12/11/gainesville-restaurant-told-remove-rooftop-christmas-inflatables/'},
{'slug': 'hernando-beach-dump-truck-crushes-nuclear-density-gauge-hazmat',
 'title': 'Dump Truck Runs Over a Nuclear Gauge in Hernando Beach, Pops Out the Radioactive Part',
 'dek': 'A 200-foot hazmat perimeter, the state radiation team and a lot of very careful people with meters. Nobody was hurt.',
 'category': 'Wild Florida',
 'location': 'Hernando Beach, Hernando County',
 'date': '2026-12-11',
 'emoji': '☢️',
 'color': '#ca8a04',
 'image_prompt': 'Photorealistic, over-the-top dusk scene on a quiet residential street in a Florida coastal neighborhood with palm trees and canal homes: a big dump '
                 'truck stopped in the road behind a flattened yellow equipment case, bright yellow caution tape stretched in a wide circle, fictional firefighters in '
                 "full yellow hazmat suits holding radiation meters at arm's length, a fictional resident in flip-flops watching from a driveway holding a garden hose, "
                 'flashing red and blue lights reflecting off the wet street, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A dump truck ran over a Troxler nuclear soil moisture and density gauge at Calienta Street and Shoal Line Boulevard in Hernando Beach shortly after 5 p.m. on '
          'Dec. 10, crushing it and knocking its radioactive source out of its protective container, Tampa Bay 28 and the Hernando Sun reported. Hernando County Fire '
          'Rescue set a 200-foot perimeter and the state health department packed up the source. No one was hurt and follow-up readings showed no remaining elevated '
          'radiation.',
 'body': ['Every Florida neighborhood has its traffic hazards. Speed bumps. Golf carts. Sandhill cranes who believe they own the road. Hernando Beach briefly added one '
          'more: radiation.',
          'Shortly after 5 p.m. Thursday, Dec. 10, a dump truck ran over a Troxler nuclear soil moisture and density gauge at the intersection of Calienta Street and '
          'Shoal Line Boulevard, Tampa Bay 28 reported. The impact crushed the gauge and pushed its radioactive source out of its protective container.',
          '## Wait, what is a nuclear gauge?',
          'It is a normal construction tool, despite the name. According to Tampa Bay 28, crews in construction and engineering use these gauges to measure how dense '
          'and how wet the soil is. A small radioactive source inside does the measuring, tucked safely inside a shielded case.',
          'The key words there are "inside" and "case." A dump truck tire tends to rearrange both.',
          '## The response',
          'Hernando County Fire Rescue arrived first and set up a safety perimeter, Tampa Bay 28 reported. Hazmat technicians took radiation readings, found elevated '
          'levels, and widened the zone to a 200-foot perimeter, which shut down nearby roads for a while.',
          "Then the Florida Department of Health's radiation specialists took over. According to the Hernando Sun, the state team took readings and safety-packaged the "
          'radioactive material into a storage container for transport. Follow-up readings found no elevated radiation once the source was removed.',
          'Picture the scene: a sleepy canal-front neighborhood at dinnertime, and a ring of professionals in protective gear pointing meters at the asphalt like they '
          'are looking for a lost contact lens that glows.',
          '## The good news',
          'Officials told Tampa Bay 28 there were no injuries, no evacuations and no remaining radiation risk. All affected roads reopened.',
          'Still unanswered, per Tampa Bay 28: how the gauge ended up in the road in the first place, and whether anyone is investigating. The reports did not say who '
          'owned the gauge or the truck.',
          '## What happens next',
          'For Hernando Beach, life goes back to normal: fishing, boat ramps and the usual traffic hazards. The cranes, at least, are not radioactive.',
          'Lesson for everyone hauling construction gear around Florida: the dump truck always wins. Strap down the nuclear stuff.'],
 'sources': [('Tampa Bay 28', 'https://www.tampabay28.com/news/region-citrus-hernando/dump-truck-crushes-radioactive-device-in-hernando-beach-prompting-hazmat-response'),
             ('Hernando Sun', 'https://www.hernandosun.com/2026/12/11/dump-truck-runs-over-gauge-causes-hernando-beach-hazmat-situation/'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/firefighters-respond-crushed-radioactive-device-hernando-beach')],
 'source_name': 'Tampa Bay 28',
 'source_url': 'https://www.tampabay28.com/news/region-citrus-hernando/dump-truck-crushes-radioactive-device-in-hernando-beach-prompting-hazmat-response'},
{'slug': 'uber-driver-22000-cash-scam-package-orange-city-arrest',
 'title': 'Florida Uber Driver Handed a $22,000 Cash Package Smells a Scam, Drives It Straight to the Cops',
 'dek': 'She thought the drop-off was Orange Park. It was Orange City, two and a half hours away, and the man waiting there got handcuffs instead of cash.',
 'category': 'Florida Man',
 'location': 'Orange City, Volusia County',
 'date': '2026-12-11',
 'emoji': '🚗',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top night scene in a Florida neighborhood under streetlights and palm trees: a fictional woman rideshare driver leaning out '
                 'of her car window holding up a thick rubber-banded envelope of cash with a sticky note, a knowing smile on her face, while in the background a '
                 "fictional man in a hoodie freezes mid-step on a driveway as several fictional sheriff's deputies step out of the shadows with flashlights, cinematic "
                 'movie-still lighting, dramatic blue and amber glow, invented fictional people only, no logos, no readable text',
 'quick': 'An Uber driver who picked up a package holding $22,000 in cash in Green Cove Springs grew suspicious and called law enforcement, and deputies arrested a '
          "40-year-old Titusville man when he showed up at the Orange City drop-off Wednesday night, the Volusia County Sheriff's Office said, according to WKMG and "
          'Action News Jax. The money came from a woman caught in a fake antivirus refund scam, and it was returned to her.',
 'body': ['Most Uber drivers worry about getting a one-star rating. Jessica Riner went for five stars from the sheriff.',
          'Riner, an Uber driver who had just moved to Middleburg, accepted what looked like a simple package delivery. Inside, it turned out, was $22,000 in cash from '
          'a scam victim. Instead of delivering it to the scammer, she called law enforcement, Action News Jax reported.',
          '## The scam',
          "According to the Volusia County Sheriff's Office, as reported by WKMG, it started with a fake McAfee virus protection renewal email. The victim called a "
          'number to cancel the supposed subscription, and the scammer who answered asked for access to her computer and bank account.',
          'Then came the classic twist. The scammer claimed she had been refunded $22,000 too much and needed to pay it back in cash. She withdrew the money from her '
          'bank, WKMG reported.',
          'Mock-serious public service announcement: no real company has ever accidentally refunded you $22,000 and then asked you to mail it back in a paper envelope.',
          '## The red flags',
          'Riner told Action News Jax that an older woman met her with the package: two bank withdrawal envelopes wrapped in a rubber band, with a sticky note showing '
          'the amount. The sender was listed as "Larry."',
          'She also noticed the drop-off was not Orange Park, as she first thought, but Orange City, about two and a half hours away. And she overheard a man on the '
          'phone coaching the woman on what to do and say. Riner said she quietly asked if it was a scam. The woman replied that he had messed up and she had to send '
          'the money back.',
          'Riner drove off with the cash, then called law enforcement before she got far, Action News Jax reported.',
          '## The arrest',
          'Deputies set up at the drop-off address in Orange City. On Wednesday night, a 40-year-old Titusville man showed up expecting a package of money and met law '
          "enforcement instead, WKMG reported. The sheriff's office posted body-camera video of the arrest.",
          'In the release, the sheriff\'s office summed it up: "Good for her, because it was $22,000 cash from a scam victim."',
          'He is charged with organized scheme to defraud, which Action News Jax described as a second-degree felony. In Florida, a second-degree felony can bring up to '
          '15 years in prison and a $10,000 fine.',
          '## What happens next',
          'Law enforcement returned the money to the victim, Action News Jax reported. Riner said she is still in touch with the woman and the two plan to meet next '
          'week for a thank-you.',
          'Her advice to everyone else: be vigilant and trust your gut.',
          'As always, the man arrested is presumed innocent until proven guilty in court. The scammers, meanwhile, have learned an expensive lesson about Florida '
          'rideshare drivers: some of them read the sticky note.'],
 'sources': [('WKMG News 6', 'https://www.clickorlando.com/news/local/2026/12/11/volusia-uber-driver-picks-up-over-22k-in-cash-thwarts-scam-deputies-say/'),
             ('Action News Jax',
              'https://www.actionnewsjax.com/news/local/doesnt-sound-right-uber-drivers-suspicion-leads-deputies-suspected-scammer-expecting-22000/IQ45ZTIGVFHEBMR26NRJYWCP5U/'),
             ('WESH 2', 'https://www.wesh.com/article/uber-driver-helps-stop-alleged-scam-in-orange-city/74669329')],
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/11/volusia-uber-driver-picks-up-over-22k-in-cash-thwarts-scam-deputies-say/'},
{'slug': 'massachusetts-brookline-owl-captured-attacks-second-owl-at-large',
 'title': "Massachusetts Owl Arrested in Brookline Attacks. The Swooping Didn't Stop.",
 'dek': 'Nearly 40 people reported run-ins. Animal control caught a teenage barred owl, then admitted the real culprit, or its accomplice, may still be out there.',
 'category': 'Across America',
 'state': 'Massachusetts',
 'location': 'Brookline, Massachusetts',
 'date': '2026-12-11',
 'emoji': '🦉',
 'color': '#78350f',
 'image_prompt': 'Photorealistic, over-the-top autumn evening scene on a leafy New England suburban street with brick sidewalks and bare trees: a large brown-and-white '
                 'barred owl swooping down with wings fully spread and talons out toward a startled fictional jogger in a bright running jacket who is ducking and '
                 'waving both arms overhead, a second owl watching suspiciously from a tree branch, a fictional animal control officer in a uniform jacket holding a '
                 'large net in the background, cinematic movie-still lighting, golden streetlight glow, invented fictional people only, no logos, no readable text',
 'quick': 'Brookline Animal Control captured a 1-year-old male barred owl near Griggs Park on Dec. 8 after nearly 40 people reported owl attacks over recent months, but '
          "swooping reports kept coming in after the capture, Boston.com and New England Public Media reported. The animal control officer says the owl's mate, or a "
          'second owl, may still be at large. The captured bird is at the Tufts Wildlife Clinic and will be released somewhere remote.',
 'body': ['Florida has gators in the pool. Massachusetts has a bird with a rap sheet.',
          'For months, people in Brookline, just outside Boston, have reported being dive-bombed by an owl. Nearly 40 people have reported attacks, according to New '
          'England Public Media. On Tuesday, Dec. 8, Brookline Animal Control announced it had captured a suspect.',
          '## The suspect',
          'The bird is a 1-year-old male barred owl, Boston.com reported. MassWildlife said it was found roosting right where the swooping encounters had been reported, '
          'near Griggs Park. Brookline police had issued an official warning about the attacks in November.',
          'The local outlet Brookline.News first reported the trend. According to New England Public Media, its reporter Milena Fernsler was scratched on Halloween '
          'while dressed as a lamp, which may be the most New England sentence ever written.',
          '## The plot thickens',
          'Here is the problem. The attacks did not stop. Brookline animal control officer Brian Bridges said there were "reports of swooping since then," including a '
          'runner who called in about an owl the morning after the capture, New England Public Media reported.',
          "Bridges said officials are not sure they caught the right bird. He said the owl's mate, or a second owl, could still be out there, at large. He even floated "
          'the idea of a family of owls working in cahoots, and said the captured bird was a teen, possibly a young "floater" from a mating pair.',
          'Officials told Boston.com they cannot be 100 percent certain they caught the culprit because mated pairs share hunting areas. Bridges suspects a nest near '
          'Winthrop and Addington roads, a few streets from the park, and asked residents who know where it is to call animal control.',
          '## Due process, owl edition',
          'Nobody is punishing the bird. The captured owl was taken to the Tufts Wildlife Clinic so its breeding-season territorial behavior can calm down, then it will '
          'be released somewhere more remote, Boston.com reported. It was also banded so MassWildlife can tell if it is involved in future incidents. Animal control '
          'said the owl was not and will not be harmed.',
          'MassWildlife said owls rarely make physical contact with people, and encounters are usually defensive.',
          '## What to do if you are targeted',
          "Bridges' advice: make yourself big, wave your hands over your head and slowly back away.",
          'So the investigation continues. One suspect is in custody, one may be on the loose, and Brookline joggers are running with their arms in the air. Florida '
          'salutes you. We know what it is like when the wildlife wins.'],
 'sources': [('Boston.com', 'https://www.boston.com/news/off-beat/2026/12/09/brookline-owl-captured/'),
             ('New England Public Media via NHPR',
              'https://www.nhpr.org/new-england-news/2026-12-09/more-brookline-owl-attacks-since-capture-alleged-perpetrator-could-be-innocent-or-in-cahoots'),
             ('WBUR', 'https://www.wbur.org/news/2026/12/09/brookline-owl-attacks-caught-animal-control')],
 'source_name': 'Boston.com',
 'source_url': 'https://www.boston.com/news/off-beat/2026/12/09/brookline-owl-captured/'},
{'slug': 'georgia-man-22-boxes-polo-underwear-blenders-douglasville',
 'title': 'Georgia Man Accused of Stealing 22 Boxes of Underwear, Then Throwing Blenders at Shoppers',
 'dek': "Police say it was a two-store spree at a Douglasville mall: Polo briefs at Macy's, then flying kitchen appliances at JCPenney.",
 'category': 'Across America',
 'state': 'Georgia',
 'location': 'Douglasville, Georgia',
 'date': '2026-12-11',
 'emoji': '🩲',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top scene inside a bright suburban department store: a fictional man sprinting down the aisle hugging an enormous teetering '
                 'stack of plain boxed underwear packages, three boxed kitchen blenders frozen mid-air flying across the frame, fictional shoppers ducking behind '
                 'clothing racks with shopping bags raised like shields, a fictional store employee pointing in shock, cinematic action movie-still lighting, invented '
                 'fictional people only, no logos, no readable text',
 'quick': "A man arrested Dec. 3 is accused of stealing 22 boxes of Polo underwear from Macy's at Arbor Place Mall in Douglasville, Georgia, in October 2025, then "
          'throwing three boxed blenders at people during an attempted shoplifting at a JCPenney about two weeks later, WSB-TV reported. Warrants list nine prior '
          'shoplifting convictions. He faces felony shoplifting, battery and probation violation charges and was denied bond.',
 'body': ['Some people panic-buy at the holidays. Police in Georgia say one man skipped the buying part.',
          'A man was arrested Dec. 3 on warrants accusing him of a two-store shoplifting spree in Douglasville, a city west of Atlanta, WSB-TV reported. The haul at the '
          'first stop: 22 boxes of Polo-brand underwear.',
          '## Stop one: the underwear',
          "According to arrest warrants cited by WSB-TV, the incidents date back to October 2025. At the Macy's in Arbor Place Mall, the man is accused of walking off "
          'with 22 boxes of Polo underwear, worth an estimated $500 or more.',
          'That is not a pair of socks slipped into a pocket. That is a full wardrobe overhaul. Experts agree: no one needs 22 boxes of anything except maybe hurricane '
          'water, and even that is pushing it.',
          '## Stop two: the blenders',
          'Nearly two weeks later, police say, he tried to shoplift at a JCPenney on Douglas Boulevard, this time about $480 worth of merchandise. According to the '
          'warrants, things escalated when he allegedly threw three boxed blenders at people in the store.',
          'The reports did not mention any injuries, which is good news. Still, getting hit by a boxed blender is the kind of holiday shopping experience nobody asked '
          'for. Most people just want a parking spot.',
          '## The record',
          'In total, police say, about $1,000 in merchandise was stolen or targeted. WSB Radio reported that the warrants list nine previous shoplifting convictions.',
          "Douglasville police handled the case, with warrants shared by the Douglas County Sheriff's Office, WSB-TV reported.",
          '## What happens next',
          'He faces two felony counts of theft by shoplifting, a misdemeanor simple battery charge tied to the blender incident, and a felony probation violation. He '
          'was being held without bond in the Douglas County Jail, according to WSB.',
          'As always, he is presumed innocent until proven guilty in court.',
          'And for the record, Florida has seen its share of strange shoplifting. But underwear by the case and blenders as projectiles? Georgia, that is a Florida '
          'move.'],
 'sources': [('WSB-TV', 'https://www.wsbtv.com/news/local/douglas-county/man-arrested-stealing-22-boxes-underwear-throwing-blenders-mall/N77PWJLCIFHJZJRHJZLKOFBYBY/'),
             ('WSB Radio', 'https://www.wsbradio.com/news/local/man-back-jail-after-allegedly-stealing-22-boxes-underwear/5YNMLJM4WZEOFOGIVAXEOXS7YY/')],
 'source_name': 'WSB-TV',
 'source_url': 'https://www.wsbtv.com/news/local/douglas-county/man-arrested-stealing-22-boxes-underwear-throwing-blenders-mall/N77PWJLCIFHJZJRHJZLKOFBYBY/'},
{'slug': 'viera-hoa-christmas-light-show-millbrook-manor-obnoxious-to-the-eye',
 'title': "HOA Lawyer Calls Viera Family's Christmas Light Show 'Obnoxious to the Eye'",
 'dek': 'Five years of Millbrook Manor, one cease-and-desist letter, and a neighbor who says the only thing jammed on that street is the holiday spirit.',
 'category': 'Wild Florida',
 'location': 'Viera, Brevard County',
 'date': '2026-12-10',
 'emoji': '🎄',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene in a tidy Florida suburban cul-de-sac with palm trees: one single-story stucco house blazing with an '
                 'absurd amount of Christmas lights, glowing arches over the driveway, light-up reindeer and a giant inflatable snowman in flip-flops, while a fictional '
                 'stern man in a suit and reading glasses stands at the edge of the driveway holding up a thick legal envelope like a stop sign, his face lit red and '
                 'green, a few fictional neighbors in shorts and Santa hats watching from golf carts with cups of cocoa, cinematic movie-still lighting, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'A lawyer for the Trasona East homeowners association in Viera sent Angelica and Gerardo Garcia a cease-and-desist letter over Millbrook Manor, their '
          'five-year-old holiday display, calling it a nuisance after advertised public viewings drew visitors and complaints, FOX 35 and Florida Today reported. The '
          "family says the HOA skipped straight to an attorney, and some neighbors say there is no traffic problem at all. The display's future is still uncertain.",
 'body': ['Every Florida neighborhood has one house that goes all in for the holidays. In one Viera subdivision, that house now has a legal file.',
          'A lawyer representing the Trasona East homeowners association has sent Angelica and Gerardo Garcia a cease-and-desist letter over Millbrook Manor, the '
          'holiday display the couple has run from their Viera home for five years, FOX 35 Orlando and Florida Today reported. According to FOX 35, the letter calls the '
          'light show a nuisance and describes it as "obnoxious to the eye."',
          '## What the letter says',
          "The HOA's complaint is less about the lights than about the crowds. According to FOX 35, the letter says publicly advertised viewings drew visitors into the "
          "community, causing overcrowding and complaints from homeowners, and amounted to an unreasonable interference with neighbors' enjoyment of the neighborhood. "
          'It orders the family to stop any future viewing activity that causes that disruption.',
          "Florida Today reported that the letter leans on two parts of the neighborhood's covenants. One covers advertising the property for public viewing and asking "
          'visitors for donations. The other is the nuisance clause, covering the overcrowding and the complaints.',
          'Here is the twist. The letter says the violation happened around Halloween, when the Garcias run their other big seasonal display, and that it has already '
          'been corrected, Florida Today reported. Its stated goal is making sure it does not happen again. In other words, the HOA is lawyering up against a crowd it '
          'says is already gone.',
          "## The family's side",
          'Angelica Garcia told FOX 35 the association never tried a friendly conversation first and went straight to an attorney. She said the family is not trying to '
          'cause problems. According to FOX 35, the Garcias have switched the lights on only a couple of times this December and still worry they could face penalties.',
          "On social media, the Garcias asked supporters to contact the HOA's management company, sign an online petition open to residents, and share their memories of "
          'the display, while keeping every message respectful, Florida Today reported. The homeowners are also looking into what recourse they have.',
          'Mock-serious note to every HOA in the state: when your own residents are drafting petitions to keep the Christmas lights on, you may have lost the room.',
          '## The neighbors weigh in',
          "Not every neighbor is on the association's side. Fred Roth told FOX 35 that there is never a traffic jam, that the complaints are unfair, and that the "
          'neighbors who complained are being Scrooges at Christmas. Vikki Papagno questioned whether the fight is worth it, noting that drivers have other routes '
          'through the development.',
          "FOX 35 said neither the HOA's attorney nor the property management team responded before its story ran, and Florida Today said it could not reach the HOA "
          'either.',
          '## What happens next',
          'Neither outlet reported any fines or deadline, and some commenters online have suggested the show could survive with a few tweaks, Florida Today reported. '
          'For now, Millbrook Manor sits in holiday limbo: decorated, mostly dark, and waiting to see whether the covenant committee has a heart that can grow three '
          'sizes.',
          'It is a very Florida standoff. Outside, it is shorts weather and the reindeer are sweating. Inside the mailbox, there is a letter that says a little too much '
          'Christmas is a violation.'],
 'sources': [('FOX 35 Orlando', 'https://www.fox35orlando.com/news/scrooges-christmastime-hoa-tells-viera-family-shut-down-christmas-light-show-yard'),
             ('Florida Today (via Yahoo News)', 'https://www.yahoo.com/news/articles/viera-holiday-display-limbo-hoa-191209071.html')],
 'source_name': 'FOX 35 Orlando',
 'source_url': 'https://www.fox35orlando.com/news/scrooges-christmastime-hoa-tells-viera-family-shut-down-christmas-light-show-yard'},
{'slug': 'mermaid-freedives-ss-united-states-reef-destin-one-breath',
 'title': 'Mermaid in a Full Tail Freedives the SS United States Reef Off Destin on One Breath',
 'dek': "The ocean liner was sunk as the world's largest artificial reef on Veterans Day. Less than a month later, it got its first mermaid.",
 'category': 'Wild Florida',
 'location': 'Destin-Fort Walton Beach',
 'date': '2026-12-10',
 'emoji': '🧜',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top underwater scene in the clear blue-green Gulf of Mexico: a fictional freediver woman in a shimmering teal mermaid tail '
                 'gliding gracefully above the enormous sunken railings and exterior staircases of a giant 1950s ocean liner lying on the sea floor, its two huge '
                 'funnels fading into the blue below, schools of silver fish swirling around her, a second fictional safety diver watching from a distance, shafts of '
                 'sunlight streaming down from the hazy surface, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A Fairhope, Alabama, freediver who performs as the Gulf Coast Mermaid became the first mermaid to dive the SS United States artificial reef on Dec. 5, '
          "swimming down to the sunken liner's upper decks about 60 feet deep in a full tail on a single breath, Get the Coast and The National Desk reported. The "
          "990-foot ship was sunk about 22 nautical miles southwest of Destin-Fort Walton Beach in November to become the world's largest artificial reef.",
 'body': ['Most divers visit a shipwreck with an air tank, fins and a buddy. One Gulf Coast performer brought a buddy and a mermaid tail, and left the air tank at home.',
          'On Saturday, Dec. 5, a freediver who goes by LaJoy and performs as the Gulf Coast Mermaid became the first mermaid to dive the SS United States artificial '
          'reef off Destin-Fort Walton Beach, Get the Coast and The National Desk reported. She did it in a full mermaid tail, on one breath.',
          '## The ship',
          'This is not just any wreck. The SS United States is a 990-foot ocean liner built in 1952, and it still holds the transatlantic speed record for an ocean '
          'liner, according to the reports. After final preparations in Mobile, Alabama, it was sunk in November, deployed on Veterans Day about 22 nautical miles '
          "southwest of Destin-Fort Walton Beach. It is now described as the world's largest artificial reef.",
          "The ship's uppermost decks sit about 55 to 60 feet below the surface, and the hull rests on the bottom at around 180 feet, Get the Coast reported. It is "
          'expected to become marine habitat and a landmark for recreational and technical divers.',
          'Translation for anyone who has only ever been underwater in a hotel pool: 60 feet is roughly a six-story building, straight down, holding your breath.',
          '## The dive',
          "According to Get the Coast, LaJoy headed out into the Gulf through dense morning fog. Then she descended to the liner's upper structures, about 60 feet down, "
          "and glided over its railings and exterior staircases. Underwater footage shows her swimming above the old ship's decks, The National Desk reported.",
          'The expedition was planned and led by freediving instructor David Cobiella of AquaTrek Expeditions, according to the reports. LaJoy said a wreck dive like '
          'this in a tail takes advanced breath-hold training, precise buoyancy control and dedicated safety support, Get the Coast reported.',
          'Mock-serious reminder for the rest of us: do not try this at home, and you do not have a home that is 22 miles offshore anyway.',
          '## Who is the Gulf Coast Mermaid?',
          'LaJoy is based in Fairhope, Alabama, and is a PADI freediver and PADI Advanced Mermaid Instructor, according to Get the Coast. Yes, that is a real '
          'certification. She uses daily breathwork, freedive training and underwater performance to show off natural springs and historic dive sites along the Alabama '
          'and Florida Gulf Coast.',
          'Florida, of course, has a long relationship with mermaids, from roadside spring shows to theme-park lagoons. But this is a different job description: no '
          'glass tank, no audience in folding chairs, just open Gulf water and a 74-year-old ocean liner.',
          '## What happens next',
          'The SS United States spent decades carrying passengers across the Atlantic faster than any liner before or since. Now it carries fish, divers and, at least '
          'once, a woman in a tail who held her breath long enough to say hello.',
          'Speed record holder above water. Mermaid hangout below it. Some ships just know how to retire in Florida.'],
 'sources': [('Get the Coast', 'https://getthecoast.com/freediver-becomes-first-mermaid-to-dive-the-ss-united-states-artificial-reef/'),
             ('The National Desk', 'https://thenationaldesk.com/news/offbeat/gulf-coast-mermaid-becomes-first-mermaid-to-dive-historic-ss-united-states-reef')],
 'source_name': 'Get the Coast',
 'source_url': 'https://getthecoast.com/freediver-becomes-first-mermaid-to-dive-the-ss-united-states-artificial-reef/'},
{'slug': 'pinellas-election-activist-mailed-tracking-devices-voters-arrested',
 'title': 'Florida Man Mailed Tracking Devices to Voters to See Where They Ended Up. Deputies Say That Part Is a Felony.',
 'dek': 'The tracker looked like a poker chip. One couple learned about it when their phone warned them they were being followed.',
 'category': 'Florida Man',
 'location': 'Pinellas County',
 'date': '2026-12-10',
 'emoji': '📍',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top scene in a sunny Pinellas County Florida kitchen: a fictional retired couple in tropical shirts staring in shock at a smartphone '
                 'screen glowing with a big red map pin alert, an opened plain envelope on the counter with a small flat round chip the size of a poker chip spilling out of it '
                 "like a tiny alien artifact, a Sam's-Club-style bulk pack of paper towels beside it, palm trees outside the window, dramatic spotlight on the chip, cinematic "
                 'movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A 54-year-old Pinellas County election activist was arrested Dec. 9 and charged with one felony count of installing or using a tracking device, after investigators say '
          'he mailed small trackers to voter addresses "to see where they ended," the Tampa Bay Times reported. One couple found out when a phone alert told them a tracker was '
          'nearby and its owner could see their location. Bond was set at $5,000.',
 'body': ['Most people who want to know where their mail goes use the tracking number. A Pinellas County man, investigators say, skipped that step and mailed the tracker itself.',
          "A 54-year-old self-described election integrity activist was arrested by the Pinellas County Sheriff's Office on Wednesday, Dec. 9, accused of mailing tracking devices "
          "to voters' homes, the Tampa Bay Times reported. He faces one felony count of installing or using a tracking device or tracking application.",
          '## The envelope',
          'According to the Times, a Pinellas woman received a letter back in December 2025 with his name as the return address. She had never met him.',
          "She and her companion took the mail along on a trip to Sam's Club and then back home. That is when his phone spoke up: it alerted him that a tracking device was nearby "
          'and that its owner could see their location, the Times reported. Nothing ruins a bulk paper towel run quite like that.',
          'Prosecutor Kendall Davidson of the 6th Judicial Circuit described the gadget to the Times as a small, flat chip that "looked like a round poker chip."',
          '## The explanation',
          'According to a Florida Department of Law Enforcement affidavit cited by the Times, the man met with FDLE agents in April 2026 and admitted mailing several trackers to '
          '"some voter addresses." His stated goal was to "see where they ended," part of what the affidavit calls his own "investigation" into concerns about vote-by-mail '
          'ballots. He told investigators the trackers worked with both Android and Apple phones.',
          'Only one recipient reported a tracker to authorities, the Times reported. The rest are, presumably, still wherever they ended.',
          'He is not a stranger to Pinellas politics. The Times reported he has run for county supervisor of elections, challenged U.S. Sen. Ashley Moody this year, and has sued '
          'the county elections office several times. His long-running claims about the 2020 election have been repeatedly disputed by election experts, the Times noted.',
          '## What Florida law says',
          'Florida law bars installing or using a tracking device or tracking app on someone without their consent. The charge here is a felony, and the Times reported it carries '
          'up to five years in prison and a $5,000 fine. Bond was set at $5,000, and he was scheduled to see a judge the same day.',
          'Experts agree: if your research method triggers a "someone is tracking you" alert on a stranger\'s phone, the research method may need work.',
          '## The bottom line',
          'Mail ballots in Florida have official tracking, run by the elections office. Poker chips do not. He is presumed innocent until proven guilty, and the one tracker we '
          'know about finally ended up exactly where everyone could see it: in an arrest affidavit.'],
 'sources': [('Tampa Bay Times (via Yahoo News)', 'https://www.yahoo.com/news/politics/articles/florida-election-activist-mailed-tracking-165141892.html')],
 'source_name': 'Tampa Bay Times',
 'source_url': 'https://www.yahoo.com/news/politics/articles/florida-election-activist-mailed-tracking-165141892.html'},
{'slug': 'palm-beach-par-3-golf-course-surface-to-air-missiles-g20',
 'title': "Palm Beach's Par 3 Golf Course Is Getting Two Surface-to-Air Missile Systems for the Holidays",
 'dek': 'The town council said yes unanimously. The mayor called Palm Beach "the safest place on the planet." The golfers were not polled.',
 'category': 'Wild Florida',
 'location': 'Palm Beach, Palm Beach County',
 'date': '2026-12-10',
 'emoji': '🚀',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top sunny scene at a manicured oceanfront Florida par-3 golf course: two hulking olive-drab military air-defense launcher vehicles '
                 'parked side by side on the sand behind a temporary chain-link fence with a small white tent and a humming generator, a fictional golfer in pastel pants and a '
                 'visor frozen mid-swing on the green staring at them, golf cart parked nearby, turquoise Atlantic waves and swaying palms, a giant Christmas wreath hung on the '
                 'fence, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'The Palm Beach Town Council unanimously approved an agreement on Dec. 9 letting the federal government place up to two air-defense missile systems on the beach at the '
          'town-owned Par 3 Golf Course from Dec. 12 through Jan. 3, WPBF and WFLX reported. The Defense Department and Secret Service asked for the spot as security for the '
          "president's holiday stay at Mar-a-Lago and the Dec. 14-15 G20 summit at Trump National Doral.",
 'body': ['Some Florida towns put up inflatable Santas on public land for the holidays. Palm Beach is putting up surface-to-air missiles.',
          'The Palm Beach Town Council voted unanimously on Wednesday, Dec. 9, to let the federal government station up to two air-defense weapon systems on the beach at the '
          "town's Par 3 Golf Course, 2345 South Ocean Boulevard, WFLX reported. The spot is about 3.5 miles south of Mar-a-Lago.",
          '## The setup',
          'According to WFLX, the agreement allows two systems placed side by side, plus temporary fencing, a tent, a generator and a radio antenna. Military personnel will reach '
          'the site through Phipps Ocean Park. Installation could start as early as Friday night, Dec. 11, and the deal runs through Jan. 3.',
          'WPBF reported the systems are designed to defend against aerial threats, including aircraft and drones. It is the first placement on town-owned land, the station '
          'reported. Systems are already parked on a barge in the Lake Worth Lagoon west of Mar-a-Lago, according to WFLX, and others have been positioned near the airport during '
          'presidential visits.',
          '## Why now',
          "The U.S. Department of Defense and the Secret Service requested the placement for the president's roughly three-week holiday stay at Mar-a-Lago and the G20 summit, "
          'scheduled for Dec. 14-15 at Trump National Doral, WFLX reported.',
          "The fine print reads like the world's most intense HOA agreement. The systems stay loaded at all times, with personnel on site around the clock and a fence keeping "
          'people back, according to WFLX. The Army is responsible for any property damage and must report malfunctions to the town. And if weather or beach erosion becomes a '
          'problem, the systems would not be deployed or would be removed. Even missile launchers in Florida have to respect the tide chart.',
          '## The town reacts',
          'Mayor Danielle Moore backed the deal, saying Palm Beach is "now the safest place on the planet," according to WFLX. Council member Julie Araskog raised concerns about '
          'weapons in the community, the generator and fueling, and whether the arrangement could become permanent. The agreement does not allow a permanent installation, WFLX '
          'reported.',
          'At public comment, one man said he supports whatever it takes to protect the president, while a woman worried about safety and about normalizing weapons for children, '
          'the station reported.',
          '## The bottom line',
          'The Par 3 is a short course. It now has the longest range in Florida. Golfers are advised to play through, quickly, and to not, under any circumstances, hook one over '
          'the fence.'],
 'sources': [('WFLX', 'https://www.wflx.com/2026/12/10/palm-beach-approves-up-2-missile-defense-systems-town-property-through-jan-3/'),
             ('WPBF', 'https://www.wpbf.com/article/florida-palm-beach-missile-systems-g20-trump/74656619'),
             ('CBS12', 'https://cbs12.com/news/local/missile-launchers-near-mar-a-lago-spark-mixed-reaction-in-palm-beach-florida-news-local-news-mar-a-lago-g20-summit')],
 'source_name': 'WFLX',
 'source_url': 'https://www.wflx.com/2026/12/10/palm-beach-approves-up-2-missile-defense-systems-town-property-through-jan-3/'},
{'slug': 'grady-judd-sheriff-on-the-shelf-doll-2026-polk',
 'title': "Florida Sheriff Is Selling a $24.95 Doll of Himself So 'Little Grady' Can Watch Your Kids",
 'dek': 'It comes with a Santa hat and a cowboy hat. The cabbage shirt is sold separately.',
 'category': 'Florida Man',
 'location': 'Polk County',
 'date': '2026-12-10',
 'emoji': '🤠',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top cozy Florida living room at night decorated for Christmas: a small plush doll of a fictional silver-haired sheriff in a green '
                 'uniform and Santa hat perched on a bookshelf, its eyes seeming to follow two fictional kids in pajamas tiptoeing toward a cookie jar, a tiny cowboy hat resting '
                 'next to the doll, glowing tree lights and a palm tree visible through the window, dramatic spotlight on the doll like a surveillance camera, cinematic '
                 'movie-still lighting, invented fictional people only, not a real person, no logos, no readable text',
 'quick': 'Polk County Sheriff Grady Judd announced a limited-edition "Sheriff on the Shelf" doll of himself for the 2026 holidays, the Tampa Bay Times reported. It sells for '
          "$24.95, comes with a Santa hat and a cowboy hat, and all net proceeds go to Polk Sheriff's Charities, which buys Christmas gifts for families in need, among other "
          'causes.',
 'body': ["The Elf on the Shelf reports to Santa. The Sheriff on the Shelf, apparently, reports to the Polk County Sheriff's Office.",
          'Polk County Sheriff Grady Judd has unveiled this year\'s "Sheriff on the Shelf," a collectible figure of himself, in a video on his social media, the Tampa Bay Times '
          'reported. His pitch to parents, from the Facebook caption: "We guarantee your kids will behave with little Grady watching over them."',
          '## What you get',
          "The doll sells for $24.95 through the sheriff's merch website, made by Bagley Branded Products, according to the Times. It comes with two interchangeable hats: a Santa "
          'hat for the season and, as Judd put it, "a cowboy hat for the rest of the year."',
          'That is the key innovation here. The Elf goes back to the North Pole on Dec. 26. Little Grady is a 12-month commitment.',
          'The same website sells shirts, hats and drinkware, the Times reported, including a shirt showing Judd as a cabbage with the slogan "Did you hear me? I don\'t chew my '
          'cabbage twice." Polk County residents will recognize the phrase. Everyone else should take it as a warning.',
          '## Where the money goes',
          "All net proceeds go to Polk Sheriff's Charities, Judd said, according to the Times. The charity buys Christmas gifts for families in need, provides youth sports "
          "jerseys, supports domestic violence victim organizations and helps the agency's K-9 unit, another report on the 2026 doll said. The sheriff's office is also asking "
          'buyers to share photos of the doll "spreading holiday cheer."',
          '## A Polk County tradition',
          'This is not little Grady\'s first deployment. The doll first showed up in 2021, when ClickOrlando reported "there\'s a new sheriff in town," and FOX 35 reported a '
          'previous batch sold out within 24 hours. It has returned for the holidays since.',
          'Judd is famous for his blunt press conferences and his warnings to would-be criminals. So it is fitting that his holiday merch is essentially a press conference you '
          'can put on a mantel.',
          '## The bottom line',
          'Your kids can try to sneak a cookie at midnight. But somewhere on the bookshelf, under a tiny Santa hat, little Grady has already seen it. And he does not chew his '
          'cabbage twice.'],
 'sources': [('Tampa Bay Times (via Yahoo News)', 'https://www.yahoo.com/lifestyle/family-relationships/articles/grady-judd-debuts-sheriff-shelf-110000454.html'),
             ('Yahoo News: Grady Judd brings back Sheriff on a Shelf for 2026', 'https://www.yahoo.com/news/articles/grady-judd-brings-back-sheriff-211459547.html'),
             ('ClickOrlando (2021)', 'https://clickorlando.com/news/local/2021/12/14/move-over-elf-on-the-shelf-theres-a-new-sheriff-in-town')],
 'source_name': 'Tampa Bay Times',
 'source_url': 'https://www.yahoo.com/lifestyle/family-relationships/articles/grady-judd-debuts-sheriff-shelf-110000454.html'},
{'slug': 'texas-man-rides-tormenta-roller-coaster-1000-times-six-flags',
 'title': 'Texas Man Rides the Same Roller Coaster 1,000 Times in Four Months. Next Goal: 10,000.',
 'dek': 'Up to 25 rides a night after work, about 50 hours total. On ride No. 1,000, he had the whole train to himself.',
 'category': 'Across America',
 'state': 'Texas',
 'location': 'Arlington, Texas',
 'date': '2026-12-10',
 'emoji': '🎢',
 'color': '#ea580c',
 'image_prompt': 'Photorealistic, over-the-top night scene at a theme park: a giant towering roller coaster with a massive vertical loop lit up against a purple sky, a single '
                 'fictional young man alone in the front row of an otherwise empty train, arms raised in triumph, hair blown straight back, while a fictional park crew below '
                 'unrolls a huge celebratory banner and holiday lights twinkle on the midway, cinematic movie-still lighting, invented fictional people only, no logos, no '
                 'readable text',
 'quick': "Braden Crowley, a North Texas season pass holder, rode Six Flags Over Texas' new Tormenta Rampaging Run roller coaster for the 1,000th time this week, about four "
          'months after it opened in July, WFAA reported. He rode up to 25 times a night after work, about 50 hours in all, and the park president handed him a banner. He says he '
          'will take a break, then aim for 10,000.',
 'body': ['Most people ride a new roller coaster once, scream, buy the photo and go home. Braden Crowley rode one a thousand times.',
          'Crowley, a season pass holder from North Texas, celebrated his 1,000th ride on Tormenta Rampaging Run at Six Flags Over Texas in Arlington this week, WFAA reported. He '
          'started in July, when the ride opened, and hit four digits in about four months.',
          '## How it started',
          'Like most bad ideas and great stories, it started with friends joking around. According to WFAA, his buddies kidded about riding it 1,000 times. Crowley took that as a '
          'dare.',
          'He rode after work, up to 25 times a night, the station reported. All told he spent about 50 hours on the ride itself. MYK104 compared the total distance to driving '
          'from Dallas-Fort Worth to Denver, which is a long way to go without ever leaving Arlington.',
          '## The ride',
          'Tormenta is no kiddie coaster. It stands more than 300 feet tall, tops out near 90 mph, and broke six world records when it opened, WFAA reported. Crowley still thinks '
          'it holds up: "It\'s still just as fun as it was the first time," he told the station.',
          'He also admitted it was "one of the most taxing things I\'ve done mentally and physically." Your inner ear agrees.',
          '## The 1,000th lap',
          'For the big milestone, he had the whole train to himself, according to WFAA. Park president Pete Carmichael presented him with a banner, the station reported.',
          "## What's next",
          'Crowley plans to take a break. Then, he told WFAA, "Ten thousand doesn\'t seem that far."',
          'Florida, home of the theme park, would like to point out that it has more coasters per square mile than Texas has opinions. But nobody here has done 1,000 laps on one '
          'yet. Texas, you got this one. For now.'],
 'sources': [('WFAA (via Yahoo)', 'https://www.yahoo.com/lifestyle/food-drink/articles/north-texas-man-rides-six-175643570.html'),
             ('MYK104', 'https://myk104.com/8557/fort-worth-man-rides-six-flags-tormenta-1000-times/')],
 'source_name': 'WFAA',
 'source_url': 'https://www.yahoo.com/lifestyle/food-drink/articles/north-texas-man-rides-six-175643570.html'},
{'slug': 'miami-pig-pardon-jason-lucia-gta-vi-grand-theft-lechon',
 'title': "Miami Pardons Two Pigs Named Jason and Lucia, After the Grand Theft Auto VI Outlaws",
 'dek': 'The theme was "Grand Theft Lechón." The sentence: a lifetime of sanctuary living and zero wanted stars.',
 'category': 'Wild Florida',
 'location': 'Miami (Brickell), Miami-Dade County',
 'date': '2026-12-09',
 'emoji': '🐷',
 'color': '#db2777',
 'image_prompt': 'Photorealistic, over-the-top scene outside a sunny Miami Cuban cafe: two small pink piglets wearing tiny flower-print shirts and miniature aviator sunglasses '
                 'standing on a red-carpeted podium like celebrities, a fictional official in a sash holding up an oversized ceremonial scroll, a wooden roasting box sitting '
                 'empty and abandoned to the side, a crowd of fictional onlookers holding tiny cafecito cups and cheering, pastel art-deco buildings, palm trees and neon pink and '
                 'teal Miami glow, confetti in the air, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'Two pigs named Jason and Lucia, after the two lead characters of the video game Grand Theft Auto VI, were pardoned on Dec. 9 at Latin Cafe 2000 in Brickell, '
          'sparing them from the Nochebuena table, NBC 6 and WLRN reported. It was the ninth annual Miami pig pardoning, this year themed "Grand Theft Lechón," and '
          'Miami-Dade Mayor Daniella Levine Cava did the pardoning, according to WLRN. Jason will live at the ranch that donated the pigs, and Lucia is headed to a sanctuary in Westchester.',
 'body': ['The White House pardons a turkey. Miami pardons a pig. And this year, the pig had a rap sheet, at least on a PlayStation.',
          'Two piglets named Jason and Lucia, after the outlaw couple at the center of Grand Theft Auto VI, were officially spared from becoming Christmas Eve dinner on '
          'Wednesday, Dec. 9, at Latin Cafe 2000 in Brickell, NBC 6 South Florida reported. The event\'s theme, naturally: "Grand Theft Lechón."',
          '## A very Miami tradition',
          'This was the ninth year of the pig pardoning, according to NBC 6. It borrows the idea from the presidential turkey pardon and swaps in the star of the Cuban '
          'Nochebuena feast: lechón, the whole roast pig, often cooked in a "caja china," a wooden roasting box.',
          'In other words, these two were one box away from becoming the main event. Instead they got a ceremony, cameras and a press release.',
          'Miami-Dade Mayor Daniella Levine Cava handled the pardon, WLRN reported. Her verdict on the pigs\' future: "they are gonna live happily with zero wanted stars." '
          'For the non-gamers, wanted stars are how GTA measures how badly the cops want you. Two little pigs, finally off the police radar. Fitting.',
          '## Why Jason and Lucia',
          'The names are a nod to Jason Duval and Lucia Caminos, the two leads of Grand Theft Auto VI, a game set in Vice City, its fictional take on Miami. WLRN described '
          'the pair as a "Bonnie and Clyde" duo and reported the game as the fastest-selling media product in history.',
          'The pardoned pigs are usually named after whatever pop culture moment is hot that year, according to NBC 6. Past honorees include Taylor and Travis, Glinda and '
          'Elphaba, and, in a move that will age either beautifully or terribly, Six Seven.',
          'Vice City has been a touchy subject. Earlier this year the county accepted a marketing deal with Rockstar Games to put Vice City branding on county transit '
          'vehicles and properties, WLRN reported, and critics worried the game could hurt Miami-Dade\'s image. The mayor, for her part, told WLRN that nobody sees Miami as '
          'Miami Vice anymore. The pigs declined to comment.',
          '## Where the pigs go now',
          'The pigs were donated by Coral Gables firefighter Ricardo Blasco through Blasco Ranch, NBC 6 reported. Jason will live out his days at Blasco Ranch, and Lucia is '
          'moving to Leo\'s Sanctuary in Westchester\'s Horse Country.',
          'Latin Cafe co-owner Kali Castellanos told WLRN the pigs could otherwise have ended up as croquetas, which is the most Miami threat ever made against a farm animal.',
          '## The bottom line',
          'Somewhere in South Florida, a caja china sits empty this Christmas Eve. Jason and Lucia pulled off the one heist GTA never offered: walking out of a Cuban '
          'restaurant alive, with a pardon, and with the whole city cheering for the getaway.'],
 'sources': [('NBC 6 South Florida', 'https://www.nbcmiami.com/news/local/annual-miami-pig-pardoning-spares-jason-and-lucia-from-nochebuena-table/3897964/'),
             ('WLRN', 'https://www.wlrn.org/government-politics/2026-12-09/jason-lucia-pigs-pardon-gta-vi-miami')],
 'source_name': 'NBC 6 South Florida',
 'source_url': 'https://www.nbcmiami.com/news/local/annual-miami-pig-pardoning-spares-jason-and-lucia-from-nochebuena-table/3897964/'},
{'slug': 'tampa-jet-ski-bui-bye-fleeing-fwc-courtney-campbell',
 'title': "Florida Man on a Jet Ski Tells a Wildlife Officer 'Bye!' and Guns It. He Comes Back 45 Minutes Later.",
 'dek': 'A White Claw and a Yeti cup went overboard in the getaway. Officers simply waited by his truck.',
 'category': 'Florida Man',
 'location': 'Tampa, Hillsborough County',
 'date': '2026-12-09',
 'emoji': '🚤',
 'color': '#0369a1',
 'image_prompt': 'Photorealistic, over-the-top dusk scene at a Florida causeway boat ramp: a fictional sunburned man in board shorts and no life jacket blasting away from a '
                 'wooden dock on a jet ski, giving a cheerful wave over his shoulder, an open can and an insulated tumbler flying through the air behind him in a huge rooster '
                 'tail of spray, a stunned fictional wildlife officer in a green uniform standing on the dock holding a notepad, a long causeway bridge glowing with streetlights '
                 'in the background, purple and orange sunset sky over Tampa Bay, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'A 43-year-old Tampa man stopped by a Florida Fish and Wildlife Conservation Commission officer at the Courtney Campbell Causeway Boat Ramp on Dec. 2 answered a '
          'question about his name with "Oh, I don\'t know. Bye!" and sped off on his jet ski, according to an arrest report cited by WFLA. About 45 minutes later he returned, '
          'fell off the jet ski and was arrested walking to his truck. He faces two felonies and three misdemeanors, including boating under the influence.',
 'body': ['Every great escape needs a plan. A getaway car. A hideout. A way out of the county. This one, wildlife officers say, had a jet ski, a White Claw and a 45-minute head '
          'start that ended right back where it began.',
          'A 43-year-old Tampa man was arrested Dec. 2 at the Courtney Campbell Causeway Boat Ramp after he allegedly told a Florida Fish and Wildlife Conservation Commission '
          'officer "Bye!" and sped off across Tampa Bay, WFLA reported, citing the arrest report.',
          '## The stop',
          'It was about 7:45 p.m., well after sunset, when an FWC officer spotted the man riding a personal watercraft with no life jacket, according to the report. Riding a jet '
          'ski after dark and riding one without a life jacket are both against the rules, and he was doing both at once. Efficient, in its way.',
          'The officer stopped him at the boat ramp dock. According to the report, the man swore at the officer when greeted, then appeared confused and smelled of alcohol.',
          'When the officer asked for his name, the report says, the man answered, "Oh, I don\'t know. Bye!" and took off.',
          '## The great escape',
          'The getaway was not clean. As he sped away, a Yeti cup and an open can of White Claw Surge peach fell into the water, the report says. Somewhere in Tampa Bay, a fish '
          'is now very confused about stone fruit.',
          "Here is the thing about fleeing on a jet ski: you still have to park it somewhere. Officers found the man's truck and trailer sitting in the boat ramp parking lot, FOX "
          '13 reported, and they simply waited. It is the law enforcement version of knowing the cat will come home when it gets hungry.',
          '## The return',
          'About 45 minutes later, the man rode back to a small beach area near the ramp, fell off the jet ski and struggled to stand and walk, according to FOX 13 and the '
          'report. Officers detained him as he headed toward his truck.',
          'He refused field sobriety exercises and a breath test, WFLA reported. During the ride to jail, the report says, he spit on a window, yelled profanities and threatened '
          "the officer and the officer's family.",
          '## The charges',
          'He was booked into the Hillsborough County jail just after midnight on Dec. 3. According to WTSP, the charges are boating under the influence, fleeing or attempting to '
          'elude in a boat, resisting or interfering with an FWC officer, resisting an officer without violence and corruption by threat against a public servant. WTSP reported '
          'bond was set at $16,650, and WFLA reported he was released Dec. 7.',
          'FWC Capt. Matthew Dallarosa put the bigger point plainly: "Boating under the influence can easily become driving under the influence." In other words, the jet ski was '
          'never the end of the trip. The truck was.',
          '## The lesson',
          'Officers have heard plenty of excuses at Florida boat ramps. "I don\'t know my own name" followed by a dramatic exit is a new one, but the ending was very familiar: '
          'everybody has to come back to the trailer eventually.',
          'He is presumed innocent until proven otherwise. The White Claw, sadly, was not recovered.'],
 'sources': [('WFLA (via Yahoo News)', 'https://www.yahoo.com/news/articles/tampa-man-charged-boating-under-155609691.html'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/jet-skier-arrested-bui-after-fleeing-from-officer-courtney-campbell-causeway-boat-ramp'),
             ('WTSP (via Yahoo News)', 'https://www.yahoo.com/news/articles/tampa-jet-skier-arrested-boating-135007512.html')],
 'source_name': 'WFLA',
 'source_url': 'https://www.wfla.com/news/hillsborough-county/tampa-man-charged-with-boating-under-the-influence-after-fleeing-fwc-on-jet-ski-bye/'},
{'slug': 'florida-sloth-rules-age-18-1000-hours-fwc-st-augustine',
 'title': 'Want a Pet Sloth in Florida? Wildlife Officials Want You 18, Inspected and 1,000 Hours Deep',
 'dek': 'After the Sloth World disaster, the state is writing sloth homework. Two reference letters are also required.',
 'category': 'Wild Florida',
 'location': 'St. Augustine, St. Johns County',
 'date': '2026-12-09',
 'emoji': '🦥',
 'color': '#65a30d',
 'image_prompt': 'Photorealistic, over-the-top scene in a grand Florida hotel ballroom set up as a government hearing room: a very calm two-toed sloth hanging upside down from a '
                 'microphone stand at the public comment podium, a row of fictional wildlife commissioners at a long dais staring at it with serious expressions, stacks of thick '
                 'binders and a giant hourglass on the table, a fictional applicant in a khaki safari outfit waiting in line holding a huge stack of paperwork, palm trees visible '
                 'through tall windows, warm cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'The Florida Fish and Wildlife Conservation Commission is set to discuss final sloth rules at its Dec. 9 meeting in St. Augustine, WLRN reported. The proposal raises '
          'the minimum age for a sloth permit from 16 to 18, requires facility inspections before permits are approved, and asks applicants to document 1,000 hours of hands-on '
          "sloth care plus two reference letters. The changes follow the collapse of Orlando's Sloth World, tied to close to 60 animal deaths.",
 'body': ['In most states, the sloth is something you see once at a zoo, say "aww," and move on. In Florida, the sloth needs its own chapter of the state rulebook.',
          'Florida wildlife commissioners are set to take up proposed final rules for owning, showing and selling sloths at their Wednesday, Dec. 9 meeting in St. Augustine, WLRN '
          'reported. If they pass, getting a sloth permit is going to look a lot less like adopting a pet and a lot more like applying to grad school.',
          '## Why the rules are changing',
          'This is not a joke-first story. The Florida Fish and Wildlife Conservation Commission released the proposed changes in September after public outcry over close to 60 '
          'animal deaths tied to Sloth World, a planned International Drive attraction in Orlando that never opened, according to WLRN.',
          "The state revoked the permits held by Sloth World's owners. Eight surviving sloths were moved from a warehouse to the Central Florida Zoo & Botanical Gardens in April, "
          'WLRN reported.',
          '## The new homework',
          'Under the proposal, the minimum age for a sloth permit would rise from 16 to 18, matching what Florida already requires for more dangerous wildlife, WLRN reported. '
          "Yes, until now a 16-year-old could qualify. Some Florida teens get a learner's permit. Some, apparently, could get a sloth permit.",
          'Facilities would have to pass an inspection before permits to own, exhibit or sell sloths are approved. And applicants would need to document at least 1,000 hours of '
          'practical sloth caretaking, plus two reference letters from "qualifying individuals," according to the proposal described by WLRN.',
          'That is 1,000 hours of watching an animal famous for moving at roughly the speed of a DMV line. Somewhere, a résumé is about to list "Senior Sloth Associate."',
          '## The monkey club',
          'Sloths would stay in Class III, the state\'s lower-risk wildlife tier, rather than move up to Class II. FWC says sloths "do not generally pose a threat to public '
          'safety," WLRN reported, and Class II would require things like land minimums, perimeter fencing and safety entrances.',
          'Instead, sloths would join capuchin, spider and woolly monkeys as the fourth species in an "enhanced Class III" category. Current and former permit holders would be '
          'grandfathered in, exempt from the new inspection and experience requirements.',
          '## Critics want more',
          "Sloth experts told WLRN they support the direction but say the rules do not go far enough. Imports are another piece: Florida's 60-day import ban expired in July, and "
          'each import now needs its own permit. FWC records show seven sloths were imported into the state from July through late October, WLRN reported. Most U.S. sloth imports '
          'come through the Port of Miami, according to the Sloth Institute.',
          'In Washington, Florida Reps. Laurel Lee and Maxwell Frost have proposed the SLOTHS Act, which would ban most wild sloth imports into the country.',
          '## What happens next',
          'The commission meets at 8:30 a.m. at the World Golf Village Renaissance St. Augustine Resort, and the meeting is livestreamed. If you were hoping to surprise someone '
          "with a sloth this Christmas, the state's message is simple: slow down. The sloth would approve."],
 'sources': [('WLRN', 'https://www.wlrn.org/environment/2026-12-07/proposed-updates-to-floridas-sloth-rules-up-for-discussion-this-week'),
             ('FOX 35 Orlando', 'https://www.fox35orlando.com/news/wildlife-advocates-say-proposed-fwc-sloth-rules-fall-short-after-sloth-world-deaths'),
             ('Florida Fish and Wildlife Conservation Commission', 'https://myfwc.com/about/commission/commission-meetings/december-2026/')],
 'source_name': 'WLRN',
 'source_url': 'https://www.wlrn.org/environment/2026-12-07/proposed-updates-to-floridas-sloth-rules-up-for-discussion-this-week'},
{'slug': 'jacksonville-neighbor-beehives-stings-state-says-compliant',
 'title': "Jacksonville Neighbor's Backyard Bees Sting a Homeowner Twice and Her Dogs Nearly Six Times. The State Says He's Following the Rules.",
 'dek': "Regulators already made the beekeeper cut from 10 hives to 3. She says the bees didn't get the memo.",
 'category': 'Wild Florida',
 'location': 'Jacksonville, Duval County',
 'date': '2026-12-09',
 'emoji': '🐝',
 'color': '#ca8a04',
 'image_prompt': 'Photorealistic, over-the-top suburban Florida backyard scene: a fictional woman in gardening gloves and sunglasses sprinting across her lawn toward a sliding '
                 'glass door, two small fluffy dogs racing ahead of her, a single comically huge honeybee chasing them like a tiny fighter jet, just beyond a white vinyl privacy '
                 'fence a row of white wooden beehive boxes glowing in golden afternoon light, a fictional bearded man in a full beekeeper suit waving calmly from the other side, '
                 'palm trees and blue sky, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': "A Jacksonville homeowner told Action News Jax that bees from her next-door neighbor's backyard apiary have stung her twice and her dogs nearly six times since she "
          'moved in a few months ago. State regulators ordered the beekeeper to cut from 10 hives to 3 in September, but the Florida Department of Agriculture and Consumer '
          'Services says it has visited several times and found him in full compliance with state rules.',
 'body': ['Some people move into a new Florida home and worry about hurricanes. Some worry about the HOA. This Jacksonville homeowner has a more specific concern: the tiny '
          'neighbors buzzing just over her fence.',
          'A woman who moved into her house a few months ago told Action News Jax that bees from the beekeeping operation next door have made her yard unsafe. She says she has '
          'been stung twice. Her dogs, she says, have been stung nearly six times.',
          '## The buzz',
          'The neighbor keeps an apiary in his backyard, just beyond her fence, according to Action News Jax. A handyman working at her home was stung in the neck, she said, and '
          'she shared a video showing a bee chasing her dogs into the house and all the way into their crate.',
          '"A bee sting takes seconds," she told the station. Which is true. It is also, notably, faster than any government process ever invented.',
          '## Ten hives down to three',
          'The state has already stepped in once. In September, regulators required the neighbor to remove seven of his 10 beehives, leaving three, Action News Jax reported.',
          'The homeowner says that did not stick: she told the station she later saw more hives than allowed, seven instead of three. The neighbor told Action News Jax there were '
          'six, that the extra hives were on the property for only one day, and that his operation follows state rules.',
          'So yes, this is now a neighbor dispute where the evidence includes counting boxes of bees over a fence. Very normal. Very Florida.',
          "## The state's verdict",
          'The Florida Department of Agriculture and Consumer Services, which regulates beekeeping, said it investigated and visited the property several times, most recently '
          "Nov. 20, according to Action News Jax. Its finding: the beekeeper is in full compliance with Florida's honeybee colony requirements.",
          'That leaves the homeowner frustrated. "It\'s just falling on deaf ears at this point," she told the station.',
          '## Bees are agriculture here',
          'In Florida, beekeeping falls under the Department of Agriculture and Consumer Services, the same agency that oversees farms and groves. That is why this fight runs '
          'through state inspectors and colony requirements rather than a simple code complaint.',
          '## What happens next',
          'For now, nothing changes: the state says the hives are legal, the beekeeper says he complies, and the homeowner says her dogs are now sprinting for the crate. If you '
          "have a bee problem of your own, the agriculture department's apiary inspectors are the people to call. And if you are house hunting in Florida, add one more question "
          'to the list after flood zone and roof age: "So, how do the neighbors feel about honey?"'],
 'sources': [('Action News Jax',
              'https://www.actionnewsjax.com/news/local/bee-sting-takes-seconds-jacksonville-woman-says-neighbors-apiary-has-made-yard-unsafe/LT6GIBCPPBG4DIQ2TDDPVLJO5E/')],
 'source_name': 'Action News Jax',
 'source_url': 'https://www.actionnewsjax.com/news/local/bee-sting-takes-seconds-jacksonville-woman-says-neighbors-apiary-has-made-yard-unsafe/LT6GIBCPPBG4DIQ2TDDPVLJO5E/'},
{'slug': 'california-man-stuck-in-chimney-santa-clara-county-burglary',
 'title': 'California Man Found Stuck in a Chimney Before Dawn Says an Animal Was Chasing Him',
 'dek': 'Deputies say he climbed a gate, pried off the chimney grate and put it back behind him. The presents were untouched.',
 'category': 'Across America',
 'state': 'California',
 'location': 'Santa Clara County, California',
 'date': '2026-12-09',
 'emoji': '🎅',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top pre-dawn scene on the roof of a cozy suburban California house decorated with Christmas lights: a pair of sneakers and legs '
                 'sticking straight up out of a brick chimney, a metal chimney grate perched on top of the sneakers, fictional firefighters on a ladder with flashlights trying '
                 'not to laugh, a fictional sheriff deputy below holding a coffee, a single confused raccoon sitting on the roof edge looking innocent, Christmas wreath on the '
                 'door, blue-hour sky, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': 'Santa Clara County deputies found a man stuck inside the chimney of a South Bay home on the morning of Dec. 8; he told them he had been there since about 2 a.m. and '
          'that an animal had been chasing him, according to CBS News Bay Area and NBC Bay Area. Fire crews freed him and he was taken to a hospital, then arrested on suspicion '
          'of burglary after deputies found several outstanding warrants.',
 'body': ['Every December, millions of children ask the same question: how does Santa fit down the chimney? A man in Santa Clara County has now answered it for the rest of us. He '
          "doesn't, deputies say.",
          'Deputies were called to a home in the South Bay on the morning of Tuesday, Dec. 8, and found a man stuck inside the chimney, CBS News Bay Area reported. He told them '
          'he had been in there since about 2 a.m.',
          '## The route in',
          "According to the Santa Clara County Sheriff's Office, the man climbed over a gate, got onto the roof, removed a metal chimney grate and then lowered it back into place "
          'behind him, CBS reported. Tidy. Considerate, even. Just not great for getting back out.',
          'His explanation, according to NBC Bay Area: he "claimed he was being chased by an animal." The sheriff\'s office did not identify the animal, so we are left to imagine '
          'a creature terrifying enough that a brick chimney seemed like the safer option.',
          '## The rescue',
          "Santa Clara County Fire crews freed him and he was taken to a hospital, CBS reported. The sheriff's office said the chimney was not damaged and the home's presents "
          'were untouched, according to NBC Bay Area.',
          'Then deputies discovered he had several outstanding warrants and arrested him on suspicion of burglary, both stations reported. His name and age were not released.',
          '## The holiday PSA',
          'The sheriff\'s office, clearly enjoying itself, offered the public some seasonal advice, according to NBC Bay Area: "If someone is on your roof, dressed in red, and '
          'coming down the chimney before Christmas Eve…it\'s probably not Santa."',
          'Florida, for the record, has very few working chimneys, which may be the only reason this did not happen in Florida first. Down here we would have just checked the '
          'pool screen.',
          'He is presumed innocent until proven otherwise. The real Santa remains at large and is not a suspect.'],
 'sources': [('CBS News Bay Area', 'https://www.cbsnews.com/sanfrancisco/news/man-stuck-santa-clara-county-home-chimney-arrested-suspicion-burglary/'),
             ('NBC Bay Area', 'https://www.nbcbayarea.com/news/local/man-rescued-chimney-arrest-santa-clara-county/4188016/')],
 'source_name': 'CBS News Bay Area',
 'source_url': 'https://www.cbsnews.com/sanfrancisco/news/man-stuck-santa-clara-county-home-chimney-arrested-suspicion-burglary/'},
{'slug': 'colorado-man-skis-12-miles-gridlocked-i-70-winter-storm',
 'title': 'Colorado Man Stuck Six Hours in I-70 Gridlock Puts On His Skis and Beats His Buddy Home',
 'dek': 'He skied from Floyd Hill toward Golden while the cars sat still. A trooper would like everyone else to stay in the car.',
 'category': 'Across America',
 'state': 'Colorado',
 'location': 'Floyd Hill, Colorado',
 'date': '2026-12-09',
 'emoji': '⛷️',
 'color': '#1e40af',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a snowy mountain interstate: miles of stopped cars and semi trucks buried in fresh snow with glowing red '
                 'taillights stretching into the distance, a lone fictional skier in a bright puffy jacket and goggles gliding happily down the shoulder past them, headlamp '
                 'shining, drivers staring out of fogged windows in disbelief, heavy snowflakes in the headlights, pine-covered mountains, cinematic movie-still lighting, '
                 'invented fictional people only, no logos, no readable text, no road signs',
 'quick': 'During a Dec. 5 winter storm that froze traffic on Interstate 70 for about 13 hours, Boulder resident Lucas Geerts took his skis out of the car after about six hours '
          'and skied roughly 12 miles from Floyd Hill toward Golden, Denver7 reported. He got home at 2:30 a.m., about an hour before the friend who drove, and his video passed a '
          'million views. A State Patrol trooper said staying in your vehicle is the safest choice.',
 'body': ['In Florida, when traffic stops on I-4, we sit there and stew. In Colorado, apparently, you get out and ski.',
          'Lucas Geerts of Boulder had been sitting in a frozen standstill on Interstate 70 for about six hours on Dec. 5 when he decided he had had enough, Denver7 reported. So '
          "he pulled his skis out of the car's cargo bin and started gliding.",
          '## The storm',
          'The storm turned the stretch between Idaho Springs and Golden into a parking lot. Colorado State Patrol said delays ran about 13 hours, from around 3 p.m. Saturday to '
          'about 4 a.m. Sunday, the Denver Gazette reported. Genesee and Floyd Hill got about 15 inches of snow. Troopers handled eight crashes and helped 19 drivers who slid '
          'off, got stuck or stalled.',
          '## The commute',
          'Geerts set off around 4 p.m. and skied about 12 miles from Floyd Hill toward Golden, recording the trip on his phone, according to Denver7. He made it home to Boulder '
          'at 2:30 a.m.',
          'His friend, who stayed with the car, got home about an hour after him. That is right: on a mountain interstate in a blizzard, the skis were faster than the car.',
          'Law enforcement did stop him on the interstate, Denver7 reported. He said he would have gotten off the road once traffic started moving. His video has topped a million '
          'views and 30,000 likes.',
          '## The official advice',
          'Before anyone gets ideas, Colorado State Patrol Trooper Gabriel Moltrer had a clear message for stranded drivers: "Staying in your vehicle is going to be the safest '
          'place for you," he told Denver7.',
          'So, to recap: one man, two skis, 12 miles, one very long Saturday night. Florida Man has the jet ski. Colorado Man has the skis. Same energy, colder.'],
 'sources': [('Denver7', 'https://www.denver7.com/news/local-news/stuck-in-a-frozen-i-70-standstill-a-colorado-skier-strapped-on-his-skis-for-a-12-mile-trek-home'),
             ('Denver Gazette', 'https://www.denvergazette.com/2026/12/07/chaos-unfolds-on-i-70-with-heavy-snow-meaning-13-hours-of-delays/')],
 'source_name': 'Denver7',
 'source_url': 'https://www.denver7.com/news/local-news/stuck-in-a-frozen-i-70-standstill-a-colorado-skier-strapped-on-his-skis-for-a-12-mile-trek-home'},
{'slug': 'ormond-beach-woman-general-lee-ram-tires-ex-new-girlfriend',
 'title': "Florida Woman Accused of Flattening the Tires on Her Ex's New Girlfriend's 'General Lee' Truck",
 'dek': "The orange Ram was built to look like the Dukes of Hazzard car. Investigators say it ended up on two flat tires and a carved-up fender.",
 'category': 'Florida Woman',
 'location': 'Ormond Beach, Volusia County',
 'date': '2026-12-08',
 'emoji': '🛻',
 'color': '#ea580c',
 'image_prompt': 'Photorealistic, over-the-top early-morning scene in a Florida driveway at sunrise: a gleaming custom bright-orange pickup truck styled like a 1970s TV stunt car, '
                 'sagging dramatically on two completely flat driver-side tires, parked beside an ordinary silver pickup that is also slumped on two flat tires, a fictional '
                 'woman in a bathrobe and slippers clutching her coffee mug in horror on the porch, a fictional man in a ball cap holding his phone up to take photos, a giant '
                 'ornate wall mirror leaning against the garage like a forgotten prop, Spanish moss and palm trees, golden cinematic movie-still lighting, invented fictional people '
                 'only, no logos, no flags, no readable text, no numbers',
 'quick': "Prosecutors charged a 24-year-old Ormond Beach woman with felony criminal mischief after the tires on her ex-boyfriend's Ford F-150 and on his new girlfriend's custom "
          "orange Ram, styled after the General Lee from \"The Dukes of Hazzard,\" were found punctured on Aug. 18, according to an affidavit cited by Men's Journal. The Ram's "
          "owner says a $2,000 private settlement never covered her truck, so she pushed for charges. The woman was arrested Nov. 19, released on $2,500 bond and has pleaded not guilty.",
 'body': ["Some people express heartbreak with a sad playlist. Some write a long text and never send it. And some, investigators say, go straight for the tire valve.",
          "A 24-year-old Ormond Beach woman is accused of puncturing the tires on her ex-boyfriend's pickup and on a custom orange Ram owned by his new girlfriend, a truck "
          "dressed up to look like the General Lee, the famous orange stunt car from \"The Dukes of Hazzard,\" Men's Journal reported Dec. 7, citing a police affidavit.",
          "## It started with a mirror",
          "According to the report, the woman went to her ex's home on Aug. 17 to pick up a mirror. Instead of a clean handoff, the two argued about his new relationship.",
          "Around 6 a.m. the next morning, the tires were found punctured. Investigators say the ex's Ford F-150 had two passenger-side tires flattened. The girlfriend's Ram lost "
          "both driver-side tires, a set of 20-inch Rocky Mountain tires the affidavit describes as ruined.",
          "The Ram also had a profanity carved into its front driver-side quarter panel, according to the report. Nothing says \"I've moved on\" quite like body work.",
          "That same day, the woman was arrested in a separate domestic battery case in Holly Hill, Men's Journal reported.",
          "## The Zelle settlement",
          "Here is where it gets very modern. The ex offered to settle the whole thing privately for $2,000 to cover replacement tires, according to the report. The woman admitted "
          "responsibility and paid it over Zelle.",
          "Case closed? Not quite. The F-150's new tires alone ran more than $1,200, the report says, and the Ram's owner got a repair estimate of about $3,600 for paint, parts "
          "and labor. She says none of the $2,000 went to her truck, so she pressed for criminal charges even though the ex had agreed not to.",
          "Investigators gathered photos, witness statements and a recorded conversation from the ex's phone before sending the case to prosecutors, according to Men's Journal.",
          "## The Dukes would not approve",
          "For the record, the original General Lee spent most of its TV career jumping creeks and outrunning a county sheriff. It never once got taken down by a tire puncture in a "
          "Volusia County driveway at dawn. Those were cartoonish car chases. This, allegedly, was a lot more personal.",
          "## What happens next",
          "Prosecutors filed a third-degree felony criminal mischief charge on Nov. 16, covering property damage of $1,000 or more. In Florida that level of criminal mischief is "
          "punishable by up to five years in prison and a $5,000 fine. She was arrested Nov. 19 and released on a $2,500 bond, the report says.",
          "She has pleaded not guilty, and her attorney has asked the court to dismiss the charge and to throw out her statements. Prosecutors have asked for a no-contact order "
          "involving the Ram's owner.",
          "She is presumed innocent until proven otherwise. The General Lee, meanwhile, is presumed to be back on four inflated tires, which is more than anyone in this story can say "
          "about their love life."],
 'sources': [("Men's Journal", 'https://www.mensjournal.com/news/florida-woman-accused-of-vandalizing-exs-new-girlfriends-general-lee'),
             ('Yahoo News (Men\'s Journal)', 'https://www.yahoo.com/news/us/articles/florida-woman-accused-vandalizing-exs-120600472.html')],
 'source_name': "Men's Journal",
 'source_url': 'https://www.mensjournal.com/news/florida-woman-accused-of-vandalizing-exs-new-girlfriends-general-lee'},
{'slug': 'windermere-dine-and-dash-fake-community-service-perjury-forgery',
 'title': 'Florida Woman Skips a $2,341 Dinner Bill for 14, Then Allegedly Fakes Her Community Service Too',
 'dek': "Deputies say the charity she named had never heard of her, and the signature on her paperwork wasn't real either.",
 'category': 'Florida Woman',
 'location': 'Windermere, Orange County',
 'date': '2026-12-08',
 'emoji': '🍝',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top scene inside a warm, candlelit Italian restaurant in a Florida lakeside village at night: a long banquet table for fourteen covered in empty pasta '
                 'bowls, wine glasses and a single absurdly long paper receipt unrolling off the table and across the tile floor like a red carpet, a fictional well-dressed woman in sunglasses '
                 'gliding toward the glowing exit while waving cheerfully, a stunned fictional waiter frozen holding an empty check folder, a clipboard with an unsigned community service form '
                 'sliding off a chair, cinematic movie-still lighting, invented fictional people only, no logos, no readable text',
 'quick': "In November 2024, a woman hosted a party of 14 at Bella Tuscany in Windermere, ran up a $2,341.06 bill and left saying she'd pay by phone, but never did, according to Orange County "
          "deputies. She later pleaded no contest and was ordered to do 30 hours of community service. Deputies say she then told a judge under oath she'd done the hours and turned in a form from a "
          "Haines City charity that says she never worked there and that the director's signature was forged; she was arrested Dec. 4 on five new charges, including perjury and forgery.",
 'body': ['Some people dodge a dinner bill. This one, deputies say, dodged the dinner bill and then the punishment for dodging the dinner bill. That is not a dine-and-dash. That is a dine-and-dash '
          'sequel.',
          'A 55-year-old woman was arrested Dec. 4 in Orange County on five new charges, including perjury and forgery, WFTV reported. The trouble started two years ago over pasta for 14.',
          '## The original feast',
          'On Nov. 16, 2024, according to WFTV, the woman hosted a party of 14 at Bella Tuscany in Windermere. The bill came to $2,341.06.',
          'A restaurant representative told investigators she said she had left her wallet in another purse and would pay by phone once she got home, News 6 reported. The restaurant let her go. '
          'According to the affidavit cited by News 6, the representative decided to work with her, giving her a chance to settle up without police.',
          'Investigators said she kept promising to pay and then stopped answering. As of Dec. 12, 2024, the bill was still unpaid. Somewhere a tiramisu is still waiting.',
          '## The plea deal',
          'She pleaded no contest to defrauding an innkeeper, the Florida charge for skipping out on a restaurant or hotel bill, News 6 reported. Adjudication was withheld. She got one year of '
          'probation, restitution and 30 hours of community service, according to WFTV.',
          'Thirty hours. That is roughly three Saturdays of picking up litter, or one very long shift at a food bank. Very doable. Allegedly, too doable to actually do.',
          '## The paperwork problem',
          'At a Nov. 2, 2026 hearing on an alleged probation violation, she testified under oath that she had finished the hours and sent proof to probation and her attorney, WFTV reported. Her '
          'probation officer told the court there was no record of it.',
          'Judge A. James Craner offered her a way out: report to probation within 24 hours and show proof within 72 hours, and he would dismiss the violation, according to WFTV.',
          'She then emailed a form saying she had served with the Women & Youth Center in Haines City, the station reported. The center said she never did any service there, and that the signature '
          'of its executive director on the form was forged.',
          'So, to recap: a fake promise to pay for dinner, followed by an alleged fake promise to pay back society. Consistency is a virtue, just not in this direction.',
          '## What happens next',
          'She now faces perjury in an official proceeding, making a false official statement, forgery, uttering a forged instrument and tampering with or fabricating physical evidence, WFTV '
          'reported. Under Florida law, perjury in an official proceeding, forgery, uttering a forged instrument and evidence tampering are each third-degree felonies, punishable by up to five years '
          'in prison.',
          'Total bail was set at $10,250, according to WFTV. Her original probation had already been discharged, so the new charges are a separate case.',
          'These are allegations, and she is presumed innocent until a court says otherwise. But if she ends up owing community service again, the Women & Youth Center would like everyone to know it '
          'keeps very good records.'],
 'sources': [('WFTV', 'https://www.wftv.com/news/local/florida-woman-accused-perjury-forgery-over-unpaid-restaurant-bill/J6QMFVBCXZHZRCHOGMAU62DQAM/'),
             ('News 6 WKMG', 'https://www.clickorlando.com/news/local/2026/12/08/florida-woman-faked-community-service-after-2300-dine-and-dash-deputies-say/')],
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/florida-woman-accused-perjury-forgery-over-unpaid-restaurant-bill/J6QMFVBCXZHZRCHOGMAU62DQAM/'},
{'slug': 'nearly-30-waymo-robotaxis-line-up-outside-nw-miami-dade-home-2am',
 'title': 'Nearly 30 Waymo Robotaxis Show Up at One Miami-Dade Driveway at 2 a.m. Nobody Ordered a Parade',
 'dek': 'The app had her address. The cars had no explanation. Deputies said there was nothing they could do about it.',
 'category': 'Wild Florida',
 'location': 'Northwest Miami-Dade',
 'date': '2026-12-08',
 'emoji': '🚕',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a quiet Miami-Dade residential street at 2 a.m.: a seemingly endless line of identical white driverless SUVs with roof-mounted '
                 'spinning sensors, headlights glowing, stretching bumper to bumper down the block and blocking every driveway, a fictional woman in a bathrobe and slippers standing on her lawn '
                 'holding a phone up in disbelief, confused fictional passengers sitting on the curb and sidewalk with luggage, palm trees and a Ring-style doorbell glow on the porch, cinematic '
                 'long-lens news-photo look, invented fictional people only, no logos, no brand badges, no readable text',
 'quick': "Around 2 a.m. on a Monday, roughly 20 to 30 self-driving Waymo SUVs lined up outside one woman's home near Northwest 31st Avenue and 45th Street in Miami-Dade, according to WSVN. "
          "Passengers showed her the app listing her exact address for pickups and drop-offs, neighbors couldn't get out of their driveways, and deputies said there was nothing they could do. By 7 "
          'a.m. the cars were gone, and Waymo support told her it would remove her address for future rides.',
 'body': ["Most people get woken up at 2 a.m. by a dog, a car alarm or a neighbor's leaf blower with no sense of time. One Northwest Miami-Dade woman got woken up by the future.",
          'Around 2 a.m. on a Monday, a line of white self-driving Waymo SUVs began forming outside her home near Northwest 31st Avenue and 45th Street, WSVN reported Dec. 7. She estimated there '
          "were 20 to 30 of them. The station's headline put it at nearly 30. Either way, that is more robots than most people have in their entire family tree.",
          '## The address that launched a fleet',
          'She told WSVN the cars were being sent to her house for both pickups and drop-offs, and she had no idea why. Some passengers showed her the Waymo app. It listed her exact address.',
          'So people who thought they were heading somewhere else were instead deposited on her block, and people who wanted a ride were told to come to her driveway. It was a rideshare hub that '
          'nobody voted for, opened by a computer at 2 in the morning.',
          '"You had people sitting on the ground, people sitting on the sidewalk," she told the station.',
          '## The neighbors try to leave',
          'Neighbors trying to head to work could not get out of their driveways, according to WSVN. NBC 6 also reported that residents in the area said the Waymos arrived one after another, at '
          'times blocking access to their properties.',
          'This is the Miami version of being snowed in. Instead of a plow, you need a software update.',
          '## Who you gonna call?',
          "She called police. Miami-Dade Sheriff's Office deputies responded but reportedly said there was nothing they could do, WSVN reported. That is fair. There is no form for arresting a parade "
          'of polite, empty, perfectly parked SUVs.',
          'She also reached Waymo support, which told her nothing could be done to move the vehicles at that moment, but that her address would be removed for future rides, according to the station. '
          'The article did not include an official explanation from Waymo for what went wrong.',
          'Her Ring camera captured the whole lineup, because of course it did. In Florida, the doorbell camera is the only reliable witness.',
          '## How it ended',
          "By 7 a.m., all of the vehicles had left, WSVN reported. No crash, no injuries, just a few hours of a quiet street turned into the world's most confused taxi stand.",
          'Robotaxis started full service in South Florida earlier this year, and they have already been caught freezing at intersections and stalling at gates. Now they have learned the most '
          'Florida move of all: show up uninvited at 2 a.m. and refuse to explain yourself.'],
 'sources': [('WSVN 7News', 'https://wsvn.com/news/local/miami-dade/waymo-vehicles-block-nw-miami-dade-driveway/'),
             ('NBC 6 South Florida', 'https://www.nbcmiami.com/news/local/miami-dade-neighbors-say-waymo-self-driving-vehicles-blocked-access-to-homes/3897355/')],
 'source_name': 'WSVN 7News',
 'source_url': 'https://wsvn.com/news/local/miami-dade/waymo-vehicles-block-nw-miami-dade-driveway/'},
{'slug': 'alabama-family-new-to-florida-9-foot-gator-on-doormat-viera',
 'title': 'Alabama Family Moves to Florida in June. By December, a 9-Foot Gator Is Sleeping on Their Doormat',
 'dek': 'The Ring doorbell kept pinging at 2 a.m. The visitor was hissing, mouth open, right next to the Christmas lights.',
 'category': 'Wild Florida',
 'location': 'Viera West, Brevard County',
 'date': '2026-12-08',
 'emoji': '🐊',
 'color': '#166534',
 'image_prompt': 'Photorealistic, over-the-top nighttime doorstep scene at a suburban Florida home: a huge nine-foot alligator curled up on a cozy welcome mat, mouth wide open showing its teeth, lit '
                 'by colorful holiday string lights wrapped around the porch columns and a glowing wreath on the door, a fictional man in pajamas peeking through a barely cracked front door with '
                 'wide eyes, a doorbell camera glowing blue, Spanish moss and palm silhouettes in the background, cinematic movie-still lighting, invented fictional people only, no logos, no '
                 'readable text',
 'quick': 'Around 2 a.m. on Saturday, Dec. 5, a family that moved from Alabama to Viera West in June found an alligator the dad estimated at 9 feet curled up on their front doormat, hissing, WFTV '
          "reported. He shut the door and called the Brevard County Sheriff's Office; deputies contacted FWC, and a trapper secured the gator in the street. Nobody was hurt.",
 'body': ['Welcome to Florida. Here is your new house, your HOA handbook and, at no extra charge, a 9-foot alligator for the porch.',
          'Robert M. Kennedy and his family moved from Alabama to Viera West in Brevard County in June, WFTV reported. Six months later, at about 2 a.m. on Saturday, Dec. 5, the Florida welcome '
          'committee arrived.',
          '## The doorbell that would not stop',
          'His wife woke him up because their Ring doorbell kept sending alerts, according to WFTV. He went to the front door and opened it.',
          "On the doormat, curled up like the world's least cuddly house cat, was an alligator. Kennedy estimated it at 9 feet long. It was hissing with its mouth open.",
          'Kennedy wrote that he was shocked to open the door to a mouth full of teeth, according to the station.',
          'He did what every expert would want: he shut the door. Doors are underrated. They are the original alligator management system.',
          '## The holiday photo nobody planned',
          "Doorbell images show the gator resting beside the home's holiday lights, WFTV reported. So the family technically has its Christmas card. It just features a reptile instead of matching "
          'pajamas.',
          "Kennedy called the Brevard County Sheriff's Office. Three deputies responded and contacted the Florida Fish and Wildlife Conservation Commission, the station reported.",
          '## Enter the trapper',
          'A man wearing an "FWC Trapper" hat secured the alligator in the street and later held it with its jaws restrained, according to photos Kennedy provided to WFTV. Nobody was hurt, and the '
          'doormat appears to have survived with only emotional damage.',
          'Kennedy summed up the move with the perfect line for any new Floridian: "We are not used to Florida and living in Jurassic Park," he wrote.',
          '## Why a gator on the porch in December?',
          'Brevard and nearby Central Florida counties have been dealing with heavy rain and flooding in recent weeks, and wildlife has been popping up in strange places all over the region. Just '
          "last week a gator kept wandering through downtown Sanford's floodwaters. The reptiles, it seems, are also looking for higher ground and a nice mat to wipe their feet.",
          'If an alligator shows up at your door, do what the Kennedys did: close it, keep your distance and let the pros handle it. Call the FWC Nuisance Alligator Hotline at 866-392-4286 '
          '(866-FWC-GATOR).',
          'Alabama has its charms. But in Alabama, when someone rings at 2 a.m., it is usually just a neighbor who needs a jump.'],
 'sources': [('WFTV', 'https://www.wftv.com/news/local/alabama-family-finds-9-foot-alligator-doorstep-brevard-county/ATYY7TIHMJCYFP7Y4ZLOJHTLNI/')],
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/alabama-family-finds-9-foot-alligator-doorstep-brevard-county/ATYY7TIHMJCYFP7Y4ZLOJHTLNI/'},
{'slug': 'montana-couple-living-in-stolen-rental-car-13-dogs-2-cats-missoula',
 'title': 'Montana Couple Allegedly Lived for Weeks in a Stolen Rental Car With 13 Dogs and 2 Cats',
 'dek': "A sheriff's captain said in ten years he had never smelled a vehicle quite like it. The rental company would like its car back.",
 'category': 'Across America',
 'state': 'Montana',
 'location': 'Missoula, Montana',
 'date': '2026-12-08',
 'emoji': '🐕',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top scene at a snowy Montana gas station on a gray winter morning: a small silver compact rental car absolutely packed with dogs of every size, noses '
                 'pressed to every fogged-up window, two cats perched on the dashboard, a dog bursting out of a half-open door, two sheriff deputies in winter jackets recoiling with hands over their '
                 'noses, mountains in the background, cinematic news-photo look, invented fictional people only, no logos, no gas station branding, no readable text',
 'quick': 'Missoula County deputies responding to a stolen rental car at the Town Pump at the Wye on Dec. 1 found a man inside and a 52-year-old woman who told them the couple had been living in the '
          "car for weeks with 13 dogs and 2 cats, according to Newstalk KGVO. The car had been rented by the man's former employer, who said it would be reported stolen if it wasn't returned. Both "
          'now face a felony vehicle theft charge, criminal mischief and 15 counts of animal cruelty; the animals went to animal control.',
 'body': ['Florida has seen a lot of things crammed into a car. But Montana has just entered the clown-car competition with a serious contender: two people, 13 dogs and 2 cats, in a rental car that '
          'was not technically theirs anymore.',
          "Around 11:19 a.m. on Tuesday, Dec. 1, the Missoula County Sheriff's Department responded to a report of a stolen rental car at the Town Pump at the Wye in Missoula, Newstalk KGVO "
          'reported.',
          '## Who was home',
          'Deputies found a man sitting in the passenger seat, according to the station. Then his 52-year-old girlfriend walked up to the car. She told deputies the couple had been living out of it '
          'for several weeks.',
          'She also told them who else lived there: 13 dogs and 2 cats. That is 15 animals and two adults in one car, or roughly the population density of a Miami condo elevator during Art Basel.',
          'One dog escaped the car covered in feces, KGVO reported. All of the animals were recovered and turned over to animal control.',
          '## How the car became "stolen"',
          'According to the report, a former employer had rented the car for the man. After he was fired, the employer told him to return it about three weeks earlier or it would be reported stolen. '
          'It was reported stolen in the Bozeman area and spotted in Helena before turning up in Missoula.',
          'The couple was reportedly headed to Whitefish so he could start a new job as a traveling CNA. Points for career ambition. Fewer points for the commute vehicle.',
          '## The smell report',
          'Deputies said the car smelled of unbathed dogs, feces and urine, and that they gagged at the odor, KGVO reported. They also found trash, cigarette butts, a feces-covered blue tarp and a '
          'tub of what appeared to be urine.',
          'A sheriff\'s captain said that in ten years he had never seen a vehicle with "a fouler odor or dirtier living conditions." When a Montana lawman who has smelled elk camp says that, you '
          'believe him.',
          '## What happens next',
          'Both face one felony count of theft of a light vehicle, one count of criminal mischief and 15 counts of cruelty to animals, according to KGVO. Both are presumed innocent until proven '
          'guilty.',
          'The rental company, meanwhile, is about to learn the true meaning of the cleaning fee.'],
 'sources': [('Newstalk KGVO', 'https://newstalkkgvo.com/missoula-stolen-rental-car-13-dogs/')],
 'source_name': 'Newstalk KGVO',
 'source_url': 'https://newstalkkgvo.com/missoula-stolen-rental-car-13-dogs/'},
{'slug': 'wisconsin-man-bites-inflatable-snowman-burlington-police-search',
 'title': 'Wisconsin Man Bites an Inflatable Snowman, and Police Want a Word. Meanwhile, Buddy the Elf Gets Caught Short in Indiana',
 'dek': 'The Midwest holiday crime wave of 2026 has two suspects: a man with an appetite for vinyl and a guy in yellow tights on County Road 450 West.',
 'category': 'Across America',
 'state': 'Wisconsin',
 'location': 'Burlington, Wisconsin',
 'date': '2026-12-08',
 'emoji': '⛄',
 'color': '#0369a1',
 'image_prompt': 'Photorealistic, over-the-top nighttime front-yard scene in a snowy small Midwestern town: a fictional man in a winter coat and knit hat leaning in and biting the arm of a giant '
                 'glowing inflatable snowman, which is visibly deflating and slumping sideways, grainy security-camera angle from a porch, holiday lights on a nearby house, a few snowflakes falling, '
                 'cinematic but slightly absurd, invented fictional people only, no logos, no readable text',
 'quick': "Burlington, Wisconsin, police are looking for a man who security video shows biting into the arm of an inflatable snowman in a resident's front yard early Nov. 26, deflating it, according "
          "to WFRV. In northwest Indiana, the La Porte County Sheriff's Office got a report of a man dressed as Buddy the Elf urinating in the 13000 South block of County Road 450 West; he was last "
          'seen in a blue Ford F-150, WKVI reported.',
 'body': ['Florida, relax. The Midwest is trying, and it is trying hard.',
          'Exhibit A comes from Burlington, Wisconsin, where police are hunting for a man who, according to WFRV, bit a snowman. Not a real snowman. An inflatable one. Which is somehow worse, '
          'because a real snowman at least tastes like water.',
          '## The attack',
          "Early on the morning of Nov. 26, a man walked up to an inflatable snowman in a resident's front yard and bit into its arm, deflating it, WFRV reported. Security video captured the whole "
          'thing.',
          'The Burlington Police Department did not hide its confusion. "We\'re not exactly sure what prompted the attack on this innocent inflatable snowman," police said, according to the station.',
          'Innocent is the right word. That snowman was just standing there, full of air and holiday spirit, doing its one job. It never saw it coming, mostly because it does not have real eyes.',
          'Police are asking anyone who recognizes the man to contact Sergeant Wasilevich. No charges or damage estimate had been announced, and the man is presumed innocent until proven guilty. The '
          "snowman's condition is listed as flat.",
          '## Exhibit B: The elf',
          "One state over, in La Porte County, Indiana, the sheriff's office received a report of a man dressed as Buddy the Elf from the Christmas movie, WKVI reported.",
          'Two people told deputies they saw the costumed man urinating in the 13000 South block of County Road 450 West, according to the station. He was last seen driving a blue Ford F-150. His '
          'identity was not released, and no charges were reported.',
          "In a lighthearted social media post, the sheriff's office said Christmas spirit is appreciated but such activities should be kept to appropriate locations, WKVI reported. Translation: the "
          'North Pole has bathrooms, and so does every gas station on the way there.',
          '## The scorecard',
          'So this week the Midwest gave us a snowman biter and a roadside elf. Respectable work. In Florida, of course, the snowman would have been eaten by an actual alligator and the elf would '
          'have been on a golf cart in a Christmas parade.',
          'Keep practicing, Wisconsin. You are getting there.',
          '## Update, Dec. 18',
          'The snowman case is closed, more or less. After the video went viral, the man turned himself in, FOX 9 reported, and police said he was remorseful. The department added that it hopes to see Frosty rise again. He is still presumed innocent.'],
 'sources': [('WFRV Local 5 (via Yahoo News)', 'https://www.yahoo.com/news/articles/wisconsin-police-seek-man-bit-222355998.html'),
             ('FOX 9', 'https://www.fox9.com/news/watch-man-turns-himself-after-video-shows-him-biting-inflatable-snowman'),
             ('WKVI', 'https://wkvi.com/2026/12/man-dressed-as-buddy-the-elf-reported-relieving-himself-in-la-porte-county/')],
 'source_name': 'WFRV Local 5 (via Yahoo News)',
 'source_url': 'https://www.yahoo.com/news/articles/wisconsin-police-seek-man-bit-222355998.html'},
{'slug': 'havana-leaflet-pilot-everglades-emergency-landing-evading-contact',
 'title': "Havana Leaflet Pilot Goes Down in the Everglades, Then Posts That He's Fine and Please Don't Call the Cops",
 'dek': 'Two days after belly-landing in the Keys, the same pilot took off again. The sheriff now says he appears to be dodging everyone looking for him.',
 'category': 'Florida Man',
 'location': 'Everglades National Park, Monroe County',
 'date': '2026-12-07',
 'emoji': '🛩️',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top aerial news-helicopter style scene over the Florida Everglades at golden hour: a tiny white ultralight plane skimming just a few feet above an endless '
                 'river of sawgrass and shallow water, spray kicking up behind it, a confused great blue heron and a sunbathing alligator looking up as it passes, a distant park ranger airboat with '
                 'a spotlight searching in the wrong direction, a few loose paper leaflets drifting in the wake, dramatic orange clouds, cinematic long-lens news-photo look, invented fictional '
                 'people only, no logos, no readable text',
 'quick': 'Steven Edwin Mylrea, the 37-year-old Canadian pilot who dropped pro-democracy leaflets over Havana on Dec. 4 and then belly-landed at Summerland Key, took off again on Sunday, Dec. 6, and '
          "made what the Monroe County Sheriff's Office called an emergency landing or crash somewhere in Everglades National Park. He posted online that he was alive and well and asked people not "
          "to call police, and on Monday the sheriff's office said he remained unaccounted for and appeared to be evading contact while the National Park Service searched.",
 'body': ['Most people who survive a belly landing take a few days off. Maybe a nap. Maybe a Cuban sandwich and a long think about life choices.',
          'Not the Havana leaflet pilot. Two days after his plane slid to a stop on its belly in the Lower Keys, he was back in the air, and by Sunday night the official word from the Monroe County '
          "Sheriff's Office was that he had made an emergency landing or crashed somewhere in Everglades National Park, according to CBS News Miami.",
          '## Previously, on Florida Man',
          "If you missed Friday's episode: a small plane carrying a man and his dog flew over Havana on Dec. 4 and dropped leaflets calling for free elections and free speech in Cuba. It then "
          'belly-landed at the Summerland Key airport. Cuban President Miguel Díaz-Canel called it a clear counter-revolutionary provocation, CBS12 reported.',
          'Authorities identified the pilot as Steven Edwin Mylrea, a 37-year-old Canadian, NBC Miami reported. When reporters asked him on Friday why he flew over Havana, the station said, he '
          'answered with a question of his own, asking who said he did that.',
          'CBS12, citing CBS News Miami, reported that he used the same aircraft for both flights. Yes, the one that had just landed on its tummy.',
          "## Sunday's sequel",
          'On Sunday, Dec. 6, Mylrea was flying again. He livestreamed part of the flight, including stretches of very low flying over water, CBS12 reported. Officials told CBS News Miami he was '
          'flying below radar, which made it hard to pin down where he ended up.',
          "U.S. Customs and Border Protection said the aircraft would not be processed as a foreign arrival, CBS News Miami reported. Then the sheriff's office said it had information that he came "
          'down somewhere in the Everglades.',
          'The Everglades, for the record, is 1.5 million acres of sawgrass, mangroves and alligators. As places to lose a guy go, it is world class.',
          '## The status update',
          'Here is where it gets very Florida. While searchers were looking for him, Mylrea posted on social media that he was alive and well and urged people not to call police, CBS12 reported.',
          'NBC Miami reported that the sheriff\'s office said he was not believed to be in harm\'s way and had posted online suggesting he was OK. By Monday, the sheriff\'s office said he "remains '
          'unaccounted for and appears to be evading contact."',
          'So the search party is looking for a man who has told the internet he is fine and would prefer not to be found. That is less a rescue and more a game of hide-and-seek with a park ranger.',
          '## What happens next',
          "The National Park Service was searching for him Monday, according to NBC Miami, and the sheriff's office said it had not been asked to help and is not leading either investigation. CBP "
          'and Homeland Security Investigations are investigating the circumstances of the flights, CBS News Miami reported. No charges had been announced.',
          'CBS12 reported that Mylrea has said he plans another mission. Somewhere in Monroe County, a deputy just put his head down on his desk.',
          'If you are out on an airboat this week and a small white plane buzzes your hat off, maybe wave. Then call the park service anyway. He asked you not to, but he is not the boss of the '
          'Everglades.'],
 'sources': [('CBS News Miami', 'https://www.cbsnews.com/miami/news/canadian-pilot-leaflets-cuba-plane-crash-florida-everglades-120626/'),
             ('NBC Miami', 'https://www.nbcmiami.com/news/local/pilot-who-flew-over-cuba-is-unaccounted-for-in-the-everglades-mcso-says/3897143/'),
             ('CBS12', 'https://cbs12.com/news/local/canadian-pilot-who-dropped-leaflets-over-cuba-says-he-is-safe-after-everglades-incident-posted-social-media-alive-well-steven-edwin-mylrea')],
 'source_name': 'CBS News Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/canadian-pilot-leaflets-cuba-plane-crash-florida-everglades-120626/'},
{'slug': 'ole-saint-skip-panama-city-bus-roof-10000-toys-stuff-the-bus',
 'title': "Florida Man Moves Onto a School Bus Roof and Won't Come Down Until Panama City Hands Over 10,000 Toys",
 'dek': 'It is his 15th year doing this. Meanwhile in Gainesville, a radio DJ spent nearly four days living on a scissor lift. December in Florida is a hostage situation, but for toys.',
 'category': 'Florida Man',
 'location': 'Panama City, Bay County',
 'date': '2026-12-07',
 'emoji': '🚌',
 'color': '#ca8a04',
 'image_prompt': 'Photorealistic, over-the-top scene in a sunny Florida Panhandle store parking lot: a fictional cheerful middle-aged man in a Santa hat and a bright red flannel shirt standing on '
                 'the roof of a big yellow school bus with a megaphone raised high, a camping chair, a cooler and a sleeping bag set up beside him on the roof, a towering mountain of new unwrapped '
                 'toys, bicycles and stuffed animals piled against the side of the bus, palm trees and a blue December sky, families walking up with toys in their arms, cinematic news-photo look, '
                 'invented fictional people only, no logos, no store signs, no readable text',
 'quick': 'For the 15th year, Panama City toy-drive organizer Skip Bondur, known as "Ole Saint Skip," is climbing onto the roof of a school bus for the Stuff the Bus drive, and says he won\'t come '
          'down until it collects 10,000 toys. The drive kicked off Sunday, Dec. 6, at the Walmart on 23rd Street, and the toys go to local kids through Toys for Tots. In Gainesville the same '
          'weekend, radio DJ Harley Roxx spent nearly four days living on a scissor lift above a parking lot for a Bikes or Bust drive.',
 'body': ['Some people mark the start of the holidays by hanging lights. In Panama City, one man marks it by moving onto the roof of a school bus and refusing to come down.',
          'His name is Skip Bondur, but around town he goes by "Ole Saint Skip." For the 15th year in a row, he is climbing on top of a school bus for the Stuff the Bus toy drive, and he says he is '
          'staying up there until the community donates 10,000 toys, WJHG reported. That is not a publicity stunt. Well, it is. But it is a publicity stunt with a very clear exit plan.',
          '## The terms of the standoff',
          'Stuff the Bus officially kicked off Sunday, Dec. 6, in the parking lot of the Walmart on 23rd Street, according to WJHG. Organizers want new, unwrapped toys for kids of all ages, and Toys '
          'for Tots will hand them out through local agencies.',
          'Bondur told the station he is hoping his part amounts to about 10 days on the roof of a school bus, shouting for toys. His philosophy is simple: "If we all do our little, nobody has to do '
          'a lot." Ten days on a bus roof is a pretty big little, but nobody is going to argue with a man that committed.',
          'The track record backs him up. Bondur said Stuff the Bus has collected about 200,000 toys over its first 14 years. He was quick to hand the credit to the people who showed up with the '
          'toys, not to the guy on the roof.',
          '## The wrestling connection',
          "Bondur also organizes Guardians Legacy, which he describes as a family-friendly, faith-based pro-wrestling show, WJHG reported. This month's show doubled as a toy collection, with two "
          'teams of girls competing to bring in the most toys. The losing team, Bondur said, takes a pie to the face.',
          'So to recap: wrestling, pie, a man living on a school bus. If you are wondering whether this is the most Panhandle sentence ever written, the answer is yes.',
          '## Meanwhile, 20 feet over Gainesville',
          'Bondur is not the only Floridian who decided the best place to spend early December was somewhere up high and uncomfortable. In Gainesville, Rock It 100.5 DJ Harley Roxx lived and '
          'broadcast from a scissor lift more than 20 feet above a parking lot starting Thursday afternoon, Dec. 3, according to WCJB.',
          'She was raising awareness for Bikes or Bust, a first-year drive collecting new bicycles, helmets and unwrapped toys for Toys for Tots outside Saucy by KFC on West University Avenue. She '
          'was expected to come down Sunday between noon and 1 p.m., after nearly four days aloft, WCJB reported.',
          'How do you survive four days on a lift? Roxx told the station a nearby business, Corduroys, gave her a bean bag style chair that made things a lot better. She also said she played '
          "Fortnite for seven hours straight and watched her husband's band perform over FaceTime. That is not roughing it. That is a studio apartment with a view.",
          '## Why Florida does this',
          'Every December, somebody in Florida climbs onto something tall for charity. It works because you cannot ignore a person living on top of a bus. You drive past, you feel guilty, you go buy '
          'a remote-control truck. The system is flawless.',
          'If you are near Panama City, the bus is parked at the 23rd Street Walmart and the man on top would very much like to come home eventually. Bring a new, unwrapped toy. Every one of them '
          'gets Ole Saint Skip a little closer to the ground.'],
 'sources': [('WJHG', 'https://www.wjhg.com/2026/12/06/ole-saint-skip-stay-bus-roof-until-stuff-bus-drive-reaches-10000-toys/'),
             ('WCJB', 'https://www.wcjb.com/2026/12/06/radio-dj-spends-days-scissor-lift-gainesville-raise-awareness-toys-tots/'),
             ('WCJB (Dec. 5 report)', 'https://www.wcjb.com/2026/12/06/gainesville-radio-dj-lives-scissor-lift-toys-tots-drive/')],
 'source_name': 'WJHG',
 'source_url': 'https://www.wjhg.com/2026/12/06/ole-saint-skip-stay-bus-roof-until-stuff-bus-drive-reaches-10000-toys/'},
{'slug': 'alturas-circle-k-4am-beer-refused-threats-polar-pop-17-counts',
 'title': 'Florida Man Denied Beer at 4 a.m. Allegedly Threatens Circle K Clerk, Walks Out With a Polar Pop Instead',
 'dek': 'Deputies say the night ended with a Taser, threats against their families and 17 criminal counts. The fountain drink was not paid for.',
 'category': 'Florida Man',
 'location': 'Alturas, Polk County',
 'date': '2026-12-07',
 'emoji': '🥤',
 'color': '#dc2626',
 'image_prompt': 'Photorealistic, over-the-top 4 a.m. scene outside a rural Central Florida convenience store glowing under harsh fluorescent canopy lights: a fictional disheveled man in a tank top '
                 'and flip-flops storming out the glass doors clutching an absurdly giant foam fountain-drink cup with a straw, a fictional deputy in a green uniform striding toward him, a nervous '
                 'fictional clerk peeking from behind the counter inside, orange groves and pitch-black sky beyond the parking lot, moths swarming the lights, grainy security-camera still look, '
                 'invented fictional people only, no logos, no brand colors, no readable text',
 'quick': 'Polk County deputies say a 36-year-old man tried to buy beer at the Circle K in Alturas at 4 a.m. Sunday, Dec. 6, and threatened to kill the clerk when he was refused. Deputies say he '
          'then walked out with an unpaid Polar Pop, shoved and hit the responding deputy, was Tased, and kept threatening deputies and their families after he was handcuffed. He was booked on 17 '
          'criminal counts, including battery on a law enforcement officer.',
 'body': ['Every Floridian has been told no at a convenience store at least once. The machine is down. The hot dogs are gone. It is 4 a.m. and the beer is not for sale. Most of us shrug and buy a '
          'Gatorade.',
          "According to the Polk County Sheriff's Office, one Alturas man took it a little harder than that.",
          '## The 4 a.m. order',
          'Deputies say the 36-year-old walked into the Circle K in Alturas, a small Polk County community, at 4 a.m. on Sunday, Dec. 6, and tried to buy beer, FOX 13 reported. The clerk refused to '
          'sell alcohol at that hour.',
          'That is where, according to deputies, things went sideways. The man got angry, caused a disturbance inside the store and told the clerk he would kill him for refusing the sale, the '
          "sheriff's office said.",
          '## The consolation prize',
          "When someone called the sheriff's office, deputies say the man grabbed a Polar Pop fountain drink and walked out without paying for it.",
          'Let the record show: he came for beer and left with a soda. That is the convenience store equivalent of storming out of a steakhouse with a dinner roll.',
          '## The deputy arrives',
          'A deputy arrived and told the man he was being detained for the investigation, according to FOX 13. Deputies say he refused to comply and announced, "You\'re not going to take me!"',
          'He was, in fact, taken. Deputies say he pushed the deputy and hit him in the chest, and the deputy used a Taser before taking him into custody.',
          'Even in handcuffs, deputies say, he kept going, repeatedly telling the deputies on scene that he was going to shoot each of them and kill their families.',
          '## The tab',
          'He was booked on 17 criminal counts in all, a mix of felonies and misdemeanors that includes battery on a law enforcement officer and threatening public servants, according to FOX 13. '
          'Under Florida law, battery on a law enforcement officer doing their job is reclassified from a first-degree misdemeanor to a third-degree felony.',
          'For those keeping score at home: one fountain drink, zero beers, 17 counts.',
          'These are allegations, and the man is presumed innocent until proven guilty in court. But the lesson from Alturas is pretty clear: when the clerk says no beer at 4 a.m., the correct '
          'response is to go home, drink some water and try again at a reasonable hour. The Polar Pop is not worth it.'],
 'sources': [('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/man-arrested-accused-threatening-kill-circle-k-store-clerk-alturas-not-selling-him-beer-pcso'),
             ('Florida Statutes 784.07 (battery on a law enforcement officer)', 'https://www.flsenate.gov/Laws/Statutes/2025/784.07')],
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/man-arrested-accused-threatening-kill-circle-k-store-clerk-alturas-not-selling-him-beer-pcso'},
{'slug': 'throwback-hurricane-andrew-flamingos-zoo-miami-bathroom',
 'title': "Throwback: When Hurricane Andrew Sent Miami's Flamingos to the Bathroom",
 'dek': 'Throwback: In August 1992, zookeepers herded a flock of flamingos into the zoo restrooms. The photo became Florida legend.',
 'category': 'Wild Florida',
 'location': 'Miami, Miami-Dade County',
 'date': '2026-12-07',
 'emoji': '🦩',
 'color': '#db2777',
 'image_prompt': 'Photorealistic, over-the-top vintage early-1990s news photo look: a crowd of bright pink flamingos packed into an old black-and-white tiled public restroom, standing next to the '
                 'sinks and between the stalls, a few peeking out from under a sink, one admiring itself in the mirror, puddles on the floor, a single bare light bulb, storm debris and palm fronds '
                 'visible through a small high window, slightly grainy film texture, no people, no logos, no readable text',
 'quick': 'Throwback to Aug. 24, 1992: after Hurricane Andrew slammed into South Florida with 165 mph winds and flattened the flamingo habitat at what was then Miami Metrozoo, zoo workers rounded up '
          "the flock and sheltered it in the zoo's restrooms. Zoo Miami's Ron Magill snapped a photo of flamingos standing by the sinks and stalls that became legendary in Florida. The zoo later "
          'built a storm-proof flamingo habitat so the birds can be herded inside without the bathroom detour.',
 'body': ['Every Florida hurricane kit has the basics: water, batteries, canned goods, a bathroom to hide in. In 1992, a whole flock of flamingos got the memo.',
          'This is a Florida Throwback. Hurricane Andrew made landfall in South Florida on Aug. 24, 1992, with 165 mph winds, according to FOX Weather. And among the many strange images that came '
          'out of that storm is one Floridians still pass around: a gang of very pink, very confused flamingos standing around a zoo restroom.',
          '## The house of cards',
          'Before Andrew, the flamingos at what was then Miami Metrozoo lived out on an open lake near the zoo entrance, FOX Weather reported. When the Category 5 storm hit, it demolished their '
          'habitat. Zoo Miami communications director Ron Magill recalled that the entire structure "came down like a house of cards."',
          'That left dozens of long-legged, easily startled birds exposed and zoo staff scrambling for somewhere solid to put them. The answer was the same one every Floridian eventually arrives at: '
          'the bathroom.',
          '## Catching flamingos is not easy',
          'Magill, who has been with the zoo for four decades, told FOX Weather that catching the flamingos and carrying them into the restrooms was "a big thing." Anyone who has tried to get a cat '
          'into a carrier can imagine doing it with a bird that is mostly legs and neck.',
          'Once they were inside, Magill grabbed a quick picture. He described flamingos standing next to the sinks and the stalls, some hiding under the sink, all of them giving the humans a look '
          'that said this was not where they belonged. He also said the improvised shelter did what it needed to do: it saved their lives.',
          "His black-and-white bathroom photo is, in FOX Weather's words, legendary in Florida. It is the pinkest thing that has ever happened in a public restroom.",
          '## The flamingos got an upgrade',
          'Andrew changed how the zoo plans for storms. FOX Weather reported that the zoo later built a new, storm-proof flamingo exhibit, with construction starting in 2013, that is home to more '
          'than 40 flamingos. Magill said the old aviary was built for $3 million and the new one cost $13 million, with metal center poles built to one of the strictest building codes in the '
          'country.',
          'The new design includes a building by the lake, and the flamingos have been trained to walk right into it. No more chasing birds across the grounds before a storm. No more bathroom '
          'stalls.',
          '## Why it still makes us smile',
          "Hurricane Andrew was a devastating storm, and nothing about that is funny. The flamingos are the exception, because they lived, and because the image of a flock of Florida's unofficial "
          'mascots crammed in next to the paper towel dispenser is exactly how this state handles a crisis: improvise, survive and take a picture.',
          'So the next time a storm rolls in and you are hunkered down in the hall bathroom with the dog and the good flashlight, remember you are part of a proud Florida tradition. The flamingos '
          'did it first.'],
 'sources': [('FOX Weather', 'https://www.foxweather.com/weather-news/zoo-miami-workers-wrangled-flamingos-into-a-bathroom-after-hurricane-andrew-destroyed-their-habitat'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/zoo-miami-workers-wrangled-flamingos-into-a-bathroom-after-hurricane-andrew-destroyed-their-habitat')],
 'source_name': 'FOX Weather',
 'source_url': 'https://www.foxweather.com/weather-news/zoo-miami-workers-wrangled-flamingos-into-a-bathroom-after-hurricane-andrew-destroyed-their-habitat'},
{'slug': 'utah-wild-turkeys-crash-through-window-bountiful-thanksgiving-dinner',
 'title': 'Utah Family Sits Down to Thanksgiving Turkey. Three Live Ones Crash Through the Window.',
 'dek': 'The birds ran laps around the living room. Dad went back for seconds out of spite.',
 'category': 'Across America',
 'state': 'Utah',
 'location': 'Bountiful, Utah',
 'date': '2026-12-07',
 'emoji': '🦃',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top Thanksgiving chaos inside a cozy suburban living room: three huge wild turkeys mid-flap bursting through a shattered picture window in an explosion of '
                 'glass and feathers, a fictional family frozen at a dining table loaded with a golden roasted turkey, mashed potatoes and pie, plates in hand and mouths open, feathers floating in '
                 'the air, snowy Utah foothills and a mountain view through the broken window, cinematic slow-motion movie-still look, invented fictional people only, no logos, no readable text',
 'quick': 'A Bountiful, Utah, family was scooping Thanksgiving dinner onto their plates around 2 p.m. on Nov. 26 when three wild turkeys crashed through a window and ran around the living room, KUTV '
          'reported. Two escaped through the broken window; the third was stunned after hitting another window, and the family carried it outside, where it revived and flew off. Seven neighbors '
          'showed up with ladders to board up the window, and nobody was hurt.',
 'body': ["Florida gets a lot of grief for its wildlife walking into people's homes. Gators in garages, iguanas in toilets. So it is only fair to report that this Thanksgiving, Utah had a home "
          'invasion of its own. It was poultry.',
          'A family in Bountiful, Utah, had just sat down to Thanksgiving dinner when three wild turkeys came through the window, KUTV reported. Not the oven kind. The flapping, very much alive '
          'kind.',
          '## The worst possible timing',
          'Dallin Lundin told the station his family had spent the day running a turkey trot and playing football. Around 2 p.m., the food was ready and they were literally scooping it onto their '
          'plates when they heard what he called the loudest crashing noise you can imagine.',
          'Three large birds burst through a window and started running around the living room, leaving feathers and droppings behind, according to KUTV. One tried to leave through another window. '
          'That window, to its credit, held.',
          'Lundin described it as a slow-motion experience, watching it unfold while his brain refused to explain why three large birds were in his house.',
          '## The getaway',
          'Two of the turkeys eventually found their way back out through the broken window, the station reported. The third was stunned after hitting the window that held. The family carried it '
          'outside, where it came to and took off. So, for the record, all three turkeys survived Thanksgiving, which is more than you can say for the one on the table.',
          'The family lives near the Bountiful Temple, where wild turkeys are a familiar sight, KUTV said. Lundin said they often see them in the yard or hear them land on the roof. His theory: the '
          'birds were gliding down the hill with a lot of speed and, for some reason, made a hard right turn straight into the window.',
          '## Irony, served hot',
          'Lundin was very aware of the timing. "We were about to eat turkey," he told KUTV, adding that the irony was not lost on anyone.',
          'His younger child thought someone was breaking in and ran to hide in a bedroom. But the real heroes showed up fast: within five minutes, Lundin said, at least seven neighbors were up on '
          '30-foot ladders boarding the window and helping clean up.',
          '## The power move',
          'As for dinner, it went on. Lundin told the station he went back for seconds to show the turkeys he was not afraid of them.',
          'Florida, take notes. When nature crashes the party, you do not call it a night. You board up the window, thank the neighbors and get another plate. Utah may not have gators, but it '
          'clearly has the right attitude.'],
 'sources': [('KUTV', 'https://kutv.com/news/local/three-wild-turkeys-crash-through-bountiful-familys-window-on-thanksgiving')],
 'source_name': 'KUTV',
 'source_url': 'https://kutv.com/news/local/three-wild-turkeys-crash-through-bountiful-familys-window-on-thanksgiving'},
{'slug': 'washington-man-suv-hanging-over-klickitat-river-walks-home-search',
 'title': 'Washington Man Leaves His SUV Dangling Over a River and Goes Home. Rescuers Search the Water.',
 'dek': 'Crews roped down to the wreck and found nobody. Police found him at his house, fine.',
 'category': 'Across America',
 'state': 'Washington',
 'location': 'Klickitat County, Washington',
 'date': '2026-12-07',
 'emoji': '🚙',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top morning scene in a rocky Pacific Northwest river canyon: a muddy SUV hanging nose-down over a steep embankment just above a rushing green river, held '
                 'by a scraggly tree, fictional firefighters in yellow gear rappelling on ropes toward it, a search-and-rescue boat in the water below, and in a small inset-style background on the '
                 'ridge a cozy house where a fictional man in a bathrobe sips coffee on the porch, totally unbothered, misty evergreen hills, cinematic news-photo look, invented fictional people '
                 'only, no logos, no readable text, license plate blank',
 'quick': 'Firefighters in Klickitat County, Washington, found an SUV down an embankment and hanging near the Klickitat River on Highway 142 just before 9 a.m. Wednesday, Dec. 2, and started '
          'organizing a search in case anyone had been thrown into the water, KPTV reported. Washington State Patrol troopers instead found the driver at his nearby home, unhurt; he said he was '
          'alone in the car. He was cited for second-degree negligent driving.',
 'body': ['There is an unwritten rule of car crashes: you stay with the car. Exchange insurance. Call somebody. Maybe cry a little. One driver in Washington state went with a different plan. He went '
          'home.',
          'Just before 9 a.m. on Wednesday, Dec. 2, firefighters with the Lyle Fire & Rescue District were sent to a crash near milepost 3 on Highway 142, along the Klickitat River, KPTV reported.',
          '## The scene',
          'What they found looked bad. An SUV had gone down an embankment and was hanging precariously near the river, according to the fire district. Klickitat County Search & Rescue was called '
          'too, in case one or more people had been thrown into the water.',
          'Crews ran a rope line down to the SUV to check for anyone inside or nearby. There was nobody. No driver, no passengers, no note on the dashboard reading "be right back."',
          '## Meanwhile, at the house',
          'While the search and rescue effort was getting organized, officers went to the address where the car was registered, KPTV reported. It was nearby.',
          'There, Washington State Patrol troopers found the driver. He told them he had been the only person in the car and was not hurt. The search was called off, and only officers stayed at the '
          'scene to finish the investigation, the fire district said.',
          '## The tab',
          'According to the State Patrol, the man is cooperating with the investigation. He was cited for second-degree negligent driving.',
          'To be clear, a citation is not a conviction, and the man is presumed innocent unless a court says otherwise. But it is hard not to picture the timeline: SUV goes over the edge, driver '
          'climbs out, looks at the river, looks at the car, decides it is a problem for later, and walks home for a sandwich.',
          '## A friendly reminder from Florida',
          'Here in Florida, we know a thing or two about vehicles ending up near water. We have canals on every corner. And the one thing every rescuer will tell you is that an empty car near water '
          'makes them assume the worst, because it usually means somebody might be in it.',
          'So if you ever leave your car hanging off a riverbank, do the first responders a favor and call 911 before you put the kettle on. They had a whole rope system set up for you.'],
 'sources': [('KPTV', 'https://www.kptv.com/2026/12/03/man-crashes-suv-down-embankment-klickitat-county-leaves-car-goes-home/')],
 'source_name': 'KPTV',
 'source_url': 'https://www.kptv.com/2026/12/03/man-crashes-suv-down-embankment-klickitat-county-leaves-car-goes-home/'},
{'slug': 'florida-backs-up-state-government-data-in-space-lonestar-starvault',
 'title': 'Florida Is Backing Up State Government Records in Outer Space. Hurricanes, Meet Orbit.',
 'dek': 'The pitch: keep a copy of the state\'s critical files somewhere no storm surge, cyberattack or "rogue AI" can reach. Like, say, a satellite.',
 'category': 'Wild Florida',
 'location': 'St. Petersburg, Pinellas County',
 'date': '2026-12-06',
 'emoji': '🛰️',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top cinematic scene: a gleaming satellite orbiting high above a glowing nighttime view of the Florida peninsula from space, a swirling hurricane spinning '
                 'harmlessly off the Gulf coast below, while a comically large old-fashioned metal filing cabinet with drawers spilling paper folders floats tethered to the satellite, a fictional '
                 'astronaut in a white suit calmly filing a manila folder into a drawer, tiny palm trees visible along the coastline far below, dramatic sunrise light on the curve of the Earth, '
                 'movie-still look, invented fictional people only, no logos, no flags, no readable text',
 'quick': "Space Florida, the state's aerospace finance and development agency, has picked St. Petersburg-based Lonestar Data Holdings for a pilot program that stores selected state government data "
          'on satellites in orbit. Lonestar says it is the first government purchase of orbital data storage in the world, and the first agencies in the pilot are FDOT, the Department of Management '
          'Services and the Department of Corrections. The goal is a backup copy far away from hurricanes, cyberattacks and other Earth-bound disasters.',
 'body': ['Every Floridian has a hurricane box. Flashlight, batteries, the deed to the house in a gallon freezer bag. The state of Florida just took that idea and launched it into orbit.',
          "Space Florida, the state's aerospace finance and development authority, has chosen St. Petersburg-based Lonestar Data Holdings to store critical state government data on satellites "
          'circling the planet, according to WFTV and FOX 13. Lonestar says Florida is the first government anywhere to buy orbital data storage. Your tax records have never been so well traveled.',
          '## The cosmic filing cabinet',
          'FOX 13 described the setup as giant hard drives orbiting Earth. Data goes up from facilities on the ground to satellites carrying storage devices, then comes back down when it is needed.',
          'The system is called StarVault. According to WFTV, it pairs storage in orbit that cannot be changed once written with secure systems on the ground. It is meant to sit alongside the '
          "state's existing data centers and cloud services, not replace them. Think of it as the spare key under the mat, if the mat were a few hundred miles up.",
          'The pilot will test how chosen government data can be protected, kept and recovered, and it will show off secure delivery and retrieval of encryption keys, WFTV reported. The first '
          'agencies taking part are the Florida Department of Transportation, the Department of Management Services and the Department of Corrections, FOX 13 said.',
          '## Why put it in space',
          'Because this is Florida, and Florida has a list. WFTV said hurricanes, cyberattacks, threats powered by artificial intelligence and regional infrastructure failures are all putting '
          'pressure on the usual ways of protecting data.',
          'Lonestar founder and chairman Christopher Stott put it more colorfully to FOX 13, saying the company is keeping the state\'s critical data "away from the rogue AIs and hurricanes." He '
          'also said the system runs on solar power and radiates its heat into space, so it does not need water for cooling. No storm surge. No flooded server room. No guy named Gary who unplugged '
          'the wrong thing.',
          "Space Florida President and CEO Rob Long said the state's space industry has entered a new era in which space infrastructure can deliver essential services back on Earth, WFTV reported. "
          'State Sen. Clay Yarborough added that Floridians count on state services running around the clock.',
          '## The all-Florida launch crew',
          "The project leans hard on home-state companies. According to WFTV, Jacksonville's Cecil Spaceport is handling ground infrastructure. Flexential, with sites in Tampa Bay and Fort "
          'Lauderdale, and EdgeConneX in Jacksonville are supplying data centers on the ground. Sidus Space on the Space Coast will host StarVault aboard its LizzieSat spacecraft.',
          '## Florida has done this before. On the Moon.',
          "This is not the state's first trip off the planet with a thumb drive. Florida previously stored data for Space Florida and the state's Geographic Information Office on Lonestar's lunar "
          'missions in 2024 and 2025, WFTV and FOX 13 reported. So somewhere on or near the Moon, there is already a little piece of Florida paperwork.',
          'Neither station reported what the pilot costs or exactly when it will start. FOX 13 said Lonestar plans to offer space storage to private businesses in 2027.',
          'So the next time your county office says the system is down, take comfort. The backup is fine. It is just a little hard to drive to.'],
 'sources': [('WFTV Channel 9', 'https://www.wftv.com/news/local/florida-will-back-up-state-data-space/KAGQMD4TQRHNXMBYK7SARH3TZE/'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/why-florida-is-sending-critical-government-records-outer-space')],
 'source_name': 'WFTV Channel 9',
 'source_url': 'https://www.wftv.com/news/local/florida-will-back-up-state-data-space/KAGQMD4TQRHNXMBYK7SARH3TZE/'},
{'slug': 'lake-wales-sumica-park-illegal-dumping-dead-peoples-checks-father-son',
 'title': "Florida Man Hauls a Demolition Job to a Polk County Park, Dead People's Checks Included",
 'dek': 'The landfill said no. Deputies say the park did not get a vote. Then he got re-arrested while bonding out.',
 'category': 'Florida Man',
 'location': 'Lake Wales, Polk County',
 'date': '2026-12-06',
 'emoji': '🚛',
 'color': '#78350f',
 'image_prompt': 'Photorealistic, over-the-top daytime scene in the sandy parking area of a quiet Central Florida nature park ringed by pine flatwoods and palmettos: a towering, absurd heap of '
                 'demolition debris, broken drywall, a toilet, a recliner, lumber, roofing shingles and stuffed trash bags piled taller than a pickup truck, a battered work trailer parked beside it, '
                 'loose envelopes and paper checks fluttering in the breeze, two fictional sheriff deputies in green uniforms standing with clipboards and deeply unimpressed expressions, a wooden '
                 'park sign with no readable text, bright harsh Florida sun, news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Polk County deputies say a 38-year-old St. Cloud man hired to tear down a structure and haul away the debris dumped it in the parking area of Sumica Park near Lake Wales instead, along '
          'with mail and checks belonging to a deceased person. He and his 17-year-old son were arrested Dec. 1, and on Dec. 3 deputies re-arrested him at the jail as he was bonding out, adding a '
          'charge for an earlier dumping trip in March. He faces a long list of charges, including felony illegal dumping, grand theft and falsely claiming to be a licensed contractor.',
 'body': ['Every Floridian knows the rule: what goes into the trailer goes to the dump. Apparently that rule has a loophole, and according to Polk County deputies, the loophole is a public park.',
          "The Polk County Sheriff's Office says a 38-year-old St. Cloud man was hired to demolish a structure and cart off the remains, then unloaded the whole mess in the parking area of Sumica "
          'Park near Lake Wales. Household trash. Construction materials. And, in a detail nobody asked for, mail and checks belonging to a deceased person.',
          '## The pile that talked',
          "Polk County's parks and recreation staff reported a large pile of debris in the park, WWSB reported. Detectives did what detectives do with a giant pile of somebody else's stuff: they "
          'went through it, and traced it back to a recently sold property.',
          'At that property, deputies say, they found the man, who told them the new owners had hired him to tear down a structure and dispose of the debris. He said he had taken the waste to two '
          'disposal sites. He could produce a receipt for one, according to FOX 13.',
          'Then a co-worker talked. He told detectives that a landfill turned them away because the load had mixed materials in it, and that the man then dumped it at Sumica Park instead. The '
          'co-worker also said it was not the first time: the man had dumped waste at the same park back in March, deputies say.',
          "The checks? Deputies have not said how a deceased person's mail and checks ended up in the pile, FOX 13 reported. Somewhere, a probate attorney just felt a chill.",
          '## The deposit and the license',
          "According to the sheriff's office, the property owner paid a $1,700 deposit and was scheduled to pay another $3,700 for the demolition and cleanup. The owner believed he had hired a "
          'licensed contractor and did not know anything about the dumping. Investigators say the man did not have the license required for demolition work.',
          'That one detail turns a messy job into a much longer charge sheet. Deputies charged him with grand theft, communicating to defraud, falsely identifying himself as a licensed contractor '
          'and two counts of failing to obtain permits, on top of felony illegal dumping and maintaining a nuisance injurious to health.',
          '## Father, son and the 25-foot rule',
          'Deputies arrested the man on Dec. 1. They say he advanced toward them despite commands to stop, told his co-worker not to talk to investigators and resisted arrest. That added two counts '
          "of resisting without violence, witness tampering and a charge under Florida's HALO law, which makes it a crime to approach first responders after being told to stay back.",
          "His 17-year-old son, who deputies say had come along on the dumping trip, showed up at the scene with his mother. According to the sheriff's office, the teen shouted profanities, took an "
          'aggressive stance when told to stay put and resisted when officers arrested him. He faces charges of felony illegal dumping, assault on a law enforcement officer and resisting without '
          'violence. His father picked up a charge of contributing to the delinquency of a minor.',
          'Sheriff Grady Judd was not in a forgiving mood about the park. "We will not tolerate individuals who use them as illegal dumping grounds," he said, according to FOX 13.',
          '## Round two at the jail',
          'On Dec. 3, deputies learned the man was in the middle of bonding out of jail, WWSB reported. They met him there and arrested him again, this time on a second felony illegal dumping charge '
          'tied to the March trip. It is the law enforcement version of one more thing before you go.',
          "Under Florida's litter law, dumping more than 500 pounds of waste, or dumping it for a commercial purpose, is a third-degree felony that can carry up to five years in prison.",
          'All of these are accusations, and both father and son are presumed innocent until proven otherwise in court. But the lesson for every weekend demolition crew in Polk County is pretty '
          "simple: if the landfill turns you away, the answer is a different landfill. Not the park. And definitely not with somebody's checks in the pile."],
 'sources': [('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/st-cloud-man-17-year-old-son-face-felony-charges-lake-wales-park-dumping'),
             ('WWSB ABC7 Sarasota', 'https://www.mysuncoast.com/2026/12/04/st-cloud-man-17-year-old-son-arrested-after-debris-dumped-lake-wales-park/')],
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/st-cloud-man-17-year-old-son-face-felony-charges-lake-wales-park-dumping'},
{'slug': 'sarasota-former-it-director-city-iphone-traced-colombia-grand-theft',
 'title': "Sarasota's Former IT Director Charged After a City iPhone Turns Up in Colombia",
 'dek': 'A Cosmic Orange iPhone 17 Pro Max vanished from his desk. Apple says it surfaced about 1,500 miles away.',
 'category': 'Florida Man',
 'location': 'Sarasota, Sarasota County',
 'date': '2026-12-06',
 'emoji': '📱',
 'color': '#ea580c',
 'image_prompt': 'Photorealistic, over-the-top split-scene image: on the left, a tidy government office cubicle in a Florida city hall with an empty open phone box sitting on a desk under a single '
                 'dramatic spotlight, a fictional detective in a blazer holding a magnifying glass over it; on the right, a sunny colorful street in a Caribbean-coast Colombian city with a fictional '
                 'woman posing proudly with a bright orange smartphone and its box, palm trees and pastel buildings, the two halves joined by a glowing dotted line like a map route, cinematic '
                 'lighting, vivid color, invented fictional people only, no logos, no Apple logo, no readable text',
 'quick': "The City of Sarasota's former longtime IT director, 52, was arrested Nov. 24 on a grand theft charge after police say an orange iPhone 17 Pro Max, ordered using another employee's upgrade "
          'and left on his desk, vanished. Apple records tied the phone to a woman in Valledupar, Colombia, according to the arrest affidavit. He worked for the city from 2014 until early November '
          'and was fired after being placed on leave.',
 'body': ['Most people who lose a work phone find it in a couch cushion. The City of Sarasota found its missing iPhone in Colombia, police say, and the former IT director who was supposed to have it '
          'is now facing a felony.',
          "Sarasota police arrested the city's former longtime IT director, 52, on Nov. 24 on one count of grand theft for property worth between $750 and $5,000, according to WWSB and FOX 13. The "
          'property in question is a single Cosmic Orange iPhone 17 Pro Max with 256 gigabytes of storage. Retail price: $1,199.99.',
          '## The upgrade that was not his',
          "According to a probable cause affidavit described by FOX 13, the director was not eligible for a phone upgrade himself. So, police say, he had a city employee use another employee's "
          'Verizon upgrade to order the phone and put it on his desk.',
          'The city\'s interim IT director told investigators he made the request, WWSB reported. FOX 13 says the affidavit quotes the instruction this way: "someone is eligible, find someone who '
          'is."',
          'The trade-in math did not work out, either. Because the exchange was not even, the city paid an $800 overage, according to both stations. So taxpayers did not just lose a phone. They paid '
          'extra for the privilege.',
          '## Where in the world is the iPhone',
          'Once it landed on his desk, the phone was never seen at City Hall again, police say. So detectives went to the one company that always knows where an iPhone ended up.',
          "Police subpoenaed Apple on Nov. 6 using the phone's serial number, FOX 13 reported. Apple's records came back Nov. 23 and tied the device to a woman in Valledupar, Colombia. A detective "
          'also found social media photos, dated Aug. 11, showing the woman holding an orange iPhone and posing next to its box.',
          'Police have not explained how the phone got from a Sarasota office to northern Colombia, or what the relationship is, according to both reports. When detectives tried to ask the '
          "director's ex-wife, the affidavit says she refused to answer questions, FOX 13 reported.",
          "A circuit judge signed the arrest warrant on Nov. 23, the same day Apple's records came back. He was arrested in Bradenton the next day.",
          '## From the server room to the courtroom',
          "City records show he worked as IT director from Nov. 17, 2014, until Nov. 5, 2026, FOX 13 reported. He was placed on administrative leave and then fired. The city's only public comment so "
          'far is that the investigation is ongoing.',
          'Grand theft of property worth $750 to $5,000 is a third-degree felony in Florida, which can carry up to five years in prison and a $5,000 fine. Police have not said whether more charges '
          'are coming or whether anything else is missing, FOX 13 reported.',
          'He is presumed innocent, and the case will play out in court. But for every city employee eyeing the shiny new phone in the supply closet, a gentle reminder: the phone has a serial '
          'number, the company keeps records, and those records apparently travel even farther than the phone does.'],
 'sources': [('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/former-sarasota-director-arrested-after-missing-city-iphone-traced-colombia'),
             ('WWSB ABC7 Sarasota', 'https://www.mysuncoast.com/2026/12/02/former-sarasota-it-director-arrested-grand-theft-allegation-involving-iphone/')],
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/former-sarasota-director-arrested-after-missing-city-iphone-traced-colombia'},
{'slug': 'arcadia-foreclosed-home-cleaning-crew-finds-live-cold-war-riot-grenade',
 'title': 'Cleaning Crew Finds a Live Cold War Riot Grenade in a Box of Junk at a DeSoto County Home',
 'dek': 'Most foreclosure cleanouts turn up old magazines and a broken lamp. This one needed an X-ray and a call to MacDill.',
 'category': 'Wild Florida',
 'location': 'Arcadia, DeSoto County',
 'date': '2026-12-06',
 'emoji': '💣',
 'color': '#3f6212',
 'image_prompt': 'Photorealistic, over-the-top night scene inside a cluttered, dusty living room of an old rural Florida house being cleaned out: an open cardboard box of random junk, old Christmas '
                 'lights, a rotary phone, VHS tapes, with a vintage olive-drab military grenade sitting right on top glowing under a flashlight beam, two fictional cleaning crew workers in rubber '
                 'gloves and face masks frozen mid-step backing toward the door with wide eyes, red and blue sheriff lights flashing through the front window, cinematic dramatic lighting, news-photo '
                 'look, invented fictional people only, no logos, no readable text',
 'quick': 'A cleaning crew working at a foreclosed home in Arcadia opened a box of miscellaneous items Tuesday night, Dec. 1, and found what looked like a grenade. DeSoto County deputies secured it, '
          "and the Sarasota County Sheriff's Office bomb squad X-rayed it and found a live Cold War or Vietnam War-era riot-control grenade filled with CN, a chemical irritant. Nobody was hurt, and "
          'officials contacted MacDill Air Force Base to confirm the findings.',
 'body': ['Cleaning out a house after the owners are gone is usually a parade of the ordinary. Old receipts. A drawer of mystery keys. Christmas decorations from three presidencies ago.',
          'In Arcadia this week, a cleaning crew opened a box of odds and ends and found something that does not belong in any junk drawer: a live riot-control grenade from the Cold War era, '
          "according to the DeSoto County Sheriff's Office.",
          '## The box',
          'The home had gone into foreclosure after its owners died, WWSB and FOX 13 reported. On Tuesday night, a crew hired to clean it out was going through a box of miscellaneous items when they '
          'spotted what appeared to be a grenade.',
          'They did exactly what you are supposed to do, which is also exactly what every instinct screams: they backed away and called for help. The sheriff\'s office later said the crew "did the '
          'right thing by backing away and calling authorities."',
          'DeSoto County deputies responded and placed the device in an explosives containment box. No one was hurt.',
          '## The X-ray',
          "This is where a normal week in DeSoto County turned into a bomb squad assignment. The Sarasota County Sheriff's Office Hazardous Devices Unit examined the device with X-ray imaging, WWSB "
          'reported.',
          'The verdict: a live riot-control grenade from the Cold War and Vietnam War era. The X-ray showed it contains chloroacetophenone, known as CN, a chemical irritant used to break up crowds, '
          'according to FOX 13. In plain Florida terms, it is the kind of thing that turns a room into a very bad day for your eyes and lungs.',
          'Officials contacted MacDill Air Force Base in Tampa to confirm the findings, both stations reported. FOX 13 said it was not clear how long that review would take.',
          '## The questions nobody can answer',
          'How a decades-old military riot grenade ended up in a box of household odds and ends in Arcadia is a mystery. Officials have not said how it got into the home, and the address has not '
          'been released, FOX 13 reported.',
          "Florida has a long tradition of surprise ordnance. Families clearing out a late relative's garage find old souvenirs. Beachgoers find flares and the occasional rusty shell. Military bases "
          'and old bombing ranges dot the state. Most of the time the discovery is a story told at Thanksgiving. Occasionally, it is a call to the bomb squad.',
          '## What to do if it happens to you',
          'If you find anything that looks like a grenade, shell, flare or other military device, do not pick it up, shake it, X-ray it with your phone flashlight or post it to the neighborhood '
          'group first. Back away, keep everyone else back and call 911. Law enforcement has the boxes, the robots and the patience.',
          'The cleaning crew in Arcadia went home with the best possible outcome: no injuries, a wild story and the knowledge that they will never again open a box of junk without a moment of '
          'hesitation. That is a fair trade for one very old, very live surprise.'],
 'sources': [('WWSB ABC7 Sarasota', 'https://www.mysuncoast.com/2026/12/03/desoto-county-deputies-say-live-cold-war-era-riot-grenade-found-foreclosed-home/'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/florida-foreclosed-home-cleanout-uncovers-live-cold-war-era-grenade')],
 'source_name': 'WWSB ABC7 Sarasota',
 'source_url': 'https://www.mysuncoast.com/2026/12/03/desoto-county-deputies-say-live-cold-war-era-riot-grenade-found-foreclosed-home/'},
{'slug': 'chicago-man-boards-coast-guard-icebreaker-biscayne-bay-sprinklers-st-ignace',
 'title': 'Illinois Man Breaks Into a Coast Guard Icebreaker in Michigan and Sets Off the Sprinklers',
 'dek': 'Troopers rushed to a reported fire on the cutter. There was no fire. There was a guy running away.',
 'category': 'Across America',
 'state': 'Michigan',
 'location': 'St. Ignace, Michigan',
 'date': '2026-12-06',
 'emoji': '🚢',
 'color': '#1e3a8a',
 'image_prompt': 'Photorealistic, over-the-top late-night scene at a small snowy Great Lakes harbor: a red-and-white 140-foot Coast Guard icebreaking tug docked at a pier, water spraying everywhere '
                 'from its deck sprinklers and glittering in floodlights, steam rising in the freezing air, a fictional man in a hoodie sprinting down the icy dock away from it, two fictional state '
                 'troopers in winter jackets with flashlights giving chase, a small government maintenance building nearby with several shattered windows, dark sky and frozen lake, cinematic '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Michigan State Police say a 27-year-old Chicago man broke several windows at a Michigan Department of Transportation building in St. Ignace on the night of Dec. 4, then boarded the Coast '
          'Guard icebreaking tug Biscayne Bay without permission and set off its sprinkler system. Troopers responding to a reported fire found no fire, but caught him fleeing on foot. He is jailed '
          'on a felony malicious destruction of property charge, and the Coast Guard Investigative Service is looking at possible federal crimes.',
 'body': ['Florida has spent decades as the undisputed home of people boarding things they should not board. Golf carts. Airport ramps. The occasional cruise ship. Michigan would like a word.',
          'Michigan State Police say a 27-year-old man from Chicago spent Friday night, Dec. 4, in St. Ignace breaking windows at a state transportation building and then climbing aboard a U.S. '
          "Coast Guard cutter, where he set off the ship's sprinkler system.",
          '## The building',
          'According to state police and the Coast Guard, the night started at a Michigan Department of Transportation building near the Coast Guard station, where the man allegedly broke several '
          'windows, WLUC reported.',
          'He then went onto Coast Guard property without authorization, police say. Docked there, near Dock 3, was the Biscayne Bay, a 140-foot icebreaking tug that calls St. Ignace home.',
          '## The ship',
          "Once aboard, investigators say, he activated the cutter's sprinkler system. At 10:47 p.m., the Coast Guard's Great Lakes command center and state police got the call: a fire on the ship, "
          'The St. Ignace News reported.',
          'Troopers from the St. Ignace post headed to the dock and spotted a suspicious person fleeing on foot. With help from local officers, they detained him.',
          'There was no fire. Emergency responders confirmed it, and Coast Guard public affairs went out of its way to knock down online rumors saying otherwise. No Coast Guard crew members were '
          "hurt, and security sweeps of the cutter and the man's vehicle turned up no other threats.",
          '## A very important boat',
          'The Biscayne Bay is not a pleasure cruiser. Commissioned in 1979, it is one of the tugs that keeps Great Lakes shipping lanes open when they freeze, working mostly in the Straits of '
          'Mackinac and the St. Marys River, according to The St. Ignace News. In other words, its whole job is ice. It did not need extra water.',
          'Coast Guard staff are still assessing the damage from the sprinklers. The cutter\'s commanding officer, Lt. Will Erekson, said, "The safety and security of our crew and assets remain our '
          'top priority," and thanked partner agencies for the quick response.',
          '## What happens next',
          'The man is being held in the Mackinac County Jail on a felony charge of malicious destruction of property causing between $1,000 and $20,000 in damage, police said. Under Michigan law, '
          'that charge can carry up to five years in prison. His name has not been released pending arraignment.',
          'The Coast Guard Investigative Service is working with state police to decide whether any federal crimes were committed, WLUC reported. Nobody has said why he did any of it.',
          'He is presumed innocent until proven guilty. And for the record, Florida is not threatened. Breaking into a Coast Guard ship is bold. Doing it in December on the Straits of Mackinac, and '
          'then making it rain on deck, is a choice even Florida might think twice about.'],
 'sources': [("WLUC TV6 Upper Michigan's Source",
              'https://www.uppermichiganssource.com/2026/12/06/chicago-man-arrested-after-allegedly-damaging-mdot-building-activating-coast-guard-cutters-sprinklers/'),
             ('The St. Ignace News', 'https://www.stignacenews.com/articles/chicago-man-arrested-for-damaging-uscgc-biscayne-bay-no-fire-onboard/')],
 'source_name': "WLUC TV6 Upper Michigan's Source",
 'source_url': 'https://www.uppermichiganssource.com/2026/12/06/chicago-man-arrested-after-allegedly-damaging-mdot-building-activating-coast-guard-cutters-sprinklers/'},
{'slug': 'spartanburg-man-flock-camera-damage-caught-by-flock-camera',
 'title': 'South Carolina Man Accused of Wrecking a Plate Camera Gets Caught by a Plate Camera',
 'dek': 'Police say he drove past the same kind of camera so often, they just waited for it to ping.',
 'category': 'Across America',
 'state': 'South Carolina',
 'location': 'Spartanburg, South Carolina',
 'date': '2026-12-06',
 'emoji': '📸',
 'color': '#334155',
 'image_prompt': 'Photorealistic, over-the-top daytime scene on a busy suburban Southern commercial road: a sleek black license-plate-reader camera on a tall pole with a small solar panel, drawn '
                 'with a smug, almost knowing tilt, pointed straight at a passing sedan, while in the background a big-box store parking lot shows a fictional police officer calmly walking up to a '
                 'fictional man heading toward the store entrance, a second broken camera pole lying in the grass nearby, bright sun, wry news-photo look, invented fictional people only, no logos, '
                 'no readable license plates, no readable text',
 'quick': "Spartanburg police say they arrested a 42-year-old man on Wednesday, Dec. 2, on a charge of damaging a Flock license plate camera, after using Flock's own software to learn his car "
          'regularly passed another Flock camera near East Main Street. An officer waited, the camera spotted the car around 10 a.m., and police found him walking into a Walmart. Police say he is '
          'also connected to an October incident in which a Flock camera pole was cut down.',
 'body': ['There is irony, and then there is getting caught by the exact kind of gadget you are accused of breaking.',
          'Spartanburg police say they arrested a 42-year-old man last week on a charge of damaging a Flock license plate camera. How did they find him? A Flock license plate camera, FOX Carolina '
          'reported.',
          '## The camera that waited',
          "According to police, an officer used Flock's software to learn that the man's vehicle regularly drove past one of the cameras near East Main Street and Spartan High. So the officer parked "
          'nearby and waited for the system to do its job.',
          'Around 10 a.m. Wednesday, the camera picked up the car, police said. Officers then found the vehicle parked at the Walmart on East Main Street and saw the man walking toward the store.',
          'He was charged with malicious injury to property, booked into the Spartanburg County jail and released later that day, FOX Carolina reported. Police did not say exactly how he is accused '
          'of damaging the camera.',
          '## A rough autumn for cameras',
          "Spartanburg's plate readers have had a tough few months. In September, police reported two Flock cameras destroyed near Burton Street and East Main Street, according to FOX Carolina.",
          "Then, on the night of Oct. 12, another one went down at Fernwood Glendale Road and Gable Court. Firefighters nearby saw a man walking toward the camera around 8:41 p.m. The camera's last "
          'signal came at 8:42. By the time officers arrived around 8:50, the camera was gone, the pole appeared to have been cut and its solar panel was damaged, FOX Carolina reported.',
          'An officer that night spotted a man carrying a long black pole, later identified as part of a Flock camera, police said. He ran before officers could stop him. The camera itself turned up '
          'later, lying in the road.',
          'Police say the man arrested this week is connected to that October incident, but they have not explained how, according to FOX Carolina.',
          '## Why people fight the cameras',
          'Flock cameras read license plates and log where cars go, and they have become a flash point in towns across the country, with police calling them a crime-solving tool and critics raising '
          'privacy concerns. Whatever side you land on, smashing one is still property damage, and doing it in a city covered with them comes with an obvious problem.',
          'He is presumed innocent, and the case will be decided in court. But if the allegations hold up, it may be the most efficient investigation of the year: the suspect drove himself past the '
          'witness, every single day, until it finally spoke up.'],
 'sources': [('FOX Carolina', 'https://www.foxcarolina.com/2026/12/04/police-flock-camera-helps-find-man-accused-damaging-another-spartanburg/'),
             ('FOX Carolina (October camera damage)', 'https://www.foxcarolina.com/2026/10/13/police-find-another-flock-camera-destroyed-spartanburg/')],
 'source_name': 'FOX Carolina',
 'source_url': 'https://www.foxcarolina.com/2026/12/04/police-flock-camera-helps-find-man-accused-damaging-another-spartanburg/'},
{'slug': 'sanford-alligator-flooded-downtown-street-courthouse-lake-monroe',
 'title': 'Floodwaters Deliver an Alligator to Downtown Sanford, and It Keeps Coming Back',
 'dek': 'Police walked it back to the water. It walked right back out. The Christmas tree lighting was two blocks away.',
 'category': 'Wild Florida',
 'location': 'Sanford, Seminole County',
 'date': '2026-12-05',
 'emoji': '🐊',
 'color': '#166534',
 'image_prompt': 'Photorealistic, over-the-top morning scene on a flooded brick downtown street in a historic small Florida city: a 5-foot alligator sprawled across the double yellow center lines '
                 'with its mouth wide open, murky lake water lapping over the curb, a parked pickup truck half in the water beside it, two fictional police officers in navy uniforms crouching '
                 'with a catch pole and pointing toward the water, a few fictional pedestrians frozen on the sidewalk holding coffee cups, string lights and a giant unlit Christmas tree visible in '
                 'a square down the block, soft golden light, phone-snapshot news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Sanford police found an alligator on a flooded downtown street near North Hood Avenue and Commercial Street, just behind the civil courthouse, on Friday morning, Dec. 4. Officers '
          'returned the 4-to-5-foot gator to the water, but it came back onto the street, and wildlife officers eventually removed it with police help. The gator showed up as Lake Monroe flooding '
          'swamps downtown, less than 12 hours before the city\'s Christmas tree lighting two blocks away.',
 'body': ['Downtown Sanford has a lakefront, a courthouse, holiday lights and, as of Friday morning, an alligator who refuses to accept that the lake ends at the curb.',
          'Sanford police found the gator on a flooded street near North Hood Avenue and Commercial Street on Dec. 4, right behind the civil courthouse, WFTV and WTSP reported. Police '
          'walked it back to the water. It came back. Florida wildlife has never once respected a road closure.',
          '## The morning commute',
          'According to WFTV, a resident flagged down an officer after spotting the alligator next to a truck on Hood Avenue. A DeBary man who saw it told FOX 35 Orlando it was wedged right '
          'by the curb, between a car and its wheels.',
          'Photos the police department shared show the gator lying across the double yellow lines, at one point with its mouth wide open while officers worked to move it, WTSP reported. '
          'Other photos show officers trying to coax it out from behind a parked pickup.',
          'The Sanford Police Department summed it up on Facebook: "Apparently, this gator didn\'t get the memo about the road closures."',
          '## Catch and release, then repeat',
          'Officers wrangled the alligator, which police estimated at about 4 to 5 feet long, and put it back in the water, WFTV reported. The gator then made its way right back onto the '
          'street. It had clearly found a parking spot it liked, which in any Florida downtown is worth fighting for.',
          'FOX 35 reported the animal hung around the same area for much of the day, just feet from people walking through downtown. Florida Fish and Wildlife Conservation Commission '
          'officers eventually removed it with help from Sanford police.',
          'A visitor told FOX 35 she was about to stroll down the sidewalk when she turned and saw the gator in the street, and decided that was as far as she was going. Reasonable. '
          'Nobody\'s Friday plans include a run-in with a reptile outside the courthouse.',
          '## The lake came to town',
          'The gator did not exactly break in. Lake Monroe came to it. Rising water along the St. Johns River has flooded parts of Sanford and pushed water onto Hood Avenue, according to '
          'WFTV. The Central Florida Zoo has been closed for nearly two weeks, and the city canceled its annual Parade of Lights, set for Dec. 12, because of flooding along the route, '
          'WTSP reported.',
          'A local business owner told WFTV he had been watching the water creep up for about a week and figured a gator would show up sooner or later, since the lake is full of them. '
          'Still, he said, it was a shock to pull up to his office and park right next to one.',
          'Police said it was the first time officers had answered an alligator call tied to the flooding. The timing was very Sanford: the encounter came less than 12 hours before '
          'hundreds of people were expected at the Christmas tree lighting in Magnolia Square, about two blocks away, WFTV reported.',
          '## What happens next',
          'River levels are not expected to drop anytime soon, so more wildlife may wander into places people do not expect it, FOX 35 reported. Indian River County deputies recently shared '
          'video of another gator strolling into a condo driveway.',
          'Police are asking people to keep their distance and leave the wrangling to professionals. If an alligator is a threat to people, pets or property, call the FWC Nuisance Alligator '
          'Hotline at 866-392-4286.',
          'So if you head downtown for the holiday lights, look both ways. Then look down. The gator did not get the memo about the road closures, and it may not have gotten the one about '
          'the tree lighting, either.'],
 'sources': [('WFTV', 'https://www.wftv.com/news/local/alligator-wanders-onto-flooded-sanford-street-near-civil-courthouse/VDPBZNS52ZC7LF6OYPJQCU6W2A/'),
             ('FOX 35 Orlando', 'https://www.fox35orlando.com/news/alligator-found-under-truck-downtown-sanford-amid-lake-monroe-flooding'),
             ('WTSP 10 Tampa Bay', 'https://www.wtsp.com/article/news/regional/florida/only-in-florida-alligator-wanders-onto-flooded-street-in-downtown-sanford/67-50ada0b5-6c35-47bd-80fa-5b9fd393931e')],
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/alligator-wanders-onto-flooded-sanford-street-near-civil-courthouse/VDPBZNS52ZC7LF6OYPJQCU6W2A/'},
{'slug': 'oregon-grinch-steals-40-christmas-trees-scout-troop-lot-portland',
 'title': 'Oregon Grinch Hauls 40 Christmas Trees Out of a Scout Troop Lot With a Trailer',
 'dek': 'The lot had been open less than a day. The neighbors had the last word.',
 'category': 'Across America',
 'state': 'Oregon',
 'location': 'Portland, Oregon',
 'date': '2026-12-05',
 'emoji': '🎄',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top pre-dawn scene at a small fenced Christmas tree lot in a rainy Pacific Northwest city: a fictional man in a dark hoodie and baseball cap hurriedly '
                 'stacking dozens of fresh fir trees onto a flatbed utility trailer piled absurdly high, branches sticking out in every direction, a broken section of chain-link fence and a '
                 'leaning wooden light pole behind him, strings of holiday lights glowing, a security camera on a post pointed right at him, misty blue light, grainy security-camera still look, '
                 'invented fictional people only, no logos, no readable text',
 'quick': 'Security cameras caught a man loading about 40 Christmas trees onto a trailer at Scout Troop 351\'s fundraising lot in Portland, Oregon, early on Saturday, Nov. 28, less than a day '
          'after the lot opened. The troop says the trees were worth about $4,000 and the thief also damaged a fence and two electrical poles. Portland police are investigating, and '
          'community donations have nearly covered the loss.',
 'body': ['Every December, somebody decides to audition for the role of the Grinch. This year in Portland, Oregon, one man showed up with a trailer.',
          'Security video shows a man in a hoodie and baseball cap loading Christmas trees onto a trailer at Scout Troop 351\'s tree lot, KPTV reported. By the time he was done, about 40 trees '
          'were gone, worth roughly $4,000, according to the troop.',
          '## The heist',
          'The theft happened Saturday morning, Nov. 28, less than 24 hours after the lot opened for the season, KATU reported, as cited by The Daily Beast. Troop leaders discovered it just '
          'hours before they were set to open for day two.',
          'According to KPTV, one clip shows the man stacking trees on the trailer. About five minutes later, another clip shows him hitching the loaded trailer to a vehicle and rolling out. '
          'Efficient. Festive. Deeply wrong.',
          'Scoutmaster Michelle Judson told KPTV the thief also damaged the fence and two electrical poles while breaking in. So he took the trees and left the lot with a repair bill, like a '
          'house guest who eats everything and also breaks the dishwasher.',
          '## Why it stings',
          'This is not a big-box garden center. The troop sells trees every year to pay for monthly campouts and summer camp, KPTV and KATU reported. One young volunteer told KATU the lot '
          'had helped fund his trip to Switzerland this summer.',
          'Judson told KPTV the kids working the lot were disappointed, and that it is shocking to see that kind of vandalism aimed at a nonprofit trying to help its community. A longtime '
          'customer put it more simply to the station: "Straight up Grinch behavior."',
          '## The Whoville ending',
          'Here is where the story turns. After the theft made the news, donations poured in. The troop said on its website that the community\'s generosity has nearly covered the value '
          'of the stolen trees, according to The Daily Beast, and local tree farmers have offered discounted or replacement trees.',
          'The Portland Police Bureau is investigating and is asking anyone with information to call. As of the latest reports, no arrest had been announced.',
          '## What happens next',
          'The lot is still open, and the troop is inviting people to come buy a tree. Florida, for the record, would like it noted that this time the Grinch was from somewhere else. In the '
          'book, the Grinch\'s heart grows three sizes. In Portland, it was everybody else\'s that did.'],
 'sources': [('KPTV via Gray News', 'https://www.cleveland19.com/2026/12/01/straight-up-grinch-behavior-dozens-christmas-trees-stolen-lot/'),
             ('The Daily Beast', 'https://www.thedailybeast.com/portland-grinch-steals-40-christmas-trees-from-devastated-kids')],
 'source_name': 'KPTV via Gray News',
 'source_url': 'https://www.cleveland19.com/2026/12/01/straight-up-grinch-behavior-dozens-christmas-trees-stolen-lot/'},
{'slug': 'pilot-dog-leaflets-havana-belly-landing-summerland-key',
 'title': 'Pilot and His Dog Drop Leaflets Over Havana, Then Belly-Land Back in the Florida Keys',
 'dek': 'Cuba called it a provocation. The Monroe County sheriff says the pilot was questioned and not arrested. The dog has not commented.',
 'category': 'Florida Man',
 'location': 'Summerland Key, Monroe County',
 'date': '2026-12-05',
 'emoji': '🛩️',
 'color': '#0369a1',
 'image_prompt': 'Photorealistic, over-the-top morning scene at a tiny Florida Keys airstrip lined with palm trees and turquoise water: a small white amphibious ultralight plane with a peace symbol '
                 'and a heart painted under its wingtips sitting flat on its belly on the runway, propeller stopped, a scruffy medium-sized dog wearing tiny aviator goggles hopping out of the open '
                 'cockpit, a few loose paper leaflets fluttering in the breeze across the tarmac, a fictional sheriff deputy in a tan uniform and a fictional customs officer walking toward the plane '
                 'with clipboards, bright tropical light, news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A small plane flew over Havana on Friday morning, Dec. 4, and dropped Spanish-language leaflets calling for free elections and free speech, then made a belly landing back at Summerland '
          'Key with a man and his dog aboard. Cuban President Miguel Díaz-Canel condemned the flight as a violation of Cuban airspace. Monroe County Sheriff Rick Ramsay said the pilot, identified as '
          '37-year-old Canadian Steven Edwin Mylrea, was questioned by U.S. Customs and Border Protection and was not under arrest.',
 'body': ['Most people who leave the Lower Keys on a Friday morning are going fishing. One man went to Havana. With his dog. In an ultralight.',
          'A small plane carrying a man and a dog flew over central Havana on Dec. 4, dropped leaflets near the Capitol building, and then made a belly landing back at the airport on Summerland Key, '
          'about 20 miles east of Key West, CBS News Miami and Yahoo News reported.',
          '## The flight plan',
          'Authorities identified the pilot as Steven Edwin Mylrea, 37, a Canadian adventurer from Ontario with addresses in Big Pine Key and Groveland, Florida, according to Yahoo News. FAA records '
          'show he holds a commercial pilot license issued in 2025.',
          'His aircraft was a single-engine amphibious ultralight, white, with a peace symbol and a heart painted under the wingtips. His co-pilot was a dog named Mexicallo.',
          'According to Yahoo News, he took off from Summerland Key Friday morning, crossed the Florida Straits, flew over the heart of Havana and came back. That is roughly the distance of a long '
          'commute on I-4, except I-4 has never caused an international incident. Yet.',
          '## The payload',
          'The leaflets were two Spanish-language documents tied to food packages, Yahoo News reported. One was titled "The Declaration of Independence of the Cuban People" and called for free '
          'elections, independent courts and freedom of expression and religion. The other, "The Cuban Bill of Rights," listed 10 amendments closely modeled on the U.S. Bill of Rights.',
          'Both were signed, per the report, by "us, the people of the earth." A printed note urged Cubans to protest peacefully.',
          'He also live-streamed the trip on Facebook, where he had been posting about the plan for weeks under the name "operation meat sticks," according to Yahoo News. The account appeared to be '
          'deleted Friday afternoon.',
          '## The landing',
          'The return trip ended with a belly landing at Summerland Key, CBS News Miami reported. In aviation terms, that means the plane came down without its landing gear doing the usual work. In '
          'Keys terms, it means he made it home in time for lunch.',
          'Sheriff Rick Ramsay said the pilot was questioned by U.S. Customs and Border Protection after landing and was not under arrest. No criminal charges have been reported.',
          '## The reaction',
          'Havana was not amused. President Miguel Díaz-Canel condemned the flight on social media as a violation of Cuban airspace over densely populated areas and called it a "counterrevolutionary '
          'provocation." The Cuban Embassy in the U.S. also condemned it.',
          'The stakes are not a joke. In 1996, Cuban forces shot down two Brothers to the Rescue planes flown out of South Florida, killing four pilots, and in May 2026 U.S. prosecutors charged '
          'former Cuban president Raúl Castro over that shootdown, Yahoo News noted.',
          '## The dog',
          'Which brings us to Mexicallo, who did not ask to be part of any of this. Mexicallo has now flown over a foreign capital, survived a belly landing and been greeted by federal agents, all '
          'before most Keys dogs finish their morning walk on Duval Street.',
          'Florida has a long history of people doing wild things in small planes. This is the first time we know of that the most reasonable passenger was the one with four legs.'],
 'sources': [('Yahoo News', 'https://www.yahoo.com/news/world/articles/small-plane-flies-over-havana-163811971.html'),
             ('CBS News Miami', 'https://www.cbsnews.com/miami/news/plane-cuba-havana-leaflets-florida-keys-summerland-key/')],
 'source_name': 'Yahoo News',
 'source_url': 'https://www.yahoo.com/news/world/articles/small-plane-flies-over-havana-163811971.html'},
{'slug': 'stuart-woman-pins-rabid-raccoon-sits-on-it-neighbors-trap',
 'title': 'Florida Woman Pins a Rabid Raccoon With Her Bare Hands and Sits on It Until the Neighbors Bring a Trap',
 'dek': 'It went after her dog, her cat and then her. It picked the wrong backyard in Stuart.',
 'category': 'Florida Woman',
 'location': 'Stuart, Martin County',
 'date': '2026-12-05',
 'emoji': '🦝',
 'color': '#57534e',
 'image_prompt': 'Photorealistic, over-the-top late-afternoon scene in a fenced Florida backyard with a screened lanai, hibiscus hedges and a small doggy door: a determined fictional middle-aged '
                 'woman in a T-shirt and gardening shorts kneeling on the grass, pinning a large scruffy raccoon to the ground with both hands while a fictional neighbor family runs across the lawn '
                 'carrying a metal wildlife cage trap, a small rescue dog and a cat watching wide-eyed through the screen, golden sunset light, phone-snapshot look, invented fictional people only, '
                 'no logos, no readable text',
 'quick': 'A Stuart woman says a raccoon grabbed her small dog in her fenced backyard around 5 p.m. on Nov. 29, chased her cat, then bit her calf and fingers when she stepped in. She pinned it to '
          'the ground, sat on it and yelled for help until neighbors brought a trap. The raccoon tested positive for rabies, she is getting rabies shots, and the Florida Department of Health in '
          'Martin County issued a 60-day rabies alert for part of Stuart.',
 'body': ['Some people see a raccoon and call animal control. Paula Nickologianes saw a raccoon and became animal control.',
          'The Stuart woman says she wrestled a 15- to 20-pound raccoon off her pets, got bitten, then pinned the animal with her bare hands and sat on it until neighbors could trap it, CBS12 and '
          'WPBF reported. Two days later, the health department confirmed the raccoon had rabies.',
          '## Sunday, 5 p.m.',
          'It happened around 5 p.m. on Sunday, Nov. 29, in her fenced backyard on Quanset Circle, according to CBS12. She heard her dogs barking and one of them screeching, ran outside, and found '
          'the raccoon with its mouth on Daisy, her small rescue dog.',
          'She pulled the raccoon off and got the dogs inside through the doggy door. Then Gracie the cat made a run for the same door, bonked her head on it, and got chased into the hedges.',
          'That is when the raccoon turned its attention to the human.',
          '## The pin',
          'According to CBS12, the raccoon charged her, bit her calf and at one point had two of her fingers in its mouth. She responded with a move not found in any wildlife safety pamphlet: she '
          'forced it onto its stomach, sat on it, held it by the neck and screamed for help.',
          'Neighbor Danielle Herzog told WPBF she found Nickologianes on her knees on top of the raccoon, covered in blood. Herzog ran home for a wildlife trap, and her husband helped wrestle the '
          'raccoon inside and lock it. Animal control arrived a few minutes later.',
          'Experts would like to remind you: do not do this. Florida would like to remind you: she did it anyway.',
          '## The diagnosis',
          'Two days later the health department said the raccoon tested positive for rabies. WPBF reported it had two large patches of mange.',
          'Nickologianes went to the emergency room within hours and got a tetanus shot, antibiotics and rabies shots, CBS12 reported. Her calf is still swollen as she works through the series. '
          'Daisy was bitten on a hind leg and is doing fine. Gracie lost three toenails, has cuts on her tail and was on pain medication.',
          '"I am still traumatized," she told WPBF, adding that even a falling leaf takes her back to that moment.',
          '## The alert',
          'The Florida Department of Health in Martin County issued a 60-day rabies alert for the part of Stuart bordered by South Kanner Highway, Southeast Federal Highway and Southeast Tressler '
          'Drive, CBS12 reported. WPBF said the alert also follows a separate case in Hobe Sound, where officials believe a rabid coyote attacked a man.',
          'Health officials say anyone bitten or scratched by a wild animal should wash the wound, get medical care and call the health department at 772-221-4030. Pet bites go to your vet and to '
          'Martin County Animal Control at 772-463-3211.',
          '## The lesson',
          'Her advice for neighbors is simple: keep pets in and close the doggy doors, especially in Martin County.',
          'Ours is simpler. In Florida, the wildlife is tough. Some of the residents are tougher. And if you are a raccoon planning a backyard ambush in Stuart, check who lives there first.'],
 'sources': [('CBS12 News', 'https://cbs12.com/news/local/stuart-woman-pins-rabid-raccoon-to-the-ground-until-neighbors-trap-it-florida-news'),
             ('WPBF 25 News', 'https://www.wpbf.com/article/florida-stuart-rabid-raccoon-attack/74617498')],
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/stuart-woman-pins-rabid-raccoon-to-the-ground-until-neighbors-trap-it-florida-news'},
{'slug': 'fort-walton-beach-man-57-charges-venomous-reptile-sting-gila-monsters',
 'title': 'Florida Man Faces 57 Charges After FWC Says He Sold Gila Monsters and Venomous Snakes to Undercover Officers',
 'dek': 'A two-year sting, a home full of anacondas and tegus, and zero permits, according to wildlife officers.',
 'category': 'Florida Man',
 'location': 'Fort Walton Beach, Okaloosa County',
 'date': '2026-12-05',
 'emoji': '🦎',
 'color': '#9a3412',
 'image_prompt': 'Photorealistic, over-the-top scene inside a cluttered Florida Panhandle garage turned reptile room: wall-to-wall glass tanks glowing under orange heat lamps holding a striped '
                 'orange-and-black Gila monster, a huge green anaconda coiled against the glass, a slender snake with cat-like eyes, and big black-and-white tegu lizards, while two fictional '
                 'wildlife officers in olive-green uniforms and gloves stand in the doorway holding flashlights with stunned expressions, dramatic cinematic lighting, news-photo look, invented '
                 'fictional people only, no logos, no readable text',
 'quick': 'The Florida Fish and Wildlife Conservation Commission says a 55-year-old Fort Walton Beach man sold venomous and protected reptiles, including Gila monsters, Mexican beaded lizards and '
          'Eastern indigo snakes, to undercover officers during a two-year investigation that began in April 2024. He faces six felony counts of selling a venomous reptile, five felony counts of '
          'unlawful use of a two-way communication device and 46 misdemeanors, and was booked into the Okaloosa County Jail.',
 'body': ['Somewhere in Fort Walton Beach, a man allegedly ran the kind of pet store your mother warned you about.',
          'The Florida Fish and Wildlife Conservation Commission says a 55-year-old Fort Walton Beach man spent two years selling venomous and protected reptiles to people who turned out to be '
          'undercover wildlife officers, WEAR News reported. He now faces 57 charges.',
          '## The sting',
          'FWC investigators opened the case in April 2024 after learning he was selling venomous reptiles without a permit, according to WEAR. Undercover officers then bought animals from him.',
          'Those purchases, per FWC, included nonnative venomous reptiles like Gila monsters, Mexican beaded lizards, cat-eyed snakes and mangrove snakes. They also included protected native '
          'species, an alligator snapping turtle and federally threatened Eastern indigo snakes, plus prohibited nonnatives such as reticulated pythons and tegus.',
          'Two years is a long time to run an undercover reptile operation. Some Florida marriages do not last that long. FWC stuck with it.',
          '## The house',
          'When investigators searched his home, FWC says they found more animals he was not allowed to have or sell: a green anaconda, a reticulated python, mangrove snakes, a cat-eyed snake, a '
          'Gila monster, green iguanas, tegus and an Eastern indigo snake.',
          'That is not a pet collection. That is a nature documentary with a mailing address.',
          '"Lewis did not have any of the required permits or licenses to possess or sell these animals," FWC said, according to WEAR.',
          '## The rules he allegedly skipped',
          'Florida does not just let anyone with a heat lamp keep a venomous reptile. FWC says you need a permit to sell wildlife, and to keep venomous species you need at least 1,000 hours of '
          'documented experience with the species over at least a year, reference letters, and approved caging and facilities.',
          'Possessing or selling protected native species or prohibited nonnative species is against state law, the agency said. Tegus and reticulated pythons are on that prohibited list because '
          'Florida is still trying to undo the last few decades of people letting things like them loose.',
          '## The charges',
          'He faces six felony counts of selling a venomous reptile, five felony counts of unlawful use of a two-way communication device and 46 misdemeanors, according to FWC. He was booked into '
          'the Okaloosa County Jail, and the agency says more charges are possible.',
          'He is presumed innocent unless proven guilty in court. And to the Gila monsters, wherever they are tonight: you have the right to remain venomous.'],
 'sources': [('WEAR News', 'https://weartv.com/news/local/fwc-charges-fort-walton-beach-man-after-investigation-into-illegal-sale-of-reptiles')],
 'source_name': 'WEAR News',
 'source_url': 'https://weartv.com/news/local/fwc-charges-fort-walton-beach-man-after-investigation-into-illegal-sale-of-reptiles'},
{'slug': 'michigan-man-stolen-spider-man-tow-truck-rips-doors-off-ford-dealership',
 'title': 'Michigan Man Used a Stolen Spider-Man Tow Truck to Rip the Doors Off a Ford Dealership, Police Say',
 'dek': 'With great towing power comes great responsibility. Police say he skipped the second part and drove off in a car from the lot.',
 'category': 'Across America',
 'state': 'Michigan',
 'location': 'St. Ignace, Michigan',
 'date': '2026-12-05',
 'emoji': '🕷️',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top pre-dawn scene at a small-town car dealership in snowy northern Michigan: a giant flatbed tow truck wrapped in bright red and blue superhero-style web '
                 'graphics (no characters, no logos) backing away from the building with the glass front doors still hooked to its chain, shattered glass glittering in the snow, a knocked-over '
                 'dealership sign, a fictional man in a hoodie running across the lot toward a parked SUV holding a key fob, grainy security-camera still look with timestamp-style lighting but no '
                 'readable text, invented fictional people only, no logos, no readable text',
 'quick': 'Michigan State Police say a 24-year-old Sault Ste. Marie man took a Spider-Man-wrapped tow truck from Anytime Towing late Nov. 27 or early Nov. 28, drove it to St. Ignace, and used it '
          'around 2:55 a.m. to tear the front doors off Sarah Jones Ford. Police say he grabbed a key fob, drove off in a vehicle from the lot, and was stopped in Sault Ste. Marie around 11 a.m. He '
          'faces charges including breaking and entering and receiving and concealing a stolen motor vehicle.',
 'body': ['Florida has its share of creative car thieves. But even we have to admit: we have never seen anyone recruit Spider-Man for the job.',
          'Michigan State Police say a 24-year-old Sault Ste. Marie man stole a Spider-Man-themed tow truck, drove it to a Ford dealership in St. Ignace and used it to tear off the front doors so he '
          'could steal a vehicle, 9&10 News reported.',
          '## Step one: borrow a superhero',
          'The tow truck belongs to Anytime Towing in Sault Ste. Marie, according to 9&10 News. It was taken late Friday or early Saturday after Thanksgiving. Owner Mike Piche told the station the '
          'truck is worth about $180,000 and is one of eight commercial vehicles his company runs.',
          'He said he was "Blown away" when his staff checked the cameras and the truck was gone.',
          'Piche also told the station the truck was already scheduled to be traded in for a newer model with a new wrap in a couple of weeks. So the web-slinger was on his farewell tour. Nobody '
          'expected it to include a felony.',
          '## Step two: open the door. All of it.',
          'Police say the man drove the truck south to Sarah Jones Ford in St. Ignace. Around 2:55 a.m. Saturday, surveillance video captured him using the tow truck to tear off the front entrance '
          'and pull the front doors right off the building, 9&10 News reported.',
          "On the way, the tow truck also hit the dealership's large Ford sign, damaging the truck, the sign and the entrance.",
          'Most people use a key to get into a building. Some use a crowbar. This was the first known use of a superhero-wrapped wrecker as a can opener.',
          '## Step three: leave the hero behind',
          'Inside, police say he grabbed a key fob for a vehicle on the lot, abandoned the tow truck at the scene and drove off toward Sault Ste. Marie.',
          'Troopers from the Michigan State Police Sault Ste. Marie Post stopped that vehicle around 11:04 a.m. Saturday in Sault Ste. Marie, arrested him and booked him into the Chippewa County '
          'Jail.',
          '## The charges',
          'He was charged in Chippewa County with receiving and concealing a stolen motor vehicle, and in Mackinac County with breaking and entering with intent, receiving and concealing a stolen '
          'motor vehicle, larceny in a building, and malicious destruction of property valued at $1,000 to under $20,000, according to 9&10 News. His next court date is Dec. 10.',
          'Florida, take notes, but please do not take ideas.',
          'He is presumed innocent unless proven guilty in court. As for the tow truck: your friendly neighborhood wrecker deserved a quieter retirement.'],
 'sources': [('9&10 News', 'https://www.9and10news.com/2026/12/01/sault-ste-marie-man-arrested-after-stealing-tow-truck-to-rob-car-dealership/'),
             ('9&10 News (tow truck owner)', 'https://www.9and10news.com/2026/12/02/owner-of-spider-man-themed-tow-truck-stolen-from-sault-ste-marie-business-speaks-out/')],
 'source_name': '9&10 News',
 'source_url': 'https://www.9and10news.com/2026/12/01/sault-ste-marie-man-arrested-after-stealing-tow-truck-to-rob-car-dealership/'},
{'slug': 'west-palm-beach-sandi-tree-light-show-equipment-stolen-humbug',
 'title': "Humbug: Police Say Florida Man Stole $56,825 in Light-Show Gear From West Palm Beach's Sand Christmas Tree",
 'dek': 'The haul allegedly included a $56,000 lighting console. His explanation involves a kava bar, Clematis Street and a memory that goes fuzzy right about there.',
 'category': 'Florida Man',
 'location': 'West Palm Beach, Palm Beach County',
 'date': '2026-12-04',
 'emoji': '🎄',
 'color': '#b45309',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a Florida waterfront: a towering 35-foot Christmas tree sculpted entirely from tan sand glowing under colorful stage lights, palm '
                 'trees and a dark marina behind it, while in the foreground two fictional men in hoodies sneak out of a white event tent carrying a huge glowing lighting control console between '
                 'them toward a white pickup truck with a storage box in its bed, cables trailing behind them like tinsel, grainy security-camera still look with a slight fisheye, invented fictional '
                 'people only, no logos, no readable text',
 'quick': 'West Palm Beach police arrested a 23-year-old man on Dec. 3, accusing him of stealing $56,825 in lighting and audio gear, including a $56,000 lighting console, from a tent beside the '
          "city's Sandi Tree, the 35-foot holiday tree made of sand. Police say surveillance video showed two men making several trips to a pickup early Dec. 2, and that the console turned up at his "
          'home. He faces burglary and grand theft charges; the tree lit up on schedule.',
 'body': ['Every Christmas story needs a Grinch. West Palm Beach just did not expect its Grinch to show up in a white GMC pickup.',
          "A 23-year-old man was arrested Dec. 3, accused of stealing more than $56,000 in lighting and audio equipment from a tent on the city's waterfront, right next to Sandi, the famous sand "
          'Christmas tree, CBS12 reported, citing a West Palm Beach police probable cause affidavit.',
          '## Meet Sandi',
          "If you are not from Palm Beach County, some background. Sandi is a 35-foot Christmas tree sculpted from about 700 tons of sand, and she anchors the city's Holiday in Paradise celebration "
          'every year. Snow is hard to come by in South Florida. Sand is not.',
          'Sandi already had a rough season. According to CBS12, heavy rain in late November damaged the sculpture so badly that the designs were no longer visible, and three professional sand '
          'sculptors had to scramble to repair and reshape her before her big night. City officials said she would not be completely rebuilt, but she would look her best.',
          'So: a tree that survived a rainstorm. A crew that reprogrammed her music and light show. And then, allegedly, a guy who walked off with the light show.',
          '## The heist',
          'According to the affidavit, the owner of FuseDog Media Group, the company the city hired to produce the light show at the tree, reported that equipment stored in a secured tent near Sandi '
          'was missing.',
          "The list of missing items reads like a roadie's worst nightmare: a $56,000 lighting console, plus headphones, SD cards, cables, adapters and other A/V gear. Total estimated value: "
          '$56,825.',
          'Investigators pulled surveillance video. Police say it showed two men entering the tent early Dec. 2 and making several trips to a white GMC pickup with a storage box in its bed. First '
          'they carried out the smaller stuff, police said. Then they came back for the big prize, the lighting console.',
          'That is a lot of trips. Most people who sneak into a tent at night make one. These two apparently treated it like moving day.',
          '## The explanation',
          'According to the affidavit, the man identified himself as the driver in one of the surveillance images and identified the passenger as a friend from high school.',
          'His account of the night, per police: he had gone to Clematis Street with the friend after visiting a kava bar, but he could not remember what happened after they got there.',
          'Investigators filled in some blanks for him. Police said they recovered equipment from his vehicle, and found the lighting console, along with clothing they believe he wore that night, at '
          'his home. The affidavit identifies the second man but does not say whether he has been charged.',
          '## The charges',
          'He is accused of burglary of an unoccupied structure and grand theft. Under Florida law, burglary of an unoccupied structure, with no weapon or assault involved, is generally a '
          'third-degree felony, punishable by up to five years in prison. Grand theft of property worth $20,000 to $100,000 is a second-degree felony, which carries up to 15 years.',
          'That is a steep price for headphones and SD cards. The console, admittedly, is pricier than most used cars.',
          '## The show goes on',
          'The good news for everyone who drove downtown to see a tree made of beach: Sandi lit up as planned on Dec. 3, and nightly music and light shows are scheduled through Dec. 31, CBS12 '
          "reported. On New Year's Eve, the shows run until midnight.",
          'He is presumed innocent unless proven guilty in court. And Sandi, who has now survived a flood and an alleged heist in the same week, remains the toughest tree in Florida. You can steal '
          'her lights. You cannot steal her spirit. Mostly because it is 700 tons of sand.'],
 'sources': [('CBS12 News',
              'https://cbs12.com/news/local/humbug-man-accused-of-stealing-56825-in-equipment-from-sandi-tree-site-downtown-west-palm-beach-waterfront-sculpture-holiday-in-paradise-sand-sculpture'),
             ('CBS12 News (Sandi rain damage)', 'https://cbs12.com/news/local/rain-damaged-sandi-getting-makeover-ahead-of-west-palm-beach-holiday-tree-lighting'),
             ('Florida Statutes 812.014 (theft)', 'https://m.flsenate.gov/Statutes/812.014')],
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/humbug-man-accused-of-stealing-56825-in-equipment-from-sandi-tree-site-downtown-west-palm-beach-waterfront-sculpture-holiday-in-paradise-sand-sculpture'},
{'slug': 'massachusetts-woman-elf-costume-low-speed-chase-barnstable-village-stroll',
 'title': 'Massachusetts Woman in an Elf Costume Leads Police on a 5 MPH Chase After a Holiday Stroll',
 'dek': 'Police say she left the Barnstable Village Stroll with no headlights, nearly hit pedestrians and described herself to officers as "just elf."',
 'category': 'Across America',
 'state': 'Massachusetts',
 'location': 'Barnstable, Massachusetts',
 'date': '2026-12-04',
 'emoji': '🧝',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a quaint snowy-looking New England village street lined with white Christmas lights and wreaths: a small sedan with its headlights '
                 'off creeping along at walking pace while a police cruiser with flashing blue and red lights follows right behind it, the fictional driver visible through the window wearing a '
                 'bright green elf hat with a jingle bell and pointy fake ears, startled fictional holiday strollers in scarves stepping back onto the sidewalk holding hot cocoa, phone-snapshot '
                 'look, invented fictional people only, no logos, no readable text',
 'quick': 'Barnstable police say a 64-year-old Hyannis woman dressed as an elf left the Barnstable Village Stroll on Cape Cod Wednesday night with her headlights off, hit a curb and nearly struck '
          'pedestrians, then kept driving at about 5 to 30 mph for roughly two miles after officers tried to stop her. She was charged with OUI, negligent operation and failure to stop for police; '
          'she pleaded not guilty. No one was hurt.',
 'body': ['Florida, take notes. Massachusetts just produced a holiday police chase so slow you could have followed it on foot while finishing your cocoa.',
          'A 64-year-old Hyannis woman dressed as a Christmas elf was arrested Wednesday night after a low-speed pursuit that began at the Barnstable Village Stroll, a holiday event on Cape Cod, '
          'Barnstable police told WHDH and WCVB.',
          '## The exit',
          'According to police, it started around 7:40 p.m. Bystanders flagged down officers and said a car had left the stroll with its headlights off, hit a curb and nearly struck several '
          'pedestrians.',
          'A witness told WCVB that people nearby panicked as the car moved through pedestrians on the road. No one was hurt, according to both stations.',
          '## The "chase"',
          'Two officers tried to stop the car. It kept going. A cruiser turned on its lights and siren. It still kept going.',
          'Police said the driver refused to stop and rolled along at speeds they estimated at roughly 5 to 30 mph, according to WHDH. Five miles per hour is a brisk '
          'walk. Somewhere, a reindeer is embarrassed for everyone involved.',
          "The car traveled roughly two more miles before finally pulling over on Phinney's Lane near the entrance to Hathaway's Pond, police said.",
          '## Just elf',
          'When officers asked where she was coming from, police said she told them she was leaving the stroll and described herself as "just elf." Photos showed other pieces of her elf costume '
          'inside the car, WHDH reported.',
          'Officers said she seemed unsteady on her feet, had a blank expression and smelled strongly of alcohol. After field sobriety tests, police determined she was impaired and arrested her.',
          '## The charges',
          'She was charged with operating under the influence of liquor, negligent operation of a motor vehicle and failure to stop for police, along with marked lanes and lights violations, '
          'according to WHDH. WCVB reported that she pleaded not guilty and was released on bail Thursday.',
          'In Florida, a costumed holiday chase would at least involve a golf cart and an airboat. Cape Cod kept it simple: one car, no headlights, one very committed elf.',
          'She is presumed innocent unless proven guilty in court. And for the record, the North Pole has a strict policy: elves walk home from the party. Santa has a sleigh for a reason.'],
 'sources': [('WHDH 7 News', 'https://whdh.com/news/64-year-old-woman-dressed-as-an-elf-arrested-for-oui-in-barnstable/'),
             ('WCVB', 'https://www.wcvb.com/article/64-year-old-woman-dressed-as-an-elf-arrested-for-oui-on-cape-cod/74604196'),
             ('CBS News Miami (video)', 'https://www.cbsnews.com/miami/video/woman-dressed-as-elf-leads-police-on-slow-speed-chase/')],
 'source_name': 'WHDH 7 News',
 'source_url': 'https://whdh.com/news/64-year-old-woman-dressed-as-an-elf-arrested-for-oui-in-barnstable/'},
{'slug': 'jacksonville-bamboo-bandit-cat-food-convenience-store-robberies',
 'title': "Florida's 'Bamboo Bandit' Asks for Cat Food, Then Grabs the Cash, Police Say",
 'dek': 'Jacksonville police say a man in a bamboo hat and a medical mask hit two convenience stores in four days. The cat, if there is a cat, is still waiting on dinner.',
 'category': 'Florida Man',
 'location': 'Jacksonville, Duval County',
 'date': '2026-12-04',
 'emoji': '👒',
 'color': '#a16207',
 'image_prompt': 'Photorealistic, over-the-top Florida convenience store at night under harsh fluorescent light: a fictional man in a wide conical woven bamboo hat and a blue medical mask leaning '
                 'over the counter holding a single can of cat food while reaching toward an open cash register drawer, a startled fictional clerk stepping back, shelves of snacks and lottery '
                 'displays blurred behind, the bamboo hat glowing like a lampshade, grainy security-camera still look from a high corner angle, invented fictional people only, no logos, no readable '
                 'text',
 'quick': "The Jacksonville Sheriff's Office is looking for a man in a bamboo hat and a medical mask who robbed two convenience stores in November. Police say he asked to buy cat food at a Lane "
          'Avenue store on Nov. 14, then shoved the clerk and grabbed cash, and four days later took more money from a store on Soutel Drive. Tips go to JSO at (904) 630-0500 or First Coast Crime '
          'Stoppers.',
 'body': ['Most criminals try to blend in. This one showed up dressed for a rice paddy.',
          'The Jacksonville Sheriff\'s Office is asking the public to help identify a man it has nicknamed the "bamboo bandit," a robbery suspect caught on camera wearing a wide bamboo hat and a '
          'medical mask while hitting two convenience stores in November, WFLA reported.',
          '## Robbery No. 1: the cat food gambit',
          "According to JSO, the first robbery happened Nov. 14 at a convenience store on Lane Avenue on Jacksonville's Westside. The man walked up and asked to buy cat food with cash.",
          'Here is where the plan allegedly turned. When the cashier opened the register to make change, police say he pushed the clerk back, grabbed money out of the drawer and ran.',
          'We do not know whether he left with the cat food. We do know he left with the cash, which suggests the cat was never the priority.',
          '## Robbery No. 2: the drink order',
          'Four days later, police say, the same man showed up at a convenience store on Soutel Drive on the Northside. This time he asked for a drink.',
          'Then, according to JSO, he kept his hand near his waistline and told the clerk to back up before taking more money. Police did not say whether anyone saw a weapon.',
          '## The hat',
          'In a city where half the population is in a ball cap and the other half is in a hoodie, a broad conical bamboo hat is not what you would call low profile. It is the kind of thing a '
          'witness remembers. It is the kind of thing a sheriff\'s office puts on Facebook with the words "Do you recognize this bamboo bandit?"',
          'Which is exactly what JSO did. The agency added that it wants to find the cash grabber before he tries another store.',
          '## What the charges could look like',
          'No one has been arrested, so no one has been charged. But in Florida, taking money from someone by force or by putting them in fear is robbery under state law, and an unarmed robbery is a '
          'second-degree felony that can carry up to 15 years in prison. A grab-and-run without force can fall under the lesser robbery by sudden snatching law, a third-degree felony.',
          '## How to help',
          'Anyone who recognizes the man, or the hat, can call JSO at (904) 630-0500. Tipsters who want to stay anonymous can call First Coast Crime Stoppers at (866) 845-TIPS.',
          'Nobody has been charged, and anyone eventually arrested is presumed innocent unless proven guilty in court. Until then, Jacksonville clerks have a new rule: if a man in a bamboo hat asks '
          'for cat food, keep the drawer shut and point him toward the pet aisle.'],
 'sources': [('WFLA (via Yahoo News)', 'https://www.yahoo.com/news/articles/police-searching-bamboo-bandit-robbed-181550093.html'),
             ('WFLA', 'https://www.wfla.com/news/florida/police-searching-for-bamboo-bandit-who-robbed-florida-convenience-stores/'),
             ('Florida Statutes 812.13 (robbery)', 'https://m.flsenate.gov/Statutes/812.13')],
 'source_name': 'WFLA',
 'source_url': 'https://www.wfla.com/news/florida/police-searching-for-bamboo-bandit-who-robbed-florida-convenience-stores/'},
{'slug': 'throwback-royal-palm-beach-alligator-wendys-drive-thru',
 'title': 'Throwback: The Florida Man Who Allegedly Paid for His Drink With an Alligator',
 'dek': "Throwback: In 2015, police say, a Wendy's drive-thru worker in Royal Palm Beach handed over a drink and got a 3.5-foot gator tossed back through the window.",
 'category': 'Florida Man',
 'location': 'Royal Palm Beach, Palm Beach County',
 'date': '2026-12-04',
 'emoji': '🐊',
 'color': '#15803d',
 'image_prompt': 'Photorealistic, over-the-top Florida fast-food drive-thru at dusk: a small live alligator frozen in midair as it sails through an open drive-thru window, a fictional employee in a '
                 'generic red visor leaping backward holding a fountain drink, a pickup truck idling outside with an empty truck bed, palm trees and a pink-orange South Florida sky, motion blur and '
                 'flying napkins, news-photo look, invented fictional people only, no logos, no brand colors, no readable text',
 'quick': "Throwback to October 2015: police say a man at a Wendy's drive-thru in Royal Palm Beach took his drink, then reached into the back of his pickup and tossed a 3.5-foot alligator through "
          'the window. He was charged in February 2016 with aggravated assault and unlawful possession and transportation of an alligator; the gator was released into a nearby canal.',
 'body': ['Some people tip with cash. Some people tip with a smile. And in October 2015, according to police, one Royal Palm Beach man tipped with a live alligator.',
          "This is a Florida Throwback, one of the all-time greats from the files. The incident happened in October 2015 at a Wendy's drive-thru in Royal Palm Beach in Palm Beach County, and the "
          'arrest came months later, in February 2016.',
          '## The order',
          'According to reports from CBS News and Fortune at the time, citing police and a Florida Fish and Wildlife Conservation Commission report, the customer pulled up to the window and was '
          'handed his drink.',
          'Then, officials said, he reached into the bed of his pickup truck, picked up a roughly 3.5-foot alligator and tossed it through the drive-thru window into the restaurant.',
          'Picture the drive-thru headset in that moment. No script on Earth covers a reptile landing next to the fry station.',
          '## Where the gator came from',
          'Per those reports, the man admitted he had picked the gator up on the side of Southern Boulevard and brought it along. Not to a canal. Not to FWC. To a fast-food restaurant.',
          'His parents told WKMG at the time that he was not violent and that he knew a worker at the restaurant and was trying to pull a prank on that employee. Officials did not see it as a joke.',
          '## The charges',
          'He was charged with aggravated assault with a deadly weapon, plus unlawful possession and transportation of an alligator, according to Fortune. Yes, in Florida, an alligator can count as '
          'the deadly weapon. Aggravated assault with a deadly weapon is a third-degree felony under Florida law, punishable by up to five years in prison.',
          "At his first court appearance, Fortune reported, a judge set bond at $6,000 and ordered him to stay away from Wendy's restaurants, to have no contact with animals other than his mother's "
          'dog, and to not possess weapons.',
          '## And the gator?',
          'The good news: the alligator was reportedly healthy enough to be released into a canal near the restaurant. It came, it saw, it went back to the water. Best customer of the day.',
          'If you see a gator where it should not be, do not pick it up and do not bring it to lunch. Call the FWC Nuisance Alligator Hotline at 866-392-4286 (866-FWC-GATOR).',
          'He was presumed innocent at the time unless proven guilty in court. And the lesson holds up a decade later: the only thing that belongs in a drive-thru bag is a Frosty.'],
 'sources': [('CBS News', 'https://www.cbsnews.com/amp/news/joshua-james-florida-man-accused-of-throwing-gator-through-drive-thru-window'),
             ('Fortune', 'https://fortune.com/2016/02/09/wendys-gator-drive-thru/'),
             ('Florida Statutes 784.021 (aggravated assault)', 'https://m.flsenate.gov/Statutes/784.021')],
 'source_name': 'CBS News',
 'source_url': 'https://www.cbsnews.com/amp/news/joshua-james-florida-man-accused-of-throwing-gator-through-drive-thru-window'},
{'slug': 'louisiana-man-nasa-viper-lunar-rover-wheel-facebook-marketplace-guilty',
 'title': 'Louisiana Man Admits Stealing a $40,000 Moon Rover Wheel, Then Listing It on Facebook Marketplace for $2,000',
 'dek': 'A NASA employee scrolling the listings spotted a piece of the VIPER lunar rover for sale. That is not the kind of thing you find next to a used couch.',
 'category': 'Across America',
 'state': 'Texas',
 'location': 'Houston, Texas',
 'date': '2026-12-04',
 'emoji': '🌕',
 'color': '#475569',
 'image_prompt': 'Photorealistic, over-the-top scene of a cluttered suburban garage sale at golden hour: a gleaming high-tech silver lunar rover wheel with futuristic metal spokes propped up on a '
                 'folding table between a lava lamp, an old toaster and a box of VHS tapes, a fictional man in a hoodie holding a smartphone up to photograph it for an online listing, a tiny '
                 'hand-drawn price sign with no readable text, a faint moon visible in the evening sky, phone-snapshot look, invented fictional people only, no logos, no readable text',
 'quick': "A 28-year-old former NASA contractor from Bossier City, Louisiana, pleaded guilty to theft of government property for stealing a wheel from NASA's VIPER lunar rover, valued at more than "
          '$40,000, and listing it on Facebook Marketplace for $2,000 in June 2025. A NASA employee spotted the listing and alerted Johnson Space Center in Houston. Sentencing is set for Feb. 25, '
          '2027.',
 'body': ['Facebook Marketplace has everything. Patio sets. Free kittens. A slightly haunted armoire. And, for a brief moment in June 2025, a wheel built for the moon.',
          "A 28-year-old former NASA contractor and former Air Force reservist from Bossier City, Louisiana, has pleaded guilty to theft of government property for stealing a wheel from NASA's VIPER "
          'lunar rover and trying to sell it online, FOX 26 Houston and Interesting Engineering reported.',
          '## The listing',
          'The wheel belonged to VIPER, short for Volatiles Investigating Polar Exploration Rover, a NASA program to explore the moon. Its estimated value: more than $40,000.',
          'The asking price on Facebook Marketplace: $2,000. That is a 95 percent discount on a piece of space hardware. Even the clearance rack at your local outlet mall is not that generous.',
          '## Who spotted it',
          'As luck would have it, one of the people browsing was a NASA employee, who recognized the wheel and alerted authorities at Johnson Space Center in Houston. You can hide a lot of things '
          'online. A moon rover part, in front of the people who built the moon rover, is not one of them.',
          'The seller deleted the listing, according to the reports, but investigators traced it back to him anyway. Authorities have not said publicly exactly how the wheel was taken.',
          '## The case',
          "The case was handled by the U.S. Attorney's Office for the Southern District of Texas, with the NASA Office of Inspector General and the Defense Criminal Investigative Service "
          'investigating. Theft of government property carries up to 10 years in federal prison and a fine of up to $250,000.',
          'Sentencing is set for Feb. 25, 2027, and he remains on bond until then.',
          '## A word for Florida',
          'Here on the Space Coast we have seen plenty of space junk wash up on beaches. We have not, so far, seen anyone try to flip a rover wheel for gas money. Louisiana takes this round.',
          'He has pleaded guilty, so the only question left for the court is the sentence. And for everyone else, a simple rule: if the item in the listing photo was designed to survive lunar night, '
          'it is probably not yours to sell.'],
 'sources': [('FOX 26 Houston (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/former-nasa-contractor-pleads-guilty-172612791.html'),
             ('Interesting Engineering', 'https://interestingengineering.com/culture/nasa-viper-rover-wheel-stolen-facebook-marketplace'),
             ('The Washington Post', 'https://www.washingtonpost.com/nation/2026/12/03/ex-nasa-contractor-posts-lunar-rover-wheel-facebook-marketplace-admits-theft/')],
 'source_name': 'FOX 26 Houston',
 'source_url': 'https://www.yahoo.com/news/us/articles/former-nasa-contractor-pleads-guilty-172612791.html'},
{'slug': 'california-man-asleep-chick-fil-a-drive-thru-baby-foxes-snake-tortoise-upland',
 'title': 'California Man Falls Asleep in a Chick-fil-A Drive-Thru. Police Find Baby Foxes, a Snake and a Tortoise in the Car',
 'dek': 'The line in Upland was longer than usual. Then officers opened the door and found a small, unlicensed zoo.',
 'category': 'Across America',
 'state': 'California',
 'location': 'Upland, California',
 'date': '2026-12-04',
 'emoji': '🦊',
 'color': '#c2410c',
 'image_prompt': 'Photorealistic, over-the-top suburban fast-food drive-thru lane at night: a dusty sedan stopped at the window with its doors open, two fluffy baby foxes peeking over the back seat, '
                 'a long snake curled on the dashboard, a huge tortoise visible in the open trunk, a fictional man slumped asleep in the passenger seat hugging a pet carrier, two fictional police '
                 'officers leaning in with flashlights and stunned expressions, a long line of headlights behind, body-camera look, invented fictional people only, no logos, no readable text',
 'quick': 'Upland, California, police say a man fell asleep behind the wheel in a Chick-fil-A drive-thru on Nov. 12, slid to the passenger seat and fell back asleep. Officers found baby foxes loose '
          'in the back seat, a snake and a large tortoise in the trunk; a veterinarian found each fox had a broken limb. He was arrested on suspicion of DUI of drugs, possessing ammunition as a '
          'felon, possessing prohibited animals and animal cruelty.',
 'body': ['The drive-thru line at a Chick-fil-A in Upland, California, was longer than usual on Nov. 12. Longer, police said, than even Chick-fil-A is used to. That is saying something.',
          'The holdup, according to the Upland Police Department, was a man who had fallen asleep behind the wheel in the lane, KTLA and WCVB reported. Then things got stranger.',
          '## The nap',
          "Employees went out to check on the car and found the man passed out, police said. He woke up, climbed over into the passenger seat and promptly fell back asleep, as if the driver's seat "
          'had been the problem.',
          'Officers arrived and found him in the passenger seat holding an animal carrier. Police said they believed he was under the influence of drugs.',
          '## The passengers',
          'Here is where the body camera earned its keep. Baby foxes were running around the back seat. There was a snake. And in the trunk sat a large tortoise.',
          'On the video, one officer can be heard asking, "Is that a snake?" Another officer summed up the scene as unbelievable. Police posted the footage this week.',
          'This part is not funny: a veterinarian caring for the foxes found that each one had a broken limb, according to the reports. Police have not said where the animals came from.',
          '## The charges',
          'The man was arrested on suspicion of driving under the influence of drugs, possession of ammunition by a felon, possession of prohibited animals and animal cruelty, police said. His name '
          'and age were not included in the reports.',
          '## A Florida perspective',
          'In Florida we are used to animals turning up in cars. Usually they climbed in on their own. A whole traveling menagerie, napping owner included, at a chicken drive-thru? California is '
          'officially making a run at our title.',
          'He is presumed innocent unless proven guilty in court. As for the foxes, here is hoping their next car ride is a gentle one, to somewhere with a real vet and a lot fewer nuggets.'],
 'sources': [('WCVB', 'https://www.wcvb.com/article/baby-foxes-tortoise-vehicle-dui-driver-chick-fil-a-drive-thru/74599651'),
             ('KTLA (via Yahoo News)', 'https://www.yahoo.com/news/articles/napping-dui-suspect-found-foxes-231824815.html'),
             ('KTLA', 'https://ktla.com/news/california/chick-fil-a-dui-arrest-foxes-tortoise/')],
 'source_name': 'WCVB',
 'source_url': 'https://www.wcvb.com/article/baby-foxes-tortoise-vehicle-dui-driver-chick-fil-a-drive-thru/74599651'},
{'slug': 'miami-fired-yacht-captain-tender-adrift-defibrillator-coconut-grove',
 'title': 'Florida Man Gets Fired as Yacht Captain, Allegedly Keeps Coming Back for the Booze, the Defibrillator and the Boat',
 'dek': 'Police say the ex-captain of a 97-foot yacht in Coconut Grove treated his old job like a self-serve buffet, then left the $200,000 tender floating in Biscayne Bay on empty.',
 'category': 'Florida Man',
 'location': 'Coconut Grove, Miami-Dade County',
 'date': '2026-12-03',
 'emoji': '🛥️',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top Miami marina scene at golden hour: a gleaming white 97-foot luxury yacht at the dock, and out on the turquoise bay a sleek empty tender boat drifting '
                 "alone and aimlessly, while on the dock a fictional man in a crisp white captain's uniform with an unbuttoned collar tiptoes away carrying an armful of wine bottles, a scuba tank, a "
                 'red toolbox and a bright orange defibrillator case, a bulging backpack on his shoulders, a security camera on a pole pointed right at him, palm trees and Coconut Grove skyline '
                 'behind, surveillance-camera and news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Miami police say a 50-year-old yacht captain fired in October kept returning to the 97-foot yacht he used to run at Grove Isle Marina in Coconut Grove, taking dive gear, a toolbox, wine '
          'and a defibrillator, and later the $200,000 tender, which was found adrift in Biscayne Bay. He was arrested Dec. 1 on burglary and first-degree grand theft charges; he denies taking the '
          'cash or the gun the owner reported missing.',
 'body': ['Most people who get fired clean out their desk once. Police say one Miami yacht captain made it a recurring appointment.',
          'Miami police arrested a 50-year-old former captain of a 97-foot luxury yacht on Tuesday, Dec. 1, accusing him of returning again and again to the boat after he was let go and leaving with '
          'everything from dive gear to wine to an emergency defibrillator, Local 10 News reported. The owner puts the missing property and damage at close to $200,000.',
          '## The breakup',
          'According to the arrest report as described by Local 10 and Cuba en Miami, the man was hired as captain in May. He was fired on Oct. 9 and told to stay away from both the yacht and Grove '
          'Isle Marina in Coconut Grove. The firing was confirmed in writing on Oct. 19.',
          'Most of us, after a letter like that, update the resume. Marina records instead show a car linked to him coming through the gates repeatedly from Oct. 21 to Nov. 5, police say.',
          '## The alleged return visits',
          'Investigators lay it out like a very slow heist movie. On Oct. 22, they say, he boarded the yacht, cut the electricity and left the dock with a towing line. On a later trip he allegedly '
          'took about $9,200 in diving equipment. On Oct. 25, police say, he spent the night aboard. Rent-free, waterfront, Coconut Grove. Bold.',
          "On Oct. 28, surveillance video allegedly shows him walking off with a backpack that looked heavier than when he arrived. About two days later, investigators say, a toolbox and the yacht's "
          'emergency defibrillator left with him too. Nobody is quite sure what the plan was for the defibrillator, but you have to admire a man who prepares for every scenario.',
          '## The grand finale',
          "On Nov. 5, police say, he took the yacht's tender, the smaller boat that ferries people to and from the big one, valued at $200,000. It was later found drifting in Biscayne Bay with an "
          "empty fuel tank. The boat's GPS led to it, and it was returned to the marina.",
          'The owner filed a complaint on Nov. 11. The inventory of what is missing, according to the report, includes about $50,000 in cash, about $25,000 in gold and silver coins, a pistol, dive '
          'gear, a power cable and nearly $5,000 in wine and other alcohol, roughly $126,000 in all. The owner also estimates about $72,000 in damage to the engines, the electrical connections and '
          'the camera system.',
          '## What he says',
          'He denied taking the cash or the gun and denied damaging the yacht, according to Cuba en Miami. Police caught up with him during a traffic stop in Miami.',
          'He is charged with burglary and first-degree grand theft. Under Florida law, stealing property worth $100,000 or more is a first-degree felony that can carry up to 30 years in prison.',
          '## What happens next',
          'At his bond hearing he said he could not afford a private attorney, and prosecutors asked that he stay in custody. The judge ordered him to stay away from the marina and to have no '
          'contact with the owner. His bond was listed as pending.',
          'He is presumed innocent unless proven guilty in court. And if he is cleared, at least nobody can say he left the job without his emergency kit.'],
 'sources': [('Local 10 News (WPLG)', 'https://www.local10.com/news/local/2026/12/02/fired-miami-yacht-captain-takes-items-causes-damage-totaling-nearly-200k-cops-say/'),
             ('Cuba en Miami', 'https://www.cubaenmiami.com/arrestan-a-excapitan-de-un-yate-de-lujo-en-miami-por-el-presunto-robo-de-una-lancha-de-200000-y-otros-bienes-de-valor/'),
             ('Florida Statutes 812.014 (theft)', 'https://m.flsenate.gov/Statutes/812.014')],
 'source_name': 'Local 10 News (WPLG)',
 'source_url': 'https://www.local10.com/news/local/2026/12/02/fired-miami-yacht-captain-takes-items-causes-damage-totaling-nearly-200k-cops-say/'},
{'slug': 'punta-gorda-charter-captain-guilty-boarding-fishermans-boat-viral-video',
 'title': "Florida Charter Captain Jumped Onto a Fisherman's Boat. A Jury Says That Makes Him a Burglar",
 'dek': 'The viral GoPro clip from Charlotte Harbor ended with a first-degree felony conviction and the guidelines say life. The jury needed about an hour.',
 'category': 'Florida Man',
 'location': 'Punta Gorda, Charlotte County',
 'date': '2026-12-03',
 'emoji': '🎣',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top Florida harbor scene under a big concrete bridge at sunset: a furious fictional charter captain in sunglasses and a fishing shirt mid-leap from his big '
                 'white center-console charter boat onto a small flats boat, one hand grabbing the T-top, while a startled fictional young fisherman with a rod and a chest-mounted action camera '
                 'leans back, the passengers on the charter boat clutching their heads, pelicans scattering, spray in the air, GoPro wide-angle fisheye look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': "A Charlotte County jury on Dec. 2 found a 41-year-old Punta Gorda charter captain guilty of burglary with assault, a first-degree felony, for boarding a 23-year-old fisherman's boat "
          'during the April 2025 confrontation in Charlotte Harbor that went viral on GoPro video. The judge revoked his bond and set sentencing for Jan. 19.',
 'body': ["In Florida, a boat is not just a boat. Climb aboard someone else's uninvited with bad intentions, and the law can treat it a lot like breaking into their house.",
          "A 41-year-old Punta Gorda charter captain learned that the hard way Wednesday, when a Charlotte County jury convicted him of burglary with assault for jumping onto a young fisherman's "
          'boat in a confrontation that went viral around the world, The Charlotte Sun and ABC7 Sarasota reported.',
          '## The clip',
          'It happened on April 1, 2025, in Charlotte Harbor near the U.S. 41 bridges. Punta Gorda police said the captain pulled his vessel alongside the other boat, boarded it without permission '
          'and threatened the man on it, ABC7 reported.',
          'The fisherman, a 23-year-old from Punta Gorda, was wearing a GoPro. His video hit social media and went global, which is what happens when you combine Florida, boats and yelling.',
          'The spark, according to the Sun, was not even about him. The captain was upset about another boater he said had been running without navigation lights a few nights earlier, and '
          'prosecutors argued he believed the young fisherman knew that boater. Wrong guy, wrong boat, very public camera.',
          '## The trial',
          'Seven witnesses testified over two days. The fisherman told jurors he feared for his safety. The defense called four passengers from the charter boat. None said they saw the captain touch '
          "the fisherman, but one said he saw him grab the T-top of the fisherman's boat. On cross-examination, that passenger said people aboard had told the driver not to go.",
          'The defense argued the captain meant to push the other boat away, not board it. His lawyer acknowledged that law enforcement testified that\'s an unusual way to push a boat. "It doesn\'t '
          'mean it\'s not possible," he told jurors.',
          'The jury was not persuaded. It deliberated about an hour, the Sun reported, and returned the verdict at 1:25 p.m.',
          '## The charges',
          'He was convicted of burglary with assault or battery, a first-degree felony. The Sun reported the sentencing guidelines allow up to life in prison. Before closing arguments, the judge '
          'tossed a second count, interfering with the taking of fish or game, for insufficient evidence. The Florida Fish and Wildlife Conservation Commission separately filed misdemeanors and '
          'infractions tied to the incident.',
          '## What happens next',
          'The judge revoked his bond and ordered him held, ABC7 reported. Sentencing is set for Jan. 19 in Charlotte County Circuit Court.',
          'He can still appeal. In the meantime, a reminder for everyone on the water this winter: when in doubt, stay in your own boat. It is right there. It has cup holders.'],
 'sources': [('Charlotte Sun (yoursun.com)',
              'https://www.yoursun.com/puntagorda/news/brock-horner-found-guilty-of-burglary-with-assault-faces-15-years/article_6c38e498-1cee-47f3-89c5-f63ab009efbe.html'),
             ('ABC7 Sarasota (mysuncoast.com)', 'https://www.mysuncoast.com/2026/12/02/charter-boat-captain-found-guilty-burglary-with-assault-or-battery-charlotte-harbor-confrontation/')],
 'source_name': 'Charlotte Sun (yoursun.com)',
 'source_url': 'https://www.yoursun.com/puntagorda/news/brock-horner-found-guilty-of-burglary-with-assault-faces-15-years/article_6c38e498-1cee-47f3-89c5-f63ab009efbe.html'},
{'slug': 'wyoming-man-wite-out-raise-paychecks-newcastle',
 'title': 'Wyoming Man Allegedly Gives Himself a Raise With Wite-Out, Turns $75 Into $750',
 'dek': 'Four paychecks, one bottle of correction fluid, and a request for police to come over and talk about it. Up to 50 years now rides on the answer.',
 'state': 'Wyoming',
 'category': 'Across America',
 'location': 'Newcastle, Wyoming',
 'date': '2026-12-03',
 'emoji': '✏️',
 'color': '#475569',
 'image_prompt': 'Photorealistic, over-the-top small-town Wyoming scene at a bank ATM at dusk with snowy plains and a grain elevator behind: a fictional young man in a cowboy hat and work jacket '
                 'hunched over a paycheck on the ATM ledge, carefully painting on it with a tiny brush of white correction fluid, a giant oversized bottle of white correction fluid beside him, a '
                 'blurred stack of other paychecks in his pocket, a brand-new shiny motorcycle riding suit draped over his arm, a security camera above the ATM pointed at him, security-camera '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'A 20-year-old Newcastle, Wyoming, man is accused of using correction fluid to change the amounts on four paychecks, turning $295.50 into $2,760, and depositing them at an ATM, Cowboy '
          'State Daily reported. He told police it was back pay he believed he was owed; he faces four forgery counts and one count of grand theft, with a combined maximum of 50 years.',
 'body': ['Asking the boss for a raise is awkward. According to police in Newcastle, Wyoming, one young man skipped the conversation and went straight to the office supplies.',
          'A 20-year-old Newcastle man is accused of using correction fluid to give four of his paychecks a little extra, then depositing them through a bank ATM, Cowboy State Daily reported. '
          'Florida, take notes. This is how the rest of the country tries to keep up.',
          '## The math',
          'According to the arrest affidavit, here is how the checks allegedly changed. A $90 check became $210. An $80 check became $800. A $75 check became $750, with what the affidavit describes '
          'as an extra zero. And a $50.50 check became an even $1,000.',
          "Add it up and $295.50 in pay turned into $2,760. That's roughly a 900% raise, which beats anything a performance review has ever done for anybody.",
          '## The phone calls',
          'On Monday afternoon, both the young man and his employer called Weston County Dispatch, Cowboy State Daily reported. He asked for an officer to come to his house to talk about his '
          "employer's concerns about his paychecks. A bold move. Most people accused of forgery don't send out the invitation themselves.",
          "A Newcastle police officer asked him how a $75 check became a $750 check. He said he didn't know, according to the affidavit. Police got copies of all four checks, and he was arrested a "
          'little before 5 p.m.',
          '## The explanation',
          'After his arrest, police say, he admitted changing the amounts with correction fluid. The officer wrote that he said the new numbers "represented what he believed he was owed in back '
          'pay."',
          'He also told police some of the money was lost to internet scams. The rest, he said, went to about $970 worth of purchases: a $700 motorcycle riding suit, motorcycle blinkers, a seat bag, '
          'a magazine holder for his rifle and a wall mount for firearms.',
          "The bank's president declined to discuss the case, citing privacy.",
          '## What happens next',
          'He faces four counts of forgery and one count of grand theft. Together, the five felonies carry a combined maximum of 50 years in prison, Cowboy State Daily reported. He was scheduled for '
          'his first appearance Wednesday in Weston County Circuit Court.',
          'He is not the first in Wyoming to try this trick. Cowboy State Daily noted that in 2024 a Thermopolis woman was accused of turning a $400 FFA Alumni check into $1,400. She pleaded guilty '
          'to six felonies and was sentenced in 2025 to 24 to 30 months in prison.',
          'He is presumed innocent unless proven guilty. Still, a word of advice for anyone tempted: correction fluid fixes typos. It does not fix payroll.'],
 'sources': [('Cowboy State Daily', 'https://cowboystatedaily.com/2026/12/02/wyoming-man-allegedly-gives-himself-a-raise-with-wite-out/')],
 'source_name': 'Cowboy State Daily',
 'source_url': 'https://cowboystatedaily.com/2026/12/02/wyoming-man-allegedly-gives-himself-a-raise-with-wite-out/'},
{'slug': 'sanford-wild-hogs-flooding-sterling-meadows-hoa-lawns',
 'title': 'Floodwaters Chase Wild Hogs Into a Sanford HOA, and the Lawns Are Not Up to Code',
 'dek': 'Record St. Johns River flooding sent feral pigs uphill into Sterling Meadows, where they are rooting up the one thing an HOA cares about most.',
 'category': 'Wild Florida',
 'location': 'Sanford, Seminole County',
 'date': '2026-12-03',
 'emoji': '🐗',
 'color': '#65a30d',
 'image_prompt': 'Photorealistic, over-the-top suburban Florida scene at dawn: a herd of muddy wild hogs happily rooting up a perfectly manicured front lawn in a tidy beige subdivision, chunks of '
                 'sod flying through the air, a toppled decorative birdbath, a fictional homeowner in a bathrobe frozen on the front porch holding a coffee mug, a fictional HOA inspector in a polo '
                 'shirt with a clipboard standing on the sidewalk staring in disbelief, flooded woods and standing water visible behind the houses, golden low sunlight, doorbell-camera and '
                 'news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'Record flooding along the St. Johns River has pushed wild hogs out of the soaked woods and into Sterling Meadows, a Seminole County neighborhood near Sanford, where residents say the '
          'animals have been tearing up lawns for about a week. County animal services says the hogs should head back as the water drops, the HOA plans to keep trapping, and FWC says fencing is the '
          'best defense.',
 'body': ['In most Florida subdivisions, the scariest thing that can happen to your lawn is a letter from the HOA. In Sterling Meadows, the letter would have to get in line behind the pigs.',
          'Wild hogs, flushed out of the flooded woods along the St. Johns River, have been wandering into the Seminole County neighborhood near Sanford and digging up yards in search of something '
          'to eat, according to WKMG News 6 and FOX 35 Orlando.',
          '## Why the pigs moved in',
          'The short version: their house flooded. News 6 reports record flooding along the St. Johns River, fed by historic rainfall in Brevard County last month that drained north into the river. '
          'The woods along the flood plain are saturated, so the hogs went looking for higher, drier ground.',
          'Higher, drier ground, it turns out, comes with sprinklers and a mailbox. A River Flood Warning covered Brevard, Seminole, Lake and Volusia counties, FOX 35 reported.',
          '## What the neighbors are seeing',
          'Residents told News 6 the hogs have been coming out of the flood plain for about a week and keep turning up on home security cameras all over the neighborhood. A News 6 crew watched a '
          'group of them working over a yard right next to a house.',
          'The hogs root through the soil looking for food, which is a polite way of saying they plow your St. Augustine grass like they are planting corn. Homeowner Kyle Scarlett told FOX 35 he '
          'noticed a lot more of them after weeks of heavy rain, and that because the neighborhood has an HOA, a torn-up yard is a real problem. He shared videos of the animals at work.',
          'His family now checks outside before leaving the house. Lindsey Rimes, a seven-year resident, told News 6 she checks the backyard before letting her dog out, and hopes the hogs move on '
          'before cold weather arrives. Somewhere, a hog is reading the HOA bylaws and finding no rule against it.',
          '## The official word',
          'Alan Harris, who oversees Seminole County\'s Animal Services Division, told FOX 35 the flooding has left wildlife few places to go. "Some of the pigs have gone into neighborhoods," he '
          'said. He also warned that displaced animals are wandering onto roads and highways, where some have been hit, so drivers near flooded areas should slow down.',
          'Wild hogs are a non-native invasive species in Florida. The Sterling Meadows HOA has hired trappers with dogs and cages before and plans to keep trapping, News 6 reported. FWC says '
          'keeping hogs off a property is difficult and recommends fencing as the best option.',
          '## What happens next',
          'Officials expect the animals to drift back to their natural habitat as the river recedes. Residents admit that could take a while, since the woods are still soaked.',
          "Until then, Sterling Meadows has a new set of residents who never pay dues, never mow and dig holes in everybody else's lawn. Which, to be fair, is also how some HOA boards describe the "
          'neighbors they already have.'],
 'sources': [('WKMG News 6 / ClickOrlando', 'https://www.clickorlando.com/news/local/2026/12/02/wild-hogs-invade-seminole-county-neighborhood-as-flooding-forces-wildlife-from-habitat/'),
             ('FOX 35 Orlando', 'https://www.fox35orlando.com/news/hogs-move-sanford-yards-after-flooding')],
 'source_name': 'WKMG News 6 / ClickOrlando',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/02/wild-hogs-invade-seminole-county-neighborhood-as-flooding-forces-wildlife-from-habitat/'},
{'slug': 'mazzaros-870-pound-provolone-big-cheese-cutting-st-petersburg',
 'title': 'St. Pete Market Takes a Knife to an 870-Pound Provolone, and the Line Forms Early',
 'dek': "It's 22 months old, it weighs about as much as a grand piano, and Mazzaro's sliced it on the sidewalk for anyone who showed up.",
 'category': 'Wild Florida',
 'location': 'St. Petersburg, Pinellas County',
 'date': '2026-12-03',
 'emoji': '🧀',
 'color': '#ca8a04',
 'image_prompt': 'Photorealistic, over-the-top Florida street scene outside an Italian market under bright morning sun and palm trees: a colossal golden pear-shaped wheel of aged provolone taller '
                 'than a person, wrapped in rope netting, sitting on a wooden pallet on the sidewalk, a fictional cheesemonger in a white apron and paper hat sawing into it with an enormous wire '
                 'cheese cutter while crumbs fly, a long line of fictional shoppers in flip-flops and Santa hats holding out paper plates, string lights and red bows on the storefront, local-news '
                 'photo look, invented fictional people only, no logos, no readable text',
 'quick': "Mazzaro's Italian Market in St. Petersburg held its annual free Big Cheese cutting on Wednesday, Dec. 2, slicing into an 870-pound block of 22-month-aged sharp provolone outside the store "
          'on 22nd Avenue North. Shoppers could buy samples and freshly cut pieces on the spot, no pre-order needed.',
 'body': ['Some towns light a tree for the holidays. St. Petersburg cuts a cheese the size of a smart car.',
          "Mazzaro's Italian Market held its annual Big Cheese cutting on Wednesday morning, Dec. 2, taking a blade to an 870-pound block of aged provolone outside the store at 2909 22nd Ave. N., "
          'FOX 13 reported. Admission was free. Self-control was optional.',
          '## The cheese',
          "This year's giant is an Auricchio Stravecchio sharp provolone that has been aging for 22 months, according to FOX 13. For context, 22 months ago most of us still had a 2025 calendar on "
          'the fridge. This cheese has been patiently getting sharper the whole time, which is more than can be said for most of us.',
          'At 870 pounds, it weighs about as much as four grown men, none of whom you would ever try to slice. The cutting started at 10 a.m.',
          '## How it works',
          'Shoppers could buy samples and freshly cut pieces right there at the cutting, with no pre-order required, FOX 13 reported. So yes, you could walk up in flip-flops on a Wednesday morning '
          'and leave with a chunk of the same cheese the whole neighborhood was taking pictures of. That is a very Florida way to do the holidays.',
          '## A tradition that keeps getting bigger',
          "Mazzaro's has been doing this for years. Back in 2021, FOX 13 reported the market was cutting an 840-pound, two-year-aged block from Italy, which arrived in October and needed a forklift "
          "just to get inside. That was the third year of the tradition. This year's block beat it by 30 pounds, which in cheese terms is a full growth spurt.",
          "Mazzaro's itself is a St. Pete institution, a sprawling Italian market known for its deli cases, bakery and coffee. Locals already treat a trip there in December as a sport. The Big "
          'Cheese just gives the sport a mascot.',
          '## What happens next',
          'The cheese gets eaten. That is the whole plan, and honestly, it is a great plan. Somewhere in Pinellas County, a charcuterie board is about to get the best day of its life.',
          'And next December, St. Pete will line up again to watch somebody take a knife to something heavier than their car payment. Some traditions are about lights. This one is about provolone, '
          'and nobody here is complaining.'],
 'sources': [('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/st-petersburg-mazzaros-italian-market-free-big-cheese-cutting'),
             ('FOX 13 Tampa Bay (2021)', 'https://www.fox13news.com/news/cutting-the-cheese-mazzaros-to-slice-820-pound-block-of-aged-provolone-ahead-of-christmas')],
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/st-petersburg-mazzaros-italian-market-free-big-cheese-cutting'},
{'slug': 'naples-lowdermilk-beach-crocodile-swimmers-dad-runs-two-kids',
 'title': 'Crocodile Cruises Past Swimmers at a Naples Beach, Some Stay in the Water Anyway',
 'dek': 'One dad scooped up a kid in each hand and ran. A beachgoer said it looked like Jaws. Others just kept floating.',
 'category': 'Wild Florida',
 'location': 'Naples, Collier County',
 'date': '2026-12-03',
 'emoji': '🐊',
 'color': '#0e7490',
 'image_prompt': 'Photorealistic, over-the-top Gulf Coast beach scene on a bright sunny day: the long dark snout and armored back of a crocodile gliding through calm turquoise water just off the '
                 'sand, a fictional sunburned man in board shorts high-stepping out of the shallows with a beach ball, a fictional woman on the beach waving both arms to warn swimmers, while two '
                 'fictional floaters on pool noodles further out sip from cups completely unbothered, beach umbrellas and white sand, phone-video snapshot look, invented fictional people only, no '
                 'logos, no readable text',
 'quick': 'A crocodile swam just off the shoreline at Lowdermilk Beach in Naples, with swimmers on both sides of it, WINK News reported in November. A witness said a young man ran out of the water '
          'carrying two kids, some people stayed in the water, nobody was hurt, and FWC confirmed it was a crocodile, not an alligator.',
 'body': ['Florida beaches come with a few standard warnings. Rip currents. Jellyfish. The guy with the metal detector who will absolutely walk through your towel.',
          'At Lowdermilk Beach in Naples, add one more: a crocodile doing the backstroke between the tourists.',
          '## The sighting',
          'WINK News reported on Nov. 9 that beachgoers spotted the reptile swimming just off the shoreline, and video of it spread online. The story got a second life this week when The Cool Down '
          'picked it up.',
          'Beachgoer Ralph Prezioso told WINK that a young man ran out of the water carrying two kids, one in each hand. He said it "looked like the movie Jaws was about to happen all over again."',
          'The scary part, Prezioso said, was that people were in the water both in front of the animal and beyond it. Meaning the crocodile was not at the edge of the swim zone. It was in the '
          'middle of the swim zone.',
          '## The warning crew',
          'Beachgoers Giselle and Luna Spasojevic tried to get people out, WINK reported, with Luna calling out warnings to swimmers. One of them told WINK it was nerve-wracking and that they were '
          'shaking.',
          'And yet, many people stayed in the water. This is the most Florida detail of all. Somewhere in that surf, a man looked at a crocodile, looked at his drink, and decided the drink was the '
          'bigger priority.',
          '## Crocodile, not alligator',
          'Some people first assumed it was a gator. WINK confirmed with FWC that it was a crocodile. The quick way to tell: crocodiles have a narrower, V-shaped snout, and alligators have a wider, '
          'U-shaped one. South Florida is one of the few places on Earth where you can have this debate in person.',
          "FWC's advice is the same either way: do not feed them and do not approach them. If a gator or croc has you worried, FWC's nuisance hotline is 866-FWC-GATOR (866-392-4286). Nobody was "
          'hurt.',
          '## What happens next',
          'Prezioso told WINK he went back to the beach but hoped not to see the reptile again. "I\'ll take the manatee," he said.',
          'Fair enough. Manatees are the golden retrievers of the Gulf. Crocodiles are more like the neighbor who never waves back. Both are Florida, and both were here first.'],
 'sources': [('WINK News', 'https://www.winknews.com/news/collier/lowdermilk-beach-crocodile-in-naples-leaves-beachgoers-uneasy/article_2b4871dc-647b-4164-a9a5-303e39e20493.html'),
             ('The Cool Down', 'https://www.thecooldown.com/outdoors/naples-florida-beach-crocodile-swimmers-flee/')],
 'source_name': 'WINK News',
 'source_url': 'https://www.winknews.com/news/collier/lowdermilk-beach-crocodile-in-naples-leaves-beachgoers-uneasy/article_2b4871dc-647b-4164-a9a5-303e39e20493.html'},
{'slug': 'alaska-pilot-plane-seized-six-pack-beer-supreme-court',
 'title': 'Alaska Pilot Lost His Plane Over Beer. Now the Supreme Court Is Arguing About the Six-Pack',
 'dek': 'Justice Thomas called it the "most dangerous six-pack in history." Justice Kagan was not so sure it was a joke.',
 'state': 'Alaska',
 'category': 'Across America',
 'location': 'Fairbanks, Alaska',
 'date': '2026-12-03',
 'emoji': '🛩️',
 'color': '#1e40af',
 'image_prompt': 'Photorealistic, over-the-top scene inside a grand marble courtroom with tall columns: a small vintage red-and-white bush plane with floats parked dramatically in the middle of the '
                 'aisle, a single six-pack of generic unlabeled beer cans resting on a velvet pillow on an evidence table under a spotlight, fictional robed judges leaning forward from the bench '
                 'with raised eyebrows, fictional lawyers gesturing at the beer, snowy Alaska mountains visible through a tall window, cinematic lighting, invented fictional people only, no logos, '
                 'no readable text',
 'quick': "The U.S. Supreme Court heard arguments Tuesday over whether Alaska could take an 83-year-old pilot's 1969 Cessna because beer was aboard a 2012 flight to Beaver, a village that bans "
          'alcohol. He was convicted of a misdemeanor, and his lawyers say losing the plane is an unconstitutionally excessive fine. A ruling is expected by the end of June.',
 'body': ['Florida has a lot of rules about what you cannot bring on a boat. Alaska, it turns out, will take the whole airplane.',
          'On Tuesday, the U.S. Supreme Court spent its morning on a question that sounds like a bar argument: should a man lose his plane over beer?',
          '## The flight',
          'Back in April 2012, a bush pilot was flying a passenger from Fairbanks to Beaver, an Alaska village that bans the sale, importation and possession of alcohol, CBS News and Reuters '
          'reported.',
          "Troopers found beer in the passenger's luggage, three cases, or 72 cans, according to Reuters. Police said at least one six-pack of Budweiser was visible in a plastic grocery bag. The "
          'pilot says the beer was not his and he did not see it.',
          '## The punishment',
          'A jury convicted him and his company of a misdemeanor, knowingly transporting alcohol into a dry village. The passenger pleaded guilty. A judge fined the pilot and his company $3,000 and '
          'sentenced him to three days in jail, though Reuters reports he never served them.',
          'Then the state went after the plane, a 1969 Cessna that a lower court valued at $95,000. He says it is now worth about $150,000. A trial judge called the forfeiture unconstitutionally '
          'excessive. An appeals court reversed that, and the Alaska Supreme Court upheld it.',
          '## The arguments',
          "The pilot is now 83, retired and living in Idaho. His lawyers at the Institute for Justice argue the forfeiture violates the Constitution's ban on excessive fines and that Alaska judged "
          'him by the general harms of alcohol rather than what he actually did. Alaska, backed by the Trump administration, says it is a reasonable way to protect remote villages.',
          'Justice Neil Gorsuch put the pilot\'s side bluntly: "One beer and you lose your plane and your livelihood forever." Justice Clarence Thomas joked that it was the "most dangerous six-pack '
          'in history."',
          'Justice Elena Kagan pushed back, saying in isolated communities "every six-pack can kill somebody," and that taking the instrument of the offense has a kind of rough justice to it. Some '
          'justices floated sending the case back for more detail, Reuters reported.',
          '## What happens next',
          'A ruling is expected by the end of June. Until then, an 83-year-old man is waiting to find out whether one grocery bag of Budweiser cost him an airplane.',
          'Down here in Florida, we would like to remind everyone that this would never happen with a golf cart. Mostly because nobody would want ours.'],
 'sources': [('CBS News', 'https://www.cbsnews.com/news/supreme-court-alaska-pilot-plane-seized-beer-most-dangerous-six-pack-in-history/'),
             ('Reuters via The Spokesman-Review', 'https://www.spokesman.com/stories/2026/dec/01/us-supreme-court-split-over-alaskas-seizure-of-man/')],
 'source_name': 'CBS News',
 'source_url': 'https://www.cbsnews.com/news/supreme-court-alaska-pilot-plane-seized-beer-most-dangerous-six-pack-in-history/'},
{'slug': 'south-carolina-woman-ai-fake-license-70000-ram-port-angeles',
 'title': 'South Carolina Woman Accused of Using an AI-Made License to Buy a $70,000 Ram, Then Coming Back for It',
 'dek': 'Deputies say the dealership was happy to see her again. So were they.',
 'state': 'Washington',
 'category': 'Across America',
 'location': 'Port Angeles, Washington',
 'date': '2026-12-03',
 'emoji': '🛻',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top scene on a car dealership lot at golden hour in the rainy Pacific Northwest: a gleaming oversized generic pickup truck with a giant red bow on the '
                 "hood, a fictional woman in sunglasses reaching for the keys held out by a fictional smiling salesman, while two fictional sheriff's deputies in green-and-tan uniforms step out from "
                 "behind the truck, a giant glowing hologram of a driver's license floating in the air with a glitchy digital texture and no readable text, evergreen trees and mountains behind, "
                 'cinematic news-photo look, invented fictional people only, no logos, no readable text, no badges',
 'quick': "Clallam County deputies in Washington say a 38-year-old South Carolina woman used an altered license with another woman's information and her own photo to apply for financing on a new "
          '2027 Ram 1500 worth over $70,000 at a Port Angeles dealership. When she returned to finish the purchase, deputies were waiting, and they say she admitted using AI to make the license.',
 'body': ['There are two rules for using a fake ID. Rule one: do not. Rule two: if you ignore rule one, do not go back to the same counter the next day.',
          'Deputies in Clallam County, Washington, say a 38-year-old South Carolina woman broke both rules at a car dealership in Port Angeles.',
          '## The truck',
          "The Clallam County Sheriff's Office says someone applied for credit at Wilder Auto Center under another woman's identity to buy a new 2027 Ram 1500 worth more than $70,000, KIRO 7 and the "
          'Peninsula Daily News reported.',
          "According to deputies, the suspect handed over an altered South Carolina driver's license with the victim's personal details and her own photo. A pickup that nice deserves a better origin "
          'story.',
          '## How it fell apart',
          "On Nov. 20, the real woman got an alert that her information had been used to apply for vehicle financing, and the sheriff's office started investigating. Deputies contacted the "
          'dealership, identified a suspect, and then learned she planned to come back to finish the purchase.',
          'So they arranged a welcome party. Around 3:38 p.m. on Saturday, Nov. 21, she arrived with a man, and two deputies detained them both, the Peninsula Daily News reported. The man was '
          'released because investigators did not find enough probable cause to arrest him.',
          '## The AI part',
          "In an interview, deputies say, she admitted using the victim's information without permission and said she used artificial intelligence to make the license by combining that information "
          'with her own photo.',
          'The sheriff\'s office said the case "highlights how artificial intelligence can be used to facilitate identity theft and financial fraud," and warned that fake documents may get harder to '
          'spot. Fair. But the oldest detection system in the world still works fine: the real person getting a text about a truck she never ordered.',
          '## What happens next',
          'She was booked into the Clallam County Jail on investigation of first-degree identity theft and first-degree theft and was due for a first appearance in Clallam County Superior Court. '
          'Like everyone, she is presumed innocent until proven guilty.',
          'Florida would like the record to show that when our people go truck shopping with bad paperwork, they at least have the decency not to come back for the floor mats.'],
 'sources': [('Peninsula Daily News', 'https://www.peninsuladailynews.com/2026/11/23/south-carolina-woman-arrested-after-attempting-vehicle-purchase/'),
             ('KIRO 7', 'https://www.kiro7.com/news/local/woman-accused-using-ai-made-fake-id-try-buy-70k-truck-port-angeles/VVTOULTQCJBIVARXAZBY6IXQNI/')],
 'source_name': 'Peninsula Daily News',
 'source_url': 'https://www.peninsuladailynews.com/2026/11/23/south-carolina-woman-arrested-after-attempting-vehicle-purchase/'},
{'slug': 'coral-gables-fake-residents-public-hearings-crystal-residences',
 'title': "Coral Gables 'Neighbors' Lined Up to Cheer a Development. Their Addresses Didn't Exist.",
 'dek': 'Reporters knocked on more than a dozen doors the speakers claimed as home. Nobody had heard of them, and at least five of the doors were imaginary.',
 'category': 'Wild Florida',
 'location': 'Coral Gables, Miami-Dade County',
 'date': '2026-12-02',
 'emoji': '🏘️',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top scene at a packed wood-paneled Florida city commission meeting: a line of eager fictional speakers in matching pastel polo shirts waiting at a lectern, '
                 'each clutching a speaker card, while behind them a giant translucent cardboard cutout of a front door with a welcome mat floats in the air like a mirage, a fictional bewildered '
                 'resident in the audience holding up a street map with a magnifying glass, commissioners on the dais leaning forward with raised eyebrows, warm fluorescent light, local-news photo '
                 'look, invented fictional people only, no logos, no readable text',
 'quick': 'A Miami Herald investigation found that about a dozen people who spoke for the Crystal Residences apartment project at Coral Gables meetings gave city addresses where they did not live, '
          'and at least five of the addresses do not exist. Ten of them also spoke for other developments at Miami-Dade County meetings. Gables police are investigating, a lawsuit seeks to undo the '
          'zoning approval, and the developer says it never paid anyone or told them to misstate where they live.',
 'body': ['Every public hearing in Florida has a familiar cast. The retiree with the binder. The guy who brings his own laser pointer. The neighbor who has been mad about the same stop sign since '
          '1987.',
          'In Coral Gables, according to a Miami Herald investigation, the cast also included neighbors who were not neighbors, living at addresses that were not addresses.',
          '## The project',
          'The fight is over Crystal Residences, a nine-story building planned for 110 Phoenetia Ave. The Herald reports it would bring 184 apartments and 16 live-work units, replacing a defunct '
          'church and a beloved green space called the Garden of Our Lord. The developer is linked to Chicago-based Fifield Companies.',
          'Speakers at public hearings have to state their name and address on the record. A lot of supportive speakers did exactly that, and many said they lived right there in the Gables. That '
          'carries weight. A resident asking the city to build it sounds a lot better than a stranger from three zip codes away asking the same thing.',
          '## The door-knocking',
          'Some longtime Gables residents got suspicious. One of them, Omar Packard, found the testimony oddly uniform and started checking. "I was certain that they were fake," he told the Herald.',
          'Then the Herald did the legwork. Reporters visited more than a dozen addresses that speakers gave. None of the speakers lived at any of them, and the actual residents had never heard of '
          'them. At least five of the addresses do not exist at all. One speaker gave three different addresses in four months. Two others listed apartment numbers in a Douglas Road building that '
          'holds offices, not apartments.',
          'It gets wider. Ten of the Gables speakers also showed up at Miami-Dade County meetings to support other projects, including homes in the Redland and a golf course redevelopment in '
          'Kendall, often giving different addresses there. At one county meeting, a man said he overheard two people in line talking about being paid to attend.',
          '## The vote went ahead anyway',
          'At an Aug. 25 commission meeting, attorney David Winker played commissioners a video compilation of speakers he says gave fraudulent addresses. Mayor Vince Lago and other commissioners '
          'called for a police investigation. Then they approved the final zoning changes, 3-1, with Commissioner Melissa Castro voting no.',
          'Lago says the commission relied on expert testimony, not public comment. The city attorney said comments from regular folks at the lectern don\'t count as competent substantial evidence anyway. Which raises a '
          'philosophical question every Floridian has wondered during a four-hour meeting: then why are we all still here?',
          '## What happens next',
          'Coral Gables police are investigating. Police Chief Ed Hudak said lying about an address likely would not lead to prosecution, a view Winker disputes. Winker and activist Bonnie Bolton '
          'are suing the city and a Fifield-linked company to overturn the approvals, arguing the speakers committed perjury by giving false addresses under oath.',
          'Fifield says it hired a community-outreach consultant to find supporters, but that it never paid or compensated speakers or told anyone to misrepresent themselves, and that it is '
          "cooperating with the investigation. None of the speakers the Herald reached said they were paid. The Herald also reported Fifield gave $10,000 to Lago's political committee days before "
          'the final vote.',
          'So the next time someone at the lectern says they live just down the street, Coral Gables may want to ask one follow-up question: which street, exactly? And does it exist?'],
 'sources': [('Miami Herald / Tampa Bay Times', 'https://www.yahoo.com/news/politics/articles/people-come-florida-community-meetings-140000186.html'),
             ('Miami Herald', 'https://www.yahoo.com/news/us/articles/supporters-controversial-project-gave-fake-101500988.html'),
             ('Local 10 News', 'https://www.local10.com/news/local/2026/08/26/fight-continues-in-coral-gables-over-garden-of-our-lord-development-proposal/')],
 'source_name': 'Miami Herald / Tampa Bay Times',
 'source_url': 'https://www.yahoo.com/news/politics/articles/people-come-florida-community-meetings-140000186.html'},
{'slug': 'booker-high-coach-lyft-rides-school-rental-cars-sarasota-arrest',
 'title': 'Florida Coach Accused of Driving Lyft in Rental Cars Billed to the School District',
 'dek': "Police say the rental dates lined up neatly with 160 Lyft rides. The district's tab: more than $16,000.",
 'category': 'Florida Man',
 'location': 'Sarasota, Sarasota County',
 'date': '2026-12-02',
 'emoji': '🚗',
 'color': '#1d4ed8',
 'image_prompt': 'Photorealistic, over-the-top Florida night scene: a shiny generic white rental sedan parked under a palm tree outside a high school football stadium with glowing field lights, the '
                 "car absolutely crammed with a whistle, clipboard, orange cones and a coach's cap on the dashboard, while a glowing phone on the dashboard mount shows a map with a pickup pin (no "
                 'readable text), a fictional confused passenger with a suitcase climbing into the back seat next to a pile of practice footballs, sodium lights, phone-snapshot news look, invented '
                 'fictional people only, no logos, no readable text, no rideshare branding',
 'quick': "Sarasota police say the former head football coach and athletic director at Booker High School billed more than $16,000 in rental cars to Sarasota County Schools' central account, and "
          'that his bank account received Lyft deposits on dates matching the rentals, with 160 Lyft rides completed in the rental cars. The 46-year-old turned himself in Monday, Nov. 30, on a '
          'charge of scheming to defraud under $20,000 and bonded out Tuesday.',
 'body': ['Every coach knows the importance of transportation. Get the team to the game. Get the team home. Get the equipment there in one piece.',
          "Sarasota police say one former coach found a fourth use for a rental car: picking up strangers for Lyft, on the school district's dime.",
          '## The charges',
          'The former head football coach and athletic director at Booker High School turned himself in at the Sarasota County Jail on Monday, Nov. 30, FOX 13 reported. The 46-year-old Orlando man '
          'is charged with one count of scheming to defraud under $20,000. He bonded out on Tuesday.',
          "According to police, between March 2023 and April 2026 he made more than $16,000 in unauthorized or suspicious car rentals, billed to Sarasota County Schools' central billing account. "
          'Many of them happened during holiday breaks, when there were no school events that would need a rental car.',
          '## The Lyft part',
          'Here is where detectives say the receipts got interesting. Police say he had an active Lyft account, and his personal bank account got Lyft deposits on dates that matched the rental '
          'charges. Over about two years, police say, he completed 160 Lyft rides in the rental vehicles.',
          'That is a lot of five-star ratings for a car the taxpayers were renting. Somewhere out there, a Sarasota rider is learning that their pickup was technically a school field trip.',
          '## How it came out',
          'An interim principal reported concerns to the district in April, and district police investigated before handing the case to Sarasota police. A district investigation found 55 unapproved '
          'rental-car transactions costing more than $15,000, WWSB reported in September. The coach acknowledged some of the travel was personal, including a trip to Los Angeles for a UCLA '
          'basketball game during winter break, the station reported.',
          'He resigned in July. In a statement at the time, he said he had spent his own money supporting Booker athletics and that the rentals were used for athletic transportation and shared by '
          "coaches and staff. In October, his attorney said the district's findings were only one side of the story.",
          '## The fallout',
          'The bill did not just land on the district. FOX 13 reported that many players left the program after his departure, and Booker did not have enough players for a varsity team this season.',
          'In Florida, organized fraud involving less than $20,000 is a third-degree felony, punishable by up to five years in prison.',
          'The case is still under investigation. He is presumed innocent, and unlike the rental cars, his day in court will not come with a mileage charge.'],
 'sources': [('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/booker-high-football-coach-arrested-billing-16k-rental-cars-sarasota-school-district'),
             ('WWSB ABC7', 'https://www.mysuncoast.com/2026/09/24/sarasota-schools-investigation-finds-former-booker-coach-misused-rental-vehicles/'),
             ('WWSB ABC7', 'https://www.mysuncoast.com/2026/10/01/former-booker-high-coachs-attorney-responds-audit-findings-over-rental-car-spending/'),
             ('Florida Statutes 817.034', 'https://www.flsenate.gov/Laws/Statutes/2026/817.034')],
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/booker-high-football-coach-arrested-billing-16k-rental-cars-sarasota-school-district'},
{'slug': 'south-dakota-cat-blueberry-amazon-return-box-600-miles-omaha',
 'title': 'South Dakota Cat Gets Duct-Taped Into an Amazon Return and Rides 600 Miles to Omaha',
 'dek': 'UPS security called the next day with a question nobody wants to hear about a return: are you missing any pets?',
 'state': 'South Dakota',
 'category': 'Across America',
 'location': 'Meadow, South Dakota',
 'date': '2026-12-02',
 'emoji': '🐈',
 'color': '#9333ea',
 'image_prompt': 'Photorealistic, over-the-top scene in a huge brightly lit package sorting warehouse: a plain brown cardboard box on a conveyor belt with its duct tape peeled back and a fluffy '
                 'unbothered gray cat calmly poking its head out like a VIP passenger, two fictional warehouse workers in high-visibility vests frozen mid-step with jaws dropped, one holding a '
                 'clipboard, towering stacks of boxes in the background, cinematic news-photo look, invented fictional people only, no logos, no readable text, no shipping labels with text',
 'quick': 'Rebekah Veal of near Meadow, South Dakota, sealed up an Amazon return with duct tape and dropped it at a UPS store in Belle Fourche, not knowing her cat Blueberry was inside. UPS workers '
          'found him nearly 600 miles away in Omaha, Nebraska, and a veterinarian driving home for Thanksgiving gave him a ride back. He is home and, by all accounts, completely unbothered.',
 'body': ['Florida has a long, proud tradition of animals turning up where they should not be. Gators in pools. Iguanas in toilets. Pigs on the highway.',
          'But this week, South Dakota sent in a strong entry: a cat who mailed himself to Nebraska.',
          '## The return',
          'Rebekah Veal, who lives near Meadow, South Dakota, had an Amazon return to send back, KFYR reported. She packed the box, sealed it with duct tape, slapped on the return label and took it '
          'to a UPS store in Belle Fourche.',
          'What she did not know: Blueberry, her calm, gentle and admittedly spoiled cat, loves boxes. And he was in that one.',
          '## The phone call',
          'Nearly 24 hours later, a security manager from UPS called Veal and asked whether she was missing any four-legged critters, KFYR reported. Workers had found Blueberry in the package in '
          'Omaha, Nebraska, nearly 600 miles from home.',
          'Veal said she was very panicked. Blueberry, from everything reported, was not. Neither station reported any injuries.',
          'Every Florida snowbird knows 600 miles is a serious trip. That is a little shy of the drive from Pensacola to Miami, minus the gas stations and the tolls, plus a lot of duct tape.',
          '## The ride home',
          "Getting him back took a small army of cat people. Veal reached out to Khloe and Kristy Campbell, a daughter and mother who run Khloe's Kat Project in Hettinger, North Dakota. Kristy "
          'posted about Blueberry on pet pages across the Dakotas, and the post took off, WWSB reported.',
          'The fix turned out to be a holiday coincidence: an Omaha veterinarian was already driving home to Hettinger for Thanksgiving and gave Blueberry a lift. He made it home in time for the '
          'holiday.',
          '## Lessons learned',
          'Veal says she will be checking boxes much more carefully from now on. That may be wise. "He is so chill. He could very well do it again," she told KFYR.',
          'So, a public service reminder for all 50 states, Florida included: before you tape up that return, count your cats. Amazon has a very generous return policy, but it does not cover those.'],
 'sources': [('KFYR', 'https://kfyrtv.com/2026/12/01/blueberry-cat-travels-600-miles-accidental-delivery'),
             ('WWSB ABC7', 'https://www.mysuncoast.com/2026/12/02/cat-shipped-600-miles-home-after-getting-sealed-amazon-return-box/')],
 'source_name': 'KFYR',
 'source_url': 'https://kfyrtv.com/2026/12/01/blueberry-cat-travels-600-miles-accidental-delivery'},
{'slug': 'warren-sapp-arrested-hillsborough-records-request-pushed-sergeant',
 'title': 'Warren Sapp Wanted Public Records. Deputies Say He Shoved a Sergeant Instead.',
 'dek': 'The paperwork just needed processing. Deputies say the Hall of Famer did not like waiting, and an hour of de-escalation later, things got physical.',
 'category': 'Florida Man',
 'location': 'Tampa (Ybor City), Hillsborough County',
 'date': '2026-12-02',
 'emoji': '🏈',
 'color': '#b91c1c',
 'image_prompt': 'Photorealistic, over-the-top dramatic scene inside a bright, bland government records office lobby in Tampa with a long service counter, take-a-number machine and rows of plastic '
                 'chairs: a towering fictional man in a tracksuit leaning over the counter mid-argument with arms spread wide, a stack of paper forms flying into the air like confetti, a calm '
                 "fictional records clerk behind thick glass holding up one finger, two fictional sheriff's deputies in green uniforms stepping in from the side, a bewildered fictional citizen in "
                 'the background clutching a number ticket, harsh fluorescent light, bodycam-still look with slight fisheye, invented fictional people only, no logos, no readable text, no badges '
                 'with text',
 'quick': "The Hillsborough County Sheriff's Office says Pro Football Hall of Famer Warren Sapp, 53, made a public records request at the HCSO Records Unit in Ybor City on Tuesday, Dec. 1, then "
          'became combative when told it had to be processed first. After about an hour of attempts to calm him down, deputies trespassed him, and they say he pushed a sergeant on the way out. He '
          'was charged with battery on a law enforcement officer, resisting an officer with violence and trespass.',
 'body': ['Public records are a beautiful thing in Florida. The Sunshine State lets almost anybody walk into a government office and ask for almost anything. The one catch is the same catch as the '
          'DMV, the deli counter at Publix and every theme park ride ever built: you have to wait.',
          "According to the Hillsborough County Sheriff's Office, Warren Sapp did not want to wait. And by the time Tuesday afternoon was over, the former Buccaneers great had a very different set "
          'of documents with his name on them.',
          '## The request',
          "Sapp, 53, went to the HCSO Records Unit at the Sheriff's Operations Center in Ybor City on Tuesday, Dec. 1, the sheriff's office said in a news release. He put in a public records "
          'request. The records custodian took it and told him the request had to be processed before he could look at anything.',
          "That, deputies say, is where it went sideways. The sheriff's office says Sapp became angry and confrontational with several staff members, cursed, and caused a disturbance while another "
          'citizen was trying to do business at the counter. FOX 13 reported that body camera video shows him cursing and making a scene. Officials have not said what records he was asking for.',
          'A quick reminder for everyone at home: "processing" is not a conspiracy. It is a person finding a file.',
          '## The hour',
          'Deputies spent roughly an hour trying to de-escalate, according to the release. That is longer than most first quarters. When it did not work, they decided to trespass him from the '
          'building.',
          "While deputies escorted him out, the sheriff's office says, Sapp became confrontational again and pushed an HCSO sergeant who was helping with the escort. He was arrested on the spot "
          'around 3:55 p.m.',
          'Sheriff Chad Chronister did not mince words. He said Sapp keeps pushing the limits to stay in the spotlight, and added that putting hands on a deputy "is not a publicity stunt."',
          '## Not his first records-counter showdown',
          'This is not the first time in 2026 that a Florida government lobby has hosted a Warren Sapp production. In May, WSVN reported he was charged with interfering with city employees after an '
          'April confrontation at Hollywood City Hall, where police said he tried to get into areas of the building that are not open to the public. A judge put him on pretrial supervision and '
          "barred him from the Hollywood Police Department's records division.",
          'Back in 2024, Okeechobee County deputies detained him after he would not give his name during an investigation. Prosecutors later said that case would not support a conviction, and Sapp '
          'filed a $20 million claim alleging his civil rights were violated, WPTV reported.',
          '## What the charges mean',
          'Sapp faces three charges: battery on a law enforcement officer, resisting an officer with violence, and trespass in an occupied structure or conveyance. Under Florida law, battery on a '
          'law enforcement officer is bumped up to a third-degree felony, and resisting with violence is also a third-degree felony. Each can carry up to five years in prison. The trespass charge is '
          'a misdemeanor.',
          "The sheriff's office called it an active investigation. As of Tuesday evening, reports did not include a statement from Sapp or an attorney.",
          'So the lesson, for Hall of Famers and regular folks alike: the records will come. The sergeant does not need to be moved to make them come faster. Sapp is presumed innocent, and like '
          'everyone else in that lobby, he will get his turn in court.'],
 'sources': [("Hillsborough County Sheriff's Office", 'https://www.teamhcso.com/News/PressRelease/dfa2fd50-98fd-4b05-a803-802d93184421/26-208'),
             ('FOX 13 Tampa Bay', 'https://www.fox13news.com/news/warren-sapp-arrested-pro-football-hall-famer-accused-pushing-hcso-sergeant'),
             ('ESPN / Associated Press', 'https://www.espn.com/nfl/story/_/id/50658525/warren-sapp-arrested-accused-shoving-officer-records-request'),
             ('WSVN 7News', 'https://wsvn.com/news/local/broward/nfl-hall-of-famer-warren-sapp-charged-with-obstructing-hollywood-city-hall-staff/'),
             ('Florida Statutes 784.07', 'https://www.flsenate.gov/Laws/Statutes/2026/784.07')],
 'source_name': "Hillsborough County Sheriff's Office",
 'source_url': 'https://www.teamhcso.com/News/PressRelease/dfa2fd50-98fd-4b05-a803-802d93184421/26-208'},
{'slug': 'new-port-richey-man-five-below-black-friday-line-drove-onto-sidewalk',
 'title': "Florida Man Accused of Driving Onto Sidewalk at Five Below's Black Friday Line",
 'dek': 'They were hoping to be among the first 12 customers. Deputies say he was hoping to scare them out of line.',
 'category': 'Florida Man',
 'location': 'New Port Richey, Pasco County',
 'date': '2026-12-02',
 'emoji': '🛒',
 'color': '#7c3aed',
 'image_prompt': 'Photorealistic, over-the-top comedic late-night Florida strip-mall scene on Black Friday eve: a row of empty folding camp chairs, cozy blankets, a thermos and snack bags lined up neatly on the sidewalk outside a dark discount store with an unreadable glowing sign, and an old parked sedan sitting awkwardly with one front tire up on the curb in a squashed row of landscaping bushes, mulch and leaves scattered, headlights glowing, sodium parking-lot lights and palm trees, a distant parked sheriff cruiser with soft blue lights, phone-snapshot news look, no people, no logos, no readable text',
 'quick': 'Pasco County deputies say a 37-year-old New Port Richey man flashed his lights and shouted profanities at people camped outside the Five Below on Strength Avenue just before midnight on '
          'Black Friday, then drove onto the sidewalk when a fourth person walked up, damaging bushes and his own car. All four told deputies they feared he would run them over; one was a minor. He '
          'was charged with multiple counts of aggravated assault.',
 'body': ['Black Friday brings out the best in people. The thermoses. The folding chairs. The quiet sidewalk friendships of strangers united by a single goal: getting through the door before the '
          'good stuff is gone.',
          'And then, every so often, it brings out somebody in a car.',
          '## The line',
          'Just before midnight on Black Friday, Nov. 27, three people were camped outside the Five Below on Strength Avenue in New Port Richey, WFLA reported. They were hoping to be among the first '
          '12 customers through the door.',
          'Twelve. Not a thousand. Not a stampede. A dozen. This was the coziest Black Friday line in Florida, and Pasco County deputies say a 37-year-old New Port Richey man decided it needed some '
          'excitement.',
          '## The headlights',
          'According to deputies, the man sat in his car in the parking lot, flashed his lights at the campers and shouted profanities at them. It is unclear what he hoped to accomplish. You cannot '
          'honk your way to the front of a line you are not in.',
          'Then a fourth person walked up to join the group. That is when, deputies say, he drove up onto the sidewalk, flattening bushes and damaging his own vehicle in the process. Then he left. '
          'Then he came back.',
          'Deputies found him back in the parking lot with his window down, which is a very relaxed posture for a man who had allegedly just turned a strip-mall sidewalk into a demolition derby.',
          '## The charges',
          'All four people told deputies they were afraid of his erratic behavior and feared he would run them over, WFLA reported. One of them was a minor.',
          'He was charged with multiple counts of aggravated assault. Under Florida law, aggravated assault is a third-degree felony, punishable by up to five years in prison per count. Reports did '
          'not mention a bond amount.',
          'Deputies did not say why he was so upset about a line outside a store where most things cost about five dollars.',
          '## Doorbusters, not door-busting',
          'Florida has a proud tradition of holiday shopping chaos. But there is a difference between busting doors and busting bushes with a sedan.',
          'Nobody was hurt, and presumably the 12 lucky shoppers still got their deals. The man in the car got a different kind of receipt. He is presumed innocent until proven guilty, and he will '
          'not need to camp out for his court date.'],
 'sources': [('WFLA', 'https://www.wfla.com/news/pasco-county/new-port-richey-man-threatened-to-run-over-black-friday-shoppers-deputies-say/'),
             ('Yahoo News / WFLA', 'https://www.yahoo.com/news/articles/port-richey-man-threatened-run-013720080.html'),
             ('Pasco News Online', 'https://www.pasconewsonline.com/new-port-richey-man-accused-of-driving-toward-black-friday-shoppers-outside-five-below/'),
             ('Florida Statutes 784.021', 'https://www.flsenate.gov/Laws/Statutes/2026/784.021')],
 'source_name': 'WFLA',
 'source_url': 'https://www.wfla.com/news/pasco-county/new-port-richey-man-threatened-to-run-over-black-friday-shoppers-deputies-say/'},
{'slug': 'key-west-burns-rum-soaked-hurricane-flags-quiet-2026-season',
 'title': 'Key West Soaks Hurricane Flags in Rum and Sets Them on Fire to End the Season',
 'dek': 'The flags never flew once this year. The Conch Republic torched them anyway, with a conch-shell fanfare and a Minister of Rum.',
 'category': 'Wild Florida',
 'location': 'Key West, Monroe County',
 'date': '2026-12-02',
 'emoji': '🔥',
 'color': '#ea580c',
 'image_prompt': 'Photorealistic, over-the-top twilight celebration on a Key West waterfront park, palm trees silhouetted against a pink and orange sunset over the harbor, a red-and-black square '
                 'storm warning flag with a black center square going up in a huge whoosh of blue and orange flame held aloft on a pole, a fictional man in a tropical shirt pouring a bottle of amber '
                 "rum onto it, another fictional man in a mock admiral's hat blowing a giant conch shell, a cheering crowd of fictional locals and tourists with drinks raised, string lights, festive "
                 'smoke, cinematic news-photo look, invented fictional people only, no logos, no readable text',
 'quick': 'On Monday, Nov. 30, Conch Republic officials in Key West soaked hand-sewn red-and-black hurricane warning flags in rum and set them on fire at Truman Waterfront Park to mark the end of '
          'the 2026 hurricane season. More than 200 people watched. The Keys never needed the flags this year: the season had 10 named storms and just one hurricane, the fewest Atlantic hurricanes '
          'since 1925.',
 'body': ['Most places mark the end of hurricane season by quietly putting the plywood back in the garage. Key West marks it by setting the warning flags on fire. With rum.',
          'On Monday evening, Nov. 30, more than 200 people gathered at Truman Waterfront Park to watch Conch Republic officials douse red-and-black hurricane warning flags and torch them, Keys '
          'Weekly reported. Locals and tourists cheered as the rum-soaked flags went up in flames, according to WSVN.',
          '## The ceremony',
          "Every great ritual needs a cast. Key West's Mayor Sam Kaufman, who also serves as the Conch Republic's prime minister, presided. Conch Republic Navy Adm. Seth Salzmann blew a conch shell. "
          'And Paul Menta, the Conch Republic\'s Speaker of the House and self-styled "Ad-Minister of Rum," poured rum from his Key West Legal Rum Distillery onto the hand-sewn flags before they '
          'were lit, Keys Weekly reported.',
          'Menta summed it up with the kind of line only Key West can say with a straight face: "It\'s the only time you\'ll ever see a flag burned in the Conch Republic."',
          "For the record, nobody should try this at home with their HOA's flag. This is a professional island operation.",
          '## Why they do it',
          'The tradition started in 2005, after the Keys endured five tropical systems in a single season, Keys Weekly reported. One of them, Hurricane Wilma, flooded 60% of Key West homes. After a '
          'year like that, you would set something on fire too.',
          '## The season that barely showed up',
          'This year, the flags never even got used. The 2026 Atlantic season produced 10 named storms and one hurricane, Isaias, which hit the Florida Panhandle in October, according to Keys '
          'Weekly. That is the fewest Atlantic hurricanes in a season since 1925. A typical season brings about 14 named storms and seven hurricanes. The Keys saw no hurricane or tropical storm all '
          'season.',
          'That does not mean the island stayed dry. Key West set daily rainfall records on June 5, Oct. 1 and Nov. 18, and Marathon got 7.14 inches in a single day about a week later, Keys Weekly '
          'reported.',
          '## What happens next',
          'Forecasters are not handing out umbrellas-optional passes just yet. National Weather Service meteorologist Chip Kasper said the El Niño pattern that held down hurricanes this year tends '
          'to bring a wet and stormy winter to Florida.',
          'The 2027 hurricane season starts June 1. Key West will need new flags. And, presumably, more rum.'],
 'sources': [('Keys Weekly', 'https://keysweekly.com/42/key-west-torches-hurricane-flags-to-mark-end-to-a-quiet-season/'),
             ('WSVN 7News', 'https://wsvn.com/news/local/florida/florida-keys-hurricane-season-ends/')],
 'source_name': 'Keys Weekly',
 'source_url': 'https://keysweekly.com/42/key-west-torches-hurricane-flags-to-mark-end-to-a-quiet-season/'},
{'slug': 'teen-angler-bread-balls-state-record-tilapia-sumter-county',
 'title': 'Teen Angler Lands an 11.86-Pound State Record Tilapia Using Bread Balls',
 'dek': 'He had been staking out the same pond for months. The fish finally took the bread.',
 'category': 'Wild Florida',
 'location': 'Sumter County (Richloam area)',
 'date': '2026-12-02',
 'emoji': '🐟',
 'color': '#0891b2',
 'image_prompt': 'Photorealistic, over-the-top golden-hour scene at a quiet Central Florida pond fringed with cypress and tall grass, a fictional proud teenage boy in a ball cap and fishing shirt '
                 'seen from behind and the side, face mostly turned away, hoisting an absolutely enormous gleaming blue-gray tilapia that looks almost cartoonishly huge with both arms, droplets of '
                 'water flying, a small bag of bread on the dock beside a simple spinning rod, a fictional dad in the background with arms raised in celebration, a wading heron watching in shock, '
                 'cinematic outdoor magazine look, invented fictional people only, no logos, no readable text',
 'quick': 'A 13-year-old Polk County angler caught an 11.86-pound blue/Nile tilapia on Nov. 21 at Eagle Scout Pond near the Florida Bass Conservation Center in Sumter County, using bread balls as '
          'bait. The FWC certified it as a new Florida state record, beating the previous 10.09-pound mark set in 2024 at Rodman Reservoir.',
 'body': ['Florida anglers spend thousands of dollars chasing records. Fancy rods. Fancy boats. Lures that look like tiny robots. A 13-year-old from Polk County just did it with bread.',
          'The Florida Fish and Wildlife Conservation Commission certified his 11.86-pound blue/Nile tilapia as a new state record, WFTV reported. It is the largest of its kind ever caught on rod '
          'and reel in Florida waters.',
          '## The pond',
          'The teen caught the fish on Nov. 21 while fishing with his father at Eagle Scout Pond, near the Florida Bass Conservation Center, also known as the Richloam Fish Hatchery, in Sumter '
          'County.',
          "This was not beginner's luck. He had been fishing that pond for months, convinced it was hiding a trophy-sized tilapia, according to WFTV. Most of us cannot commit to a gym membership for "
          'that long.',
          '## The bait',
          'His secret weapon: bread balls, cast into a school of fish. That is right. The new state record tilapia fell for roughly the same thing ducks get at the park.',
          'He told WFTV he "knew it was big," and he started to suspect a record the moment he lifted it out of the water. The fish measured 22.75 inches long.',
          '## Making it official',
          "He contacted FWC freshwater fisheries biologist Eric Johnson at the agency's Southwest Regional Office in Lakeland. To count as a state record, a fish has to be caught legally on hook and "
          'line by an angler with a valid license or exemption, an FWC biologist has to confirm the species, and an FWC employee has to verify the weight on a certified scale.',
          'It passed. The new record beats the old one by almost two pounds: a 10.09-pound tilapia caught on Nov. 18, 2024, at Rodman Reservoir in Putnam County.',
          '## Want a certificate of your own?',
          "The FWC's Big Catch program hands out certificates for 33 freshwater species that hit minimum size or weight marks, and details are at MyFWC.com. Our advice: bring bread. Apparently it "
          'works.'],
 'sources': [('WFTV', 'https://www.wftv.com/news/local/polk-county-angler-sets-florida-state-record-with-1186-pound-tilapia/LHN26RKAMVCQBFK2HRA6XUYA6M/'),
             ('WFLA', 'https://www.wfla.com/news/polk-county/13-year-old-polk-county-angler-lands-state-record-tilapia/'),
             ('WTSP 10 Tampa Bay', 'https://www.wtsp.com/article/news/local/polkcounty/polk-teen-record-florida-11-86-pound-tilapia/67-5a0c86c3-99b8-445f-b71b-6540e68f8ad0')],
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/polk-county-angler-sets-florida-state-record-with-1186-pound-tilapia/LHN26RKAMVCQBFK2HRA6XUYA6M/'},
{'slug': 'nevada-flamingo-peachy-snatched-las-vegas-hotel-probation-strip-ban',
 'title': 'Nevada Judge Bans Tourist From the Vegas Strip Over a Flamingo Named Peachy',
 'dek': 'He carried a live flamingo from a casino habitat to his hotel room. The sentence: probation, community service and no more Strip.',
 'state': 'Nevada',
 'category': 'Across America',
 'location': 'Las Vegas, Nevada',
 'date': '2026-12-02',
 'emoji': '🦩',
 'color': '#ec4899',
 'image_prompt': 'Photorealistic, over-the-top late-night scene in a garish Las Vegas hotel hallway with swirling patterned carpet and neon glow, a fictional sheepish tourist in a rumpled party '
                 'shirt seen from behind tiptoeing toward a room door while cradling a startled bright pink flamingo whose long neck and legs flop everywhere, feathers drifting, a fictional hotel '
                 'security guard rounding the corner with a flashlight and a look of total disbelief, cinematic surveillance-still look, invented fictional people only, no logos, no readable text, '
                 'no injuries shown',
 'quick': 'A Nevada judge on Dec. 1 sentenced a Canadian tourist to probation, 200 hours of community service, restitution and a two-year ban from the Las Vegas Strip for taking Peachy, a Chilean '
          'flamingo, from the Flamingo Las Vegas habitat to his hotel room in March. A jury convicted him in October on one felony and one misdemeanor animal cruelty count. Peachy has recovered.',
 'body': ['Florida has its share of flamingo moments. Usually they involve plastic lawn ornaments. In Nevada, one tourist went for the real thing.',
          'On Tuesday, Dec. 1, a judge in Las Vegas sentenced the man who took a live flamingo named Peachy from a casino habitat to probation, community service and a two-year ban from the Las '
          'Vegas Strip, the Associated Press and FOX5 Las Vegas reported.',
          '## The night in question',
          'On March 3, police say, the Canadian tourist took Peachy, a Chilean flamingo, from the wildlife habitat at the Flamingo Las Vegas Hotel and Casino and carried her up to his hotel room. '
          'Yes, the flamingo was taken from the Flamingo. Somewhere, a pun committee is still celebrating.',
          'He testified at trial that he did it as a drunken joke and denied meaning to hurt the bird. His defense attorney described it as drunken foolishness with no intent to harm. Prosecutors '
          'said he hurt and frightened her.',
          '## The verdict',
          'In October, a jury found him guilty of one felony and one misdemeanor count of animal cruelty involving Peachy, FOX5 reported. Prosecutors had already trimmed the case from four felony '
          'counts to two, and at sentencing they asked for the maximum: 48 months in prison.',
          '## The sentence',
          'Judge Jacqueline Bluth said no to prison. She ordered up to two years of probation, 200 hours of community service, a restitution payment, a mental health evaluation and a two-year ban '
          'from the Strip, according to the AP and FOX5. She released him from house arrest and let him return home to Canada. His next hearing is June 1, 2027, and he can appear remotely.',
          'Bluth called the video disturbing but said she did not believe he meant to hurt Peachy. She noted he had already faced death threats and that his children had to change schools, telling '
          'him, "Those are more punishments than I could ever give you."',
          'In court, he apologized and said he knew what he did was wrong.',
          '## How is Peachy?',
          "The good news: Peachy has recovered and is reportedly doing well, FOX5 reported. Prosecutors noted Nevada's Reba's Law did not apply because she survived.",
          'The lesson, which applies equally in Las Vegas and Florida: wildlife exhibits are for looking. If you want a pink bird in your hotel room, the gift shop sells plush ones, and they never '
          'need a lawyer.'],
 'sources': [('ABC News / Associated Press', 'https://abcnews.com/US/wireStory/judge-sentences-canadian-man-probation-snatching-flamingo-named-138578392'),
             ('FOX5 Las Vegas', 'https://www.fox5vegas.com/2026/12/01/today-man-convicted-las-vegas-flamingo-theft-case-set-be-sentenced/'),
             ('The Spokesman-Review', 'https://www.spokesman.com/stories/2026/dec/01/judge-orders-probation-for-man-found-guilty-of-cru/')],
 'source_name': 'ABC News / Associated Press',
 'source_url': 'https://abcnews.com/US/wireStory/judge-sentences-canadian-man-probation-snatching-flamingo-named-138578392'},
{'slug': 'illinois-man-trapped-chicago-first-self-cleaning-public-toilet-debut-day',
 'title': "Illinois Man Gets Trapped in Chicago's New $315,000 Self-Cleaning Toilet on Day One",
 'dek': 'The door opens itself after 15 minutes. He reportedly tried kicking it instead, and the robot bathroom went into lockdown.',
 'state': 'Illinois',
 'category': 'Across America',
 'location': 'Chicago, Illinois',
 'date': '2026-12-02',
 'emoji': '🚽',
 'color': '#0f766e',
 'image_prompt': 'Photorealistic, over-the-top city street scene on a busy Chicago corner near an elevated train station on a gray November afternoon: a sleek, futuristic standalone public restroom '
                 'kiosk with a glossy curved metal shell and a sealed automatic sliding door, faint blue lights blinking, two fictional firefighters in turnout gear standing in front of it looking '
                 'puzzled while one reaches for a small panel, a curious crowd of fictional pedestrians holding coffee cups and phones gathered on the sidewalk, wind blowing leaves, news-photo look, '
                 'invented fictional people only, no logos, no readable text',
 'quick': "Chicago's first self-cleaning public toilet debuted in mid-November in Wicker Park. On Wednesday, Nov. 12, around 3 p.m., a man got stuck inside after he kicked and tried to force the "
          'door, which put the unit into a safety lockdown, according to the operator, JCDecaux. He was let out unhurt. The toilet cost about $315,000 in ward funds.',
 'body': ['Florida would like everyone to know that, for once, the bathroom incident did not happen here.',
          'Chicago spent about $315,000 in ward funds on its first automated, self-cleaning public toilet, according to the Chicago Sun-Times and the Jefferson City News Tribune. It held a First '
          'Flush ribbon-cutting ceremony on Nov. 11, FOX 32 reported. Less than a day later, the toilet had its first hostage.',
          '## The machine',
          'The standalone restroom sits in Wicker Park, near the CTA Blue Line Division station where Milwaukee, Ashland and Division meet. It is free, touchless, accessible, and it washes and '
          'disinfects itself after every use, FOX 32 reported.',
          'It also has rules. Visits are capped at 15 minutes, an announcement warns you as time runs low, and when time is up, the door pops open on its own. Inside, there are two buttons to open '
          'the door, plus audio prompts.',
          '## The incident',
          'Around 3 p.m. on Wednesday, Nov. 12, a man used the restroom and then, instead of pressing a button, kicked the door and tried to force it open, according to JCDecaux spokesperson Paul '
          'Stewart. That damaged the unit and sent it into a safety lockdown and reset. Once that happens, the door cannot be opened from inside, even with the buttons, until someone outside opens '
          'it.',
          'Firefighters from a nearby firehouse came over and flipped the release switch, the Sun-Times reported, and the man walked out. He was not hurt. The fire department was told he was '
          'agitated, which, honestly, fair.',
          'Stewart said the unit "worked the way it was designed to," compared the situation to getting stuck in an elevator, and said the man simply did not see the button.',
          '## Growing pains',
          'Ald. Daniel La Spata, who paid for the toilet, took it in stride. He said any new technology is bound to have a learning curve and growing pains, and that he was glad the person was safe '
          'and chose to use the facility.',
          'There is a lesson in here for all of America, and especially for Florida, where we have plenty of gas station bathrooms that open with a key attached to a hubcap. When a bathroom is '
          'smarter than you, read the buttons. Do not fight the robot. The robot always wins.'],
 'sources': [('Chicago Sun-Times', 'https://chicago.suntimes.com/news/2026/11/12/man-temporarily-trapped-in-citys-new-self-cleaning-bathroom-in-west-town'),
             ('Jefferson City News Tribune', 'https://www.newstribune.com/news/2026/nov/15/after-launch-of-chicagos-first-self-cleaning/'),
             ('FOX 32 Chicago', 'https://www.fox32chicago.com/news/chicago-self-cleaning-public-toilet')],
 'source_name': 'Chicago Sun-Times',
 'source_url': 'https://chicago.suntimes.com/news/2026/11/12/man-temporarily-trapped-in-citys-new-self-cleaning-bathroom-in-west-town'},
{'slug': 'hialeah-woman-accused-hot-gluing-cash-to-goat-traffic',
 'title': 'Florida Woman Accused of Hot-Gluing Cash to a Goat and Turning It Loose in Hialeah Traffic',
 'dek': 'Witnesses say she called it a "cursed goat" on Instagram. Police say the only thing truly cursed here was the plan.',
 'category': 'Florida Woman',
 'location': 'Hialeah, Miami-Dade County',
 'date': '2026-12-01',
 'emoji': '🐐',
 'color': '#65a30d',
 'image_prompt': 'Photorealistic, over-the-top dramatic dusk scene at a busy South Florida shopping-center intersection with palm trees, glowing store signs blurred into unreadable color and '
                 'rush-hour headlights streaking past: a small white goat standing alert on a grassy median with a few green paper bills stuck to its fur, a frayed rope trailing from its neck, two '
                 'fictional Hialeah police officers in the foreground kneeling and reaching out gently to coax it to safety, humid orange-and-purple sky, cinematic news-photo look, invented '
                 'fictional people only, no logos, no readable text, no gore',
 'quick': 'Hialeah police say a 34-year-old Miami woman used a hot glue gun to stick cash to a young goat, tied a rope around its neck and released it into heavy traffic near Westland Mall around '
          'Oct. 30. The goat was struck by a pickup and killed. She was arrested Nov. 20 on a felony charge of aggravated animal cruelty and has since been released on $10,000 bond; she says she is '
          'innocent.',
 'body': ['There are a lot of ways to show off money in Miami. Gold chains. Yachts. A Lamborghini idling outside a café that sells $9 cafecitos. According to Hialeah police, one woman went with '
          'something nobody has tried before: a goat.',
          'Police say she hot-glued U.S. currency to a young goat, tied a rope around its neck and turned it loose in heavy traffic near Westland Mall. It did not end well for the goat, and on Nov. '
          '20 it did not end well for her either.',
          '## The video',
          'Footage of a goat wandering through Hialeah traffic with dollar bills stuck to its fur started spreading on Oct. 30, NBC 6 reported, picked up by accounts that track the stranger side of '
          'South Florida life.',
          'According to the arrest warrant described by WPLG Local 10, witnesses told police the woman had posted Instagram stories showing her using a glue gun on the goat in a backyard, then '
          'releasing it near the shopping center. Witnesses said she was laughing and called it a "cursed goat." Those posts, and later the account, were reportedly deleted once the videos went '
          'viral.',
          'For the record: there is no Florida tradition, folk custom or HOA bylaw that calls for gluing cash to livestock. We checked the vibe. The vibe is no.',
          '## What happened to the goat',
          'A witness told police a white pickup truck struck and killed the goat on Oct. 31, and surveillance video from a nearby business backed that up, according to NBC 6. Officers found the '
          'animal the next morning near a Palmetto Expressway on-ramp, still covered in money with the rope around its neck.',
          'Investigators said the collision was unavoidable and the driver will not be charged, WSVN reported. Police have not linked the driver to the woman.',
          'Hialeah police also noted that plenty of people filmed the goat, but nobody called 911. A loose animal in traffic is a call to police or animal control, not just content.',
          '## The arrest',
          'Hialeah police arrested the 34-year-old Miami woman on Nov. 20 and charged her with one felony count of aggravated animal cruelty resulting in death. Police thanked the FBI, ICE, the '
          'Miami-Dade Sheriff\'s Office and the Miami-Dade State Attorney\'s Office for their help, and said in a statement that they "were never going to let this slide."',
          'She was released on $10,000 bond. When a Univision reporter caught up with her, she declined to talk at length, denied doing anything wrong and said police would have to prove it, '
          'according to CubaHeadlines.',
          'Police have not said why anyone would decorate a goat with cash. Investigators were seeking records from the deleted Instagram account.',
          '## What the charge means',
          'Under Florida law, aggravated animal cruelty is a third-degree felony, punishable by up to five years in prison and a $10,000 fine. The case now moves through the Miami-Dade courts, and '
          'Hialeah police describe the investigation as open and active.',
          'Like anyone accused of a crime, she is presumed innocent until proven guilty. As for the rest of us, a public service announcement: if you see a goat wearing money in rush-hour traffic, '
          'put the phone down for a second and call it in. Nobody wins in that kind of economy.'],
 'sources': [('NBC 6 South Florida', 'https://www.nbcmiami.com/news/local/hialeah-arrest-death-goat-viral-video/3891080/'),
             ('WPLG Local 10', 'https://www.local10.com/news/local/2026/11/20/woman-hot-glued-cash-to-goat-before-releasing-it-into-hialeah-traffic-causing-its-death-cops-say/'),
             ('SFL Media', 'https://sfl.media/miami-woman-arrested-after-allegedly-hot-gluing-cash-to-baby-goat-and-releasing-it-into-traffic-where-it-was-killed/'),
             ('CubaHeadlines', 'https://www.cubaheadlines.com/articles/346370')],
 'source_name': 'NBC 6 South Florida',
 'source_url': 'https://www.nbcmiami.com/news/local/hialeah-arrest-death-goat-viral-video/3891080/'},
{'slug': 'maryland-woman-yells-at-power-crews-throws-lunchbox-rogue-and-vagabond',
 'title': "Maryland Woman Allegedly Screams at the Crew Fixing Her Power, Throws a Lineman's Lunchbox, Gets Charged as a 'Rogue and Vagabond'",
 'dek': "Three days without electricity after a Thanksgiving nor'easter. Police say her solution was to make the repair take longer.",
 'state': 'Maryland',
 'category': 'Across America',
 'location': 'Arnold, Maryland',
 'date': '2026-12-01',
 'emoji': '⚡',
 'color': '#2563eb',
 'image_prompt': 'Photorealistic, over-the-top suburban Maryland street scene the afternoon after a storm, downed tree limbs and leaves everywhere, a bucket truck raised high with a fictional '
                 'lineworker in a hard hat frozen mid-repair at the top of a utility pole, below him a fictional barefoot woman in her sixties in a bathrobe mid-rant with arms flung wide, a metal '
                 'lunchbox flying through the air with a sandwich and an apple tumbling out in slow motion, two other fictional crew members in hi-vis vests staring in disbelief, gray '
                 "post-nor'easter sky, viral phone-video snapshot look, invented fictional people only, no logos, no readable text",
 'quick': 'Anne Arundel County police say a 62-year-old woman repeatedly yelled at a utility crew restoring power on Skyway Drive in Arnold on Nov. 29, climbed into a work vehicle and threw a '
          'lunchbox. She was arrested after police say she resisted, and charged with disorderly conduct, resisting arrest and "rogue and vagabond." Her power had been out since a Thanksgiving '
          "nor'easter.",
 'body': ['Everyone has a breaking point. For one Maryland woman, police say it arrived on day three without electricity, and the people who paid for it were the exact people standing on a pole '
          'trying to turn her lights back on.',
          "Anne Arundel County police say the 62-year-old yelled in the faces of a utility crew, climbed into one of their work vehicles and chucked a lineman's lunchbox. The internet promptly named "
          'her "Powerline Patty." Prosecutors went with something more old-fashioned.',
          '## The storm',
          "A powerful nor'easter hit Maryland on Thanksgiving, knocking down trees and power lines and leaving tens of thousands of families in the dark, Patch reported. Crews from HTK, an "
          'Ohio-based utility contractor, were working the 1100 block of Skyway Drive in Arnold when things got loud.',
          'In the video that went viral on Facebook, the woman complains she had been without power since 8:30 p.m. on Nov. 26 and mocks the person filming, CBS Baltimore reported. Other outlets '
          "reported she also took shots at the crew members' education, which is a bold move to make toward the only people in the neighborhood who know how to fix the problem.",
          '## The lunchbox incident',
          'Police were called around 2:30 p.m. on Sunday, Nov. 29, for a person yelling in the faces of utility workers. Crew members told officers she repeatedly confronted them, got into a work '
          'vehicle and removed and threw a lunchbox.',
          'Witnesses, police said, confirmed she was "causing a scene and hindering crews from completing repair work." In other words, the plan to get the power back faster involved stopping the '
          'people getting the power back. Florida has seen a lot of hurricane-season meltdowns, and even we would call this one a strategic error.',
          '## The arrest',
          'Officers found her in a front yard. Police say she refused to follow instructions and physically resisted before being taken into custody. She was charged with disorderly conduct, '
          'resisting and interfering with an arrest, and "rogue and vagabond," a Maryland charge that sounds like it was written for a pirate, according to Patch.',
          'She was released on her own recognizance, and a trial hearing is set for Jan. 28, 2027. HTK said it was proud of its crews for staying professional.',
          '## What happens next',
          'Like anyone accused of a crime, she is presumed innocent until proven guilty. And to linemen everywhere working storm duty over a holiday weekend: we hope the next lunchbox you open stays '
          'in your hands, and that the sandwich survived.'],
 'sources': [('CBS Baltimore', 'https://www.cbsnews.com/baltimore/news/annapolis-maryland-woman-arrested-viral-utility-crews-lineman/'),
             ('Patch', 'https://patch.com/maryland/annapolis/annapolis-woman-facing-charges-after-yelling-utility-workers-throwing-lunch-box'),
             ('International Business Times', 'https://www.ibtimes.co.uk/maryland-woman-arrested-confronting-storm-recovery-linemen-1835883')],
 'source_name': 'CBS Baltimore',
 'source_url': 'https://www.cbsnews.com/baltimore/news/annapolis-maryland-woman-arrested-viral-utility-crews-lineman/'},
    {'slug': 'stuart-ups-worker-accused-stealing-46000-pokemon-cards',
     'title': 'Florida Man Allegedly Swipes $46,000 in Pokémon Cards at UPS, Sells Some to the Dealer the Buyer Was Already Calling',
     'dek': 'A labeling error parked the shipment at a Stuart UPS facility. The sheriff says he tried to catch them all and got caught instead.',
     'category': 'Florida Man',
     'location': 'Stuart, Martin County',
     'date': '2026-12-01',
     'emoji': '🃏',
     'color': '#ca8a04',
     'image_prompt': 'Photorealistic, over-the-top scene inside a cavernous Florida package warehouse at night: a fictional middle-aged man in a plain brown work uniform tiptoeing away from a conveyor '
                     'belt with an enormous, teetering armful of shiny sealed trading-card packs and collector boxes glowing like treasure, a single box with a torn shipping label left behind on the '
                     "belt, two fictional sheriff's detectives silhouetted in the open loading-bay door with flashlights, palm trees and a humid purple Florida sky outside, dramatic heist-movie "
                     'lighting, news-photo look, invented fictional people only, no logos, no cartoon characters, no readable text',
     'quick': "The Martin County Sheriff's Office says a 40-year-old Stuart UPS employee stole 52 packs of Pokémon cards, valued at roughly $46,000 to $48,000, after a labeling error left the shipment "
              'sitting at the Stuart facility. Detectives say he sold some to a local dealer, who unknowingly offered them to the very collector hunting for his missing order. He was arrested Nov. 27 on '
              'felony grand theft and dealing in stolen property, and the remaining cards were found at his home.',
     'body': ["Every Pokémon fan knows the motto: gotta catch 'em all. Martin County detectives say one UPS worker in Stuart took that a little too literally, and it turns out the deputies were the ones "
              'holding the Poké Ball.',
              "According to the Martin County Sheriff's Office, a 40-year-old UPS employee walked off with an entire shipment of collectible Pokémon cards worth about $46,000. The scheme unraveled "
              'thanks to a very small world: the dealer he sold them to was already talking to the man who had ordered them.',
              '## The missing order',
              'Per the arrest affidavit described by TCPalm, a collector had ordered 52 packages of cards, due for delivery Nov. 25 to The UPS Store on SW Martin Downs Boulevard in Palm City. Three of '
              'them were "Legendary Collection" items valued at $8,000 each. The rest were valued between $220 and $900 apiece.',
              'Then a labeling error sent the shipment back to the UPS facility on SE Miami Avenue in Stuart, where it sat. Detectives say the 40-year-old was the only employee with access to it while '
              'it was being processed.',
              'For the record, that is the trading-card equivalent of leaving a pallet of Publix subs unattended at a tailgate.',
              "## The world's smallest card market",
              'The collector went to UPS locations in Palm City and Stuart trying to track down his order, the sheriff said. Meanwhile, according to investigators, the employee had taken all 52 packs '
              'and sold some of them to a local card dealer.',
              "The dealer had no idea the cards were stolen, the sheriff's office said. He did, however, know a customer was hunting for exactly those cards, so he offered to sell some to him. The "
              'collector found it more than a little suspicious that a local shop suddenly had his missing order in stock.',
              "The dealer cooperated with detectives, and investigators found the rest of the packs at the employee's home. Sheriff John Budensiek told TCPalm the man expressed remorse and helped "
              'retrieve the items.',
              'Budensiek summed it up the only way a Florida sheriff could: "He was going to catch them all but got himself caught."',
              '## The charges',
              'The employee was arrested Nov. 27 and charged with felony grand theft and dealing in stolen property, and he was booked into the Martin County Jail on a $40,000 bond. In Florida, grand '
              'theft of property worth $20,000 to $100,000 is a second-degree felony, as is dealing in stolen property; each can carry up to 15 years in prison.',
              'Reports differ slightly on the total, with the sheriff and TCPalm citing $46,000 and other outlets reporting $48,000. Either way, that is a lot of cardboard. Pokémon cards have become '
              'serious money over the last few years, with sealed packs and rare cards trading like tiny, shiny stocks, and package thefts tied to the hobby have been popping up around the country.',
              '## What happens next',
              'The case now moves through the Martin County courts. Like anyone accused of a crime, the employee is presumed innocent until proven guilty. As for the collector, his cards are back, and '
              'he has learned a lesson every Floridian eventually learns: sometimes the fastest delivery is the one the sheriff makes.'],
     'sources': [('TCPalm (via Yahoo News)', 'https://yahoo.com/news/articles/florida-man-accused-pokemon-card-182532831.html'),
                 ('News4JAX', 'https://www.news4jax.com/news/local/2026/11/30/ups-employee-arrested-after-nearly-50k-in-pokemon-cards-stolen-from-florida-facility/'),
                 ('FOX 13 (via FOX6)', 'https://www.fox6now.com/news/ups-employee-accused-stealing-pokemon-cards-florida')]},
    {'slug': 'bradenton-pig-low-speed-pursuit-pony-loose-thanksgiving',
     'title': "Bradenton's Holiday Barnyard Breakout: A Pig Leads Police on a 'Low-Speed Pursuit' Days After a Pony Goes Missing",
     'dek': "Police said the pig showed no intention of complying. The pony, meanwhile, is living it up on a sheriff's farm while deputies look for his owner.",
     'category': 'Wild Florida',
     'location': 'Bradenton, Manatee County',
     'date': '2026-12-01',
     'emoji': '🐖',
     'color': '#db2777',
     'image_prompt': 'Photorealistic, over-the-top Monday-morning scene on a quiet Bradenton, Florida residential street lined with palms and chain-link fences: a determined pink-and-black pig trotting '
                     'down the middle of the road with its snout in the air, followed at a crawl by a police patrol car with its lights on and two fictional officers walking behind it with arms '
                     "outstretched like they're herding, a brown-and-white pony watching from behind a fence in the background, golden morning light, comic action-movie energy, news-photo look, invented "
                     'fictional people only, no logos, no readable text',
     'quick': 'Bradenton police say a pig crossed property lines and led officers on what they called a "low-speed pursuit" on Monday morning, Nov. 30. Days earlier, on Thanksgiving, Manatee County '
              "deputies found a brown-and-white pony loose in Bradenton's Elwood Park area. The pony is being cared for at the sheriff's office LIFE Program farm while deputies look for his owner.",
     'body': ['Some cities get a Thanksgiving parade. Bradenton got a livestock jailbreak in two acts.',
              'First, a pony went wandering on Thanksgiving Day. Then, on Monday morning, a pig decided property lines were more of a suggestion and led Bradenton police on what officers described as a '
              '"low-speed pursuit." As far as we know, no one was ever in serious danger of being outrun.',
              '## Act one: the pony',
              "Manatee County deputies found a brown-and-white gelding loose in the Elwood Park area of Bradenton on Thanksgiving, Nov. 26, WWSB reported. Deputies took him to the sheriff's office LIFE "
              'Program farm, where he is being cared for while they try to find out who he belongs to.',
              "The reports don't say how he got loose, how long he was out, or what his name is, Parade noted. Which means somewhere in Manatee County, a pony spent Thanksgiving doing exactly what the "
              'rest of us wanted to do: skip the small talk and leave.',
              "If he's yours, the sheriff's office asks you to call 941-747-3011, extension 2260, or contact Sgt. Robert Hendrickson.",
              '## Act two: the pig',
              'On Monday morning, Nov. 30, the Bradenton Police Department said a pig "crossed property lines and led officers on a \'low-speed pursuit,\'" according to WWSB. The department described '
              'the whole thing in a social media post, and it clearly had fun writing it.',
              'Police described the suspect as a pig "with no regard for property lines," and said it had absolutely no intention of complying with officers. The post also worked in the phrase "ham on '
              'the lam," which we would have stolen if they hadn\'t gotten there first.',
              'A low-speed pursuit, for those keeping score, is the opposite of the 130-mph Corvette chases that usually make the news around here. Picture a patrol car idling behind a pig while it '
              'inspects a hedge. Picture the paperwork. Picture the officer trying to explain to the sergeant why the suspect would not respond to verbal commands.',
              '## Two different agencies, one very busy week',
              "The two cases were handled by different agencies: the pony by the Manatee County Sheriff's Office, the pig by Bradenton police. Neither animal faces charges, and neither owner has been "
              'named publicly.',
              'Florida, of course, has a long tradition of animals making a break for it, from runaway sheep herded by Bradenton officers earlier this fall to goats loitering on busy roads. Manatee '
              'County is apparently going for a full barnyard set.',
              '## What happens next',
              "Deputies are still looking for the pony's owner. The pig's whereabouts after the pursuit weren't detailed. Our advice to both: the holidays are almost over, and someone at home misses "
              'you. Probably.'],
     'sources': [('ABC7 WWSB', 'https://www.mysuncoast.com/2026/11/30/bradenton-police-say-pig-led-officers-low-speed-pursuit/'),
                 ('ABC7 WWSB', 'https://www.mysuncoast.com/2026/11/30/deputies-seek-owner-pony-found-loose-bradenton/'),
                 ('Parade (via Yahoo News)', 'https://www.yahoo.com/news/articles/florida-pony-found-loose-thanksgiving-220820268.html')]},
    {'slug': 'hawaii-judge-tosses-felony-case-over-758-in-peanut-butter-cups',
     'title': 'Hawaii Man Faced Up to Five Years in Prison Over $7.58 in Peanut Butter Cups. A Judge Tossed the Case.',
     'dek': 'Police found him and the wrappers across the street at Kapiolani Park. The candy did not survive the investigation.',
     'state': 'Hawaii',
     'category': 'Across America',
     'location': 'Honolulu, Hawaii',
     'date': '2026-12-01',
     'emoji': '🍫',
     'color': '#ea580c',
     'image_prompt': 'Photorealistic, over-the-top scene in a sunny Waikiki park with tall palm trees and Diamond Head in the distance: a fictional man in a faded aloha shirt sitting on a park bench '
                     'holding a few crumpled orange candy wrappers with no logos or text, looking up in surprise as two fictional Honolulu police officers approach holding a clipboard, and an enormous, '
                     'comically oversized courtroom gavel looming in the bright blue sky above like a thundercloud, vivid tropical color, cinematic news-photo look, invented fictional people only, no '
                     'logos, no brand names, no readable text',
     'quick': "A Honolulu judge has dismissed, with prejudice, a felony case against a man accused of taking three packets of Reese's Peanut Butter Cups from a Waikiki convenience store in January 2025, "
              'Hawaii News Now reported. Because of prior theft convictions, he had been charged with habitual property crime and faced up to five years in prison. The judge put the value of the candy '
              'at $7.58.',
     'body': ['Florida has given the world candy-theft arrests, a sword fight over coffee sugar and a 911 call about a Jell-O shot. Hawaii would like everyone to know it, too, can turn a sweet tooth '
              "into a courtroom drama. The difference: Hawaii's ended with a judge saying, essentially, enough.",
              "A Honolulu judge has thrown out a felony case against a man accused of taking three packets of Reese's Peanut Butter Cups from a Waikiki convenience store, Hawaii News Now reported. The "
              'candy, per the judge, was worth $7.58.',
              '## The great Waikiki candy caper',
              'According to the filing described by HNN, the case started in January 2025, when a store manager reported that a man took three packets of peanut butter cups. When he was told to put them '
              'by the register, the manager said, he handed one back and walked out with the other two.',
              'Police later found him across the street at Kapiolani Park. They also found the wrappers. The evidence, it is safe to say, had already been eaten.',
              '## Why candy became a felony',
              'Normally, a few dollars of chocolate is petty theft. But the man had prior theft convictions, HNN reported, so prosecutors charged him with habitual property crime, a felony. In 2023 he '
              'had been found guilty of that same charge over a jacket taken from a Waikiki ABC Store and received probation. Earlier petty theft cases involved Vietnamese food and merchandise from a '
              '7-Eleven.',
              'If convicted this time, he faced up to five years in prison. For two peanut butter cups. That is roughly two and a half years per cup.',
              '## The judge weighs in',
              'The man pleaded not guilty. His attorney, Benjamin Lowenthal, asked the court to dismiss the case and to strike a sentencing enhancement. On Monday, Judge Paul Wong dismissed the case '
              'with prejudice, which means it cannot be refiled over the same alleged conduct.',
              'Lowenthal told HNN that "prison for candy is not the solution," adding that the Legislature has found it costs $307 a day to incarcerate a person. Run the math and a five-year sentence '
              'would cost taxpayers a lot more than $7.58.',
              '## The takeaway',
              'The case is over, and the man was not convicted of anything in this one, so in the eyes of the law he remains innocent of the candy charge. Florida, take notes: sometimes the most '
              'sensible ending to a weird crime story is a judge with a calculator.'],
     'sources': [('Hawaii News Now', 'https://www.hawaiinewsnow.com/2026/12/01/judge-dismisses-hawaii-felony-case-involving-peanut-butter-cups/')]},
    {'slug': 'texas-bar-owner-accused-punching-bartender-after-hurricane-shot',
     'title': "Texas Bar Owner Allegedly Orders a 'Hurricane Shot,' Gets the Slap He Paid For, Then Punches the Bartender",
     'dek': "The novelty shot comes with a splash of water and a slap to the face. Police say he agreed to the slap, and then didn't take it well.",
     'state': 'Texas',
     'category': 'Across America',
     'location': 'College Station, Texas',
     'date': '2026-12-01',
     'emoji': '🌀',
     'color': '#0369a1',
     'image_prompt': 'Photorealistic, over-the-top late-night scene inside a dim, jungle-themed college-town nightclub packed with fake palm fronds, vines and green neon: a fictional young bartender '
                     'perched on the bar mid-motion tossing a glass of water that sprays dramatically through the air toward a fictional startled young man in a button-down shirt, droplets frozen in the '
                     'neon light, a row of shot glasses on the bar, a crowd of fictional patrons gasping in the background, cinematic freeze-frame lighting, news-photo look, invented fictional people '
                     'only, no logos, no readable text',
     'quick': 'College Station police say the 29-year-old owner of a Northgate nightclub ordered a "hurricane shot" at his own bar around 1:25 a.m. Saturday, Nov. 28. The novelty shot includes the '
              "bartender throwing water in the customer's face and slapping them; police say he agreed to the slap, then punched her in the face. He was charged with assault causing bodily injury and "
              'released on a $5,000 bond.',
     'body': ['There are drinks with umbrellas. There are drinks that come on fire. And then there is the "hurricane shot," a novelty order that, per police, comes with a splash of water to the face and '
              'a slap from your bartender. It is the only cocktail where the garnish is regret.',
              "In College Station, Texas, police say one customer took his hurricane shot and then made it a whole lot worse. That customer, according to KBTX and the Houston Chronicle, was the bar's "
              'owner.',
              '## How the shot is supposed to go',
              'According to police documents described by KBTX, the hurricane shot is a "slap shot": the bartender throws water in the customer\'s face and slaps them. That is the product. That is what '
              'you are ordering. It is printed, presumably, somewhere near the menu.',
              'Around 1:25 a.m. on Saturday, Nov. 28, the 29-year-old owner of a jungle-themed nightclub in the Northgate district near Texas A&M ordered one, police said. The bartender told police she '
              'asked if he was okay with the slap, and he agreed.',
              '## How it actually went',
              "A 22-second surveillance video shared with KBTX shows the bartender sitting on the bar, tossing water on him and slapping him. About six seconds later, according to the station's "
              'description of the video, he balls up his right hand and punches her in the face.',
              'A witness pulled him away before staff stepped in, police said. Officers later saw redness on the bartender\'s left cheek. Police wrote that his presence posed a "continuing threat of '
              'violence" if he stayed at the bar.',
              'So, to recap: a man ordered a slap, at his own bar, from his own employee, said yes to the slap, received the slap, and then, police say, punched back. That is the bar-owner version of '
              'ordering the ghost pepper wings and suing the kitchen.',
              '## The charge',
              'He was charged with assault causing bodily injury, a Class A misdemeanor in Texas that can carry up to a year in jail and a $4,000 fine, the Chronicle reported. He was released from the '
              'Brazos County Jail on Saturday on a $5,000 bond.',
              '## And then there was a fire',
              'Because one weird weekend was not enough, College Station firefighters were called to a fire in a utility room at the same bar around 4 a.m. Sunday, KBTX reported. Sprinklers controlled '
              'it before firefighters arrived, and investigators believe an overheated ventilation fan started it. The bar posted that it plans to reopen Thursday.',
              '## What happens next',
              'The case heads through the Brazos County courts, and he is presumed innocent until proven guilty. The lesson is universal, from Northgate to Panama City Beach: if you order the slap, take '
              'the slap.'],
     'sources': [('KBTX', 'https://www.kbtx.com/2026/11/28/northgate-bar-owner-arrested-after-hurricane-shot-goes-wrong/'),
                 ('KBTX', 'https://kbtx.com/2026/11/30/college-station-firefighters-respond-fire-inside-bar-same-weekend-owner-is-arrested-assault'),
                 ('Houston Chronicle (via Yahoo News)', 'https://www.yahoo.com/news/articles/texas-m-area-bar-owner-192910238.html')]},
    {'slug': 'palm-harbor-homeowner-fires-shotgun-near-lake-tarpon-duck-hunters',
     'title': 'Florida Man Allegedly Fires a Shotgun Toward Duck Hunters to Show Them How Annoying Gunshots Are',
     'dek': 'He told deputies the shotgun was out for a rat in his trash can. The hunters say the round landed 20 yards away.',
     'category': 'Florida Man',
     'location': 'Palm Harbor, Pinellas County',
     'date': '2026-11-30',
     'emoji': '🦆',
     'color': '#0f766e',
     'image_prompt': 'Photorealistic, over-the-top Thanksgiving-morning scene on a wide, glassy Florida lake ringed with cypress trees and waterfront homes: in the foreground a fictional middle-aged man '
                     'in a faded fishing shirt and flip-flops stands on a concrete seawall holding a shotgun pointed up at the sky, an overturned trash can and a startled rat scurrying behind him, while '
                     'out on the water three fictional duck hunters in full camouflage crouch in a small camo boat staring back in total disbelief, a splash rising from the water off to their side, a '
                     'flock of ducks exploding into the air, golden early light and mist, cinematic news-photo look, invented fictional people only, no logos, no readable text',
     'quick': "The Pinellas County Sheriff's Office says a 57-year-old Palm Harbor man walked to the seawall behind his Lake Tarpon home on Thanksgiving and fired one shotgun round while three duck "
              'hunters were out on the lake. The hunters told deputies the round landed about 20 yards to their left; he told deputies he fired into the water to show them how annoying all the gunshots '
              'were. He was charged with aggravated assault with a deadly weapon.',
     'body': ['There are many ways to tell your neighbors that their noise is bothering you. A polite note. A tense conversation over the fence. An anonymous complaint to the HOA. Deputies say one Palm '
              'Harbor homeowner skipped all of those and went with a shotgun.',
              "According to the Pinellas County Sheriff's Office, a 57-year-old man fired a single round from the seawall behind his Lake Tarpon home on Thanksgiving while three duck hunters were out on "
              'the water. His stated goal, per the arrest report, was a lesson in irony.',
              '## The setup',
              'The homeowner told deputies he had been cleaning his shotgun to deal with a rat trapped in his trash can, WFLA reported. That is, admittedly, a very Florida way to spend Thanksgiving '
              'morning. Most of us are basting a turkey. He was preparing for battle with a garbage-can rodent.',
              'Then, according to the report, he walked to the seawall on his property and fired one round. The rat, for the record, was not on the lake.',
              '## Two versions of one shot',
              'The three duck hunters told deputies the shotgun was pointed up at about a 45-degree angle and that the round landed roughly 20 yards to their left. They said they believed he fired near '
              'them on purpose.',
              'The homeowner told a different story. He said he shot into the water and explained that he did it to "let them know how annoying it was to have a lot of gunshots," according to the arrest '
              'report. He added that he was not shooting at them.',
              'So, to recap the logic: the gunshots were too loud, so he made one more. It is the noise-complaint equivalent of honking at someone for honking.',
              'Deputies were not persuaded. The arrest report says he knowingly fired the gun in a negligent and aggressive manner to prove a point. Nobody was hurt.',
              '## The charge',
              'He was charged with aggravated assault with a deadly weapon. In Florida, that is a third-degree felony, which can carry up to five years in prison and a fine of up to $5,000.',
              'Lake Tarpon is the biggest lake in Pinellas County, a stretch of water usually associated with bass boats, sunset paddles and the occasional gator sunning itself on the bank. Holiday '
              'standoffs are not part of the brochure.',
              '## What happens next',
              'The case now heads into the Pinellas County court system. Like anyone charged with a crime, he is presumed innocent until proven guilty. As for the rat in the trash can, the reports are '
              'silent on its fate. It may be the only one who had a quiet Thanksgiving.'],
     'sources': [('WFLA (via Yahoo News)', 'https://www.yahoo.com/news/articles/lake-tarpon-homeowner-fires-shot-155625131.html'),
                 ('WFLA', 'https://www.wfla.com/news/pinellas-county/lake-tarpon-homeowner-fires-shot-at-duck-hunters-to-let-them-know-how-annoying-the-noise-is-pcso/')]},
    {'slug': 'virginia-man-claims-to-be-gta-vi-jason-duval-dc-crime-spree',
     'title': "Virginia Man Allegedly Tells a Woman He's GTA VI's Jason Duval After Breaking Into Her Home",
     'dek': "Police say the Thanksgiving spree started with a hit-and-run and a stolen Lyft. The game, for the record, isn't out yet.",
     'state': 'District of Columbia',
     'category': 'Across America',
     'location': 'Washington, D.C.',
     'date': '2026-11-30',
     'emoji': '🎮',
     'color': '#7c3aed',
     'image_prompt': 'Photorealistic, over-the-top pre-dawn scene on a quiet Washington row-house street lined with brick townhomes and bare trees: a plain gray sedan with no markings parked crookedly '
                     'at the curb with its driver door hanging open, a fictional young man in a hoodie standing on a front stoop holding a green glass bottle and striking a dramatic action-hero pose, '
                     'two fictional police officers walking up the steps with flashlights and deadpan expressions, a fictional woman in pajamas peeking out an upstairs window, neon-pink and teal '
                     'video-game-style glow washing over the scene, cinematic lighting, news-photo look, invented fictional people only, no logos, no game branding, no readable text',
     'quick': 'Police and court documents say a 21-year-old man from Aldie, Virginia, punched a Lyft driver and took his car early on Thanksgiving in Washington, D.C., then forced his way into a home on '
              'T Street NW, where he told a woman his name was Jason Duval, the main character in Grand Theft Auto VI. Officers arrested him at a second home on the same block. He faces charges '
              'including carjacking, two counts of burglary and drug and gun counts.',
     'body': ['Grand Theft Auto VI is one of the most anticipated video games in history. One Virginia man, police say, could not wait for the release date and tried to play it in real life, in '
              'Northwest D.C., at 3 a.m. on Thanksgiving.',
              'According to court documents reported by WUSA9, FOX 5 DC and DC News Now, a 21-year-old from Aldie, Virginia, is accused of a carjacking and two home break-ins in a single early morning. '
              "At the first home, police say, he introduced himself as Jason Duval. That is the name of one of the game's main characters. It is not, according to police, his name.",
              '## Level one: the crash',
              'The night started, per WUSA9, with a hit-and-run. The man and three others were in a Mercedes-Benz that collided with a Lincoln, and both cars were totaled. FOX 5 reported the crash '
              "happened near Vermont Avenue and L Street NW. Police later found an unregistered gun in the Mercedes' glove box, WUSA9 reported.",
              '## Level two: the Lyft',
              'Next, the group called a Lyft. The driver told police the man started digging through papers in the glove box, which led to an argument. When the driver pulled over on Rhode Island Avenue '
              'and told everyone to get out, police say the man punched him in the face, pulled him out of the car and drove off around 3:19 a.m., with the other three back inside.',
              'In the game, that is called a mission. In D.C., it is called carjacking.',
              '## Level three: T Street',
              'Police later found the Lyft car outside a home on T Street NW. Inside, according to the reports, a sleeping woman woke to a man in her bedroom. Ring video reportedly showed the door being '
              'kicked and rammed. The man began speaking incoherently and said his name was Jason Duval, per the charging documents. Her brother confronted him, and police say he ran, leaving behind a '
              'backpack, a hoodie, his shoes and two vapes.',
              'About half an hour later, police say he got into a second home on the same block, where he told a woman his name was something else entirely and that he was looking for his little '
              'brother. She called police after realizing he was a stranger. Officers arrested him there, with a green beer bottle in his hand, per WUSA9. Police say they found small bags of cocaine in '
              'his pocket and his sock.',
              '## Game over',
              'WUSA9 listed ten charges, including carjacking, two counts of first-degree burglary, leaving after a collision, cocaine possession, carrying a pistol without a license and possessing an '
              'unregistered gun and ammunition. DC News Now reported he was due in court Monday for a preliminary hearing.',
              'Like anyone charged with a crime, he is presumed innocent until proven guilty. And for those keeping score at home in Florida, where the game is set: we appreciate the tribute, but the '
              'character is supposed to stay inside the console.'],
     'sources': [('WUSA9 (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/virginia-man-called-himself-gta-000102742.html'),
                 ('FOX 5 DC (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/virginia-man-allegedly-claimed-gta-035215372.html'),
                 ('DC News Now (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/man-claiming-gta-vi-jason-142650093.html')]},
    {'slug': 'melbourne-beach-police-chief-dui-fleeing-cocoa-beach-construction-site',
     'title': 'Florida Police Chief Allegedly Runs From a Traffic Stop in the Next Town Over, Ends Up in a Construction Site',
     'dek': "Cocoa Beach police say Melbourne Beach's chief was doing 30 over, refused every test and now faces a felony fleeing charge.",
     'category': 'Florida Man',
     'location': 'Cocoa Beach, Brevard County',
     'date': '2026-11-30',
     'emoji': '🚔',
     'color': '#1e3a8a',
     'image_prompt': 'Photorealistic, over-the-top Sunday-afternoon scene on a palm-lined Florida beach town street: a plain dark unmarked sedan has plowed nose-first into a beachside construction site, '
                     'knocking over orange barrels, a portable toilet tipping dramatically, a pile of sand and stacked rebar spilling everywhere, a bright cement mixer looming over it, a marked police '
                     'cruiser stopped behind it with lights flashing red and blue, a fictional uniformed officer walking up with a clipboard, seagulls scattering into a blue sky, condo towers and the '
                     'Atlantic glittering in the background, cinematic news-photo look, vivid Florida color, invented fictional people only, no badges with readable text, no logos, no readable text',
     'quick': 'Cocoa Beach police say Melbourne Beach Police Chief Timothy Zander, 51, drove off when an officer tried to stop him for speeding on Sunday afternoon, Nov. 29, then crashed into a '
              'construction site on South Atlantic Avenue. Police say he showed signs of impairment and refused field sobriety exercises and a chemical test. He was charged with fleeing and eluding, '
              'DUI, DUI with property damage and refusal, and was released after posting a $6,500 bond.',
     'body': ['There is an unwritten rule in law enforcement that when the lights come on behind you, you pull over. Police chiefs are usually the ones who write that rule on the whiteboard. Cocoa Beach '
              'police say one chief from just down A1A skipped the lesson on Sunday.',
              'According to the Cocoa Beach Police Department, Melbourne Beach Police Chief Timothy Zander, 51, of Indialantic, was arrested on Nov. 29 after a short pursuit that ended with his vehicle '
              'in a construction site. Nobody was hurt. The charges, however, piled up fast.',
              "## The stop that wasn't",
              'Police say it started around 1:59 p.m., when a Cocoa Beach officer in a marked patrol car saw a vehicle speeding in the 900 block of South Orlando Avenue. The officer turned on the lights '
              'and siren.',
              'The vehicle did not stop, police said. Instead it turned east onto Tenth Street South and then headed north on South Atlantic Avenue, which, for those keeping score at home, is not the '
              'direction of the shoulder.',
              '## The construction site',
              'The trip ended at a construction site at 888 South Atlantic Avenue, according to the police release. Space Coast Daily reported the driver lost control. No injuries were reported in the '
              'crash.',
              "Construction sites in beach towns are built to withstand a lot: nor'easters, tourists, the constant hum of leaf blowers. They are not, as a rule, designed as a finish line.",
              '## The tests he skipped',
              'After the crash, the officer identified the driver as Zander and noticed signs of impairment, police said. According to the release, he refused standard field sobriety exercises and '
              'refused to provide a breath, blood or urine sample.',
              'He was charged with fleeing and eluding a law enforcement officer, a third-degree felony; DUI; DUI with property damage; and refusal to submit to testing. He also got a citation for '
              'driving 30 mph over the speed limit, which comes with a mandatory court date.',
              'Under Florida law, a third-degree felony can carry up to five years in prison. The DUI-related counts are misdemeanors.',
              '## Bond and the walk out',
              'He was booked into the Brevard County Jail at about 4:40 p.m. Sunday, WESH reported, and bond was set at $6,500. He was released later that night after posting it. WESH said he walked out '
              'to a waiting vehicle, at times covering his face, and did not answer questions.',
              'None of the reports included a statement from the Town of Melbourne Beach about his job status. It is also not the first Brevard police chief crash story of 2026: News 6 noted that former '
              'Titusville Police Chief John Lau was fired after a crash in June and was later cited only for careless driving.',
              '## What happens next',
              'The case now heads into the Brevard County court system, starting with that mandatory traffic court date. Like anyone charged with a crime, the chief is presumed innocent until proven '
              'guilty. And somewhere in Cocoa Beach, a construction crew presumably has a brand-new story for the break room.'],
     'sources': [('News 6 WKMG (ClickOrlando)', 'https://www.clickorlando.com/news/local/2026/11/29/melbourne-police-chief-arrested-on-dui-related-charges-sheriffs-office-says/'),
                 ('WESH 2', 'https://www.wesh.com/article/melbourne-beach-police-chief-arrested/74558507'),
                 ('Space Coast Daily', 'https://spacecoastdaily.com/2026/11/melbourne-beach-police-chief-arrested-on-dui-charges-after-fleeing-traffic-stop-crashing-into-cocoa-beach-construction-site/')]},
    {'slug': 'desoto-county-donkey-sniffs-goldfish-crackers-patrol-car',
     'title': "Florida Donkey Sniffs Out the Snacks in a Deputy's Patrol Car. The Sheriff's Office Is Impressed.",
     'dek': 'DeSoto County deputies have K9s for drugs. Now they apparently have a donkey for Goldfish crackers.',
     'category': 'Wild Florida',
     'location': 'DeSoto County',
     'date': '2026-11-30',
     'emoji': '🫏',
     'color': '#a16207',
     'image_prompt': "Photorealistic, over-the-top body-camera-style snapshot on a rural Florida property: a fluffy gray donkey has shoved its entire head through the open door of a sheriff's patrol "
                     "SUV, nose buried in the back seat, ears straight up in triumph, a bag of little orange fish-shaped crackers spilling across the seat, a fictional female sheriff's sergeant in a "
                     'green uniform laughing and holding out a handful of crackers, oak trees with Spanish moss, a pasture fence and golden late-afternoon light, slightly wide-angle phone-snapshot look, '
                     'invented fictional people only, no logos, no brand packaging, no badges, no readable text',
     'quick': "The DeSoto County Sheriff's Office says Sgt. Bailey met a donkey on a homeowner's property while responding to a recent call and gave it some head scratches. When she went back to her "
              "patrol car, the donkey stuck its nose inside and found her snacks, and she shared some Goldfish crackers with it. The sheriff's office posted the body camera moment, joking that it is "
              'happy to accept a donkey to sniff out snacks.',
     'body': ["Every sheriff's office in Florida has a K9 unit. DeSoto County may now have the state's first D1 unit. That's D for donkey, and 1 for the number of Goldfish crackers it was willing to "
              'settle for. It was not one.',
              "According to the DeSoto County Sheriff's Office, Sgt. Bailey was responding to a call when she came upon a donkey on the homeowner's property. Being a reasonable person, she gave it some "
              'head scratches. Then she got back to work. The donkey, it turns out, was also working.',
              '## The investigation',
              "When the sergeant returned to her patrol car, the sheriff's office says, the donkey sniffed into the vehicle and located snacks inside. No warrant. No probable cause. Just a nose, a hunch "
              'and a deep personal commitment to crackers.',
              "Sgt. Bailey, according to the sheriff's office, happily handed over some Goldfish crackers. The donkey accepted the evidence and, we assume, destroyed it on the spot.",
              '## Caught on camera',
              "The moment was captured on body camera, and the sheriff's office shared the clip online, where Gulf Coast News and other stations picked it up. The office joked that while its K9s handle "
              'the drug sniffing, "we are happy to accept a donkey to sniff out snacks."',
              "The sheriff's office did not say exactly when the call happened, only that it was recent, and it did not identify the homeowner or the donkey. The donkey, for its part, has not requested "
              'an attorney.',
              '## The Florida of it all',
              'DeSoto County is cattle-and-citrus country around Arcadia, the kind of place where a deputy can reasonably expect to meet a donkey on any given Tuesday. A patrol car with the door open is '
              'basically a food truck to a farm animal. Leave a sleeve of anything in the back seat and you have just opened a drive-thru.',
              'Mock-serious advisory for every deputy in the state: secure your snacks. The suspects are getting smarter, and some of them have extremely large ears.',
              'Nobody was arrested, no charges were filed and, as far as anyone can tell, the only casualty was half a bag of crackers. Case closed. Donkey: satisfied.'],
     'sources': [('Gulf Coast News (WBBH)', 'https://www.gulfcoastnewsnow.com/article/desoto-county-donkey-finds-goldfish-crackers/74554501'),
                 ('KCRA (syndicated)', 'https://www.kcra.com/article/donkey-finds-goldfish-crackers-bodycam-video/74557905')]},
    {'slug': 'christmas-wonderland-tropical-park-ferris-wheel-sideways-gondola-teens-rescued',
     'title': "Two Teens Rock a Ferris Wheel Gondola at Miami's Christmas Wonderland Until It Locks Sideways",
     'dek': 'Nobody was hurt, a sandal fell from the sky, and the state now has to sign off before the wheel turns again.',
     'category': 'Wild Florida',
     'location': 'Tropical Park, Miami-Dade County',
     'date': '2026-11-30',
     'emoji': '🎡',
     'color': '#be123c',
     'image_prompt': 'Photorealistic, over-the-top night scene at a giant South Florida holiday festival: a towering Ferris wheel blazing with red and green Christmas lights against a dark sky, one '
                     'gondola near the top stuck at a dramatic sideways tilt with two fictional teenagers clinging to the bar, a single flip-flop sandal tumbling through the air toward the crowd below, '
                     'palm trees wrapped in string lights, a giant inflatable snowman, families pointing up with phones out, ride operators in plain uniforms at the base, cinematic phone-video look, '
                     'vivid colors, invented fictional people only, no logos, no readable text',
     'quick': 'Two teenagers were stuck in a tilted gondola on the Ferris wheel at Christmas Wonderland in Tropical Park on Saturday night, Nov. 28. Christmas Wonderland told NBC 6 the teens rocked '
              'their gondola back and forth, which caused the seating mechanism to lock and tilt; ride operators brought the wheel around, freed it and helped everyone off. No one was hurt, and the ride '
              'is closed until state inspectors from the Florida Department of Agriculture and Consumer Services allow it to reopen.',
     'body': ['There are two kinds of people on a Ferris wheel. The ones who sit still and enjoy the view, and the ones who rock the gondola to see what happens. On Saturday night in Miami-Dade, we '
              'found out what happens.',
              'Two teenagers ended up stuck in a sideways-tilted seat on the big wheel at Christmas Wonderland in Tropical Park, according to WSVN and NBC 6. Video posted by Only In Dade showed the pair '
              'waiting in their tipped carrier while the wheel stood still and everyone else waited in theirs.',
              '## How it happened',
              'Christmas Wonderland told NBC 6 that the two teens rocked their gondola back and forth, which caused the seating mechanism to lock and tilt. Holiday spirit: strong. Physics: undefeated.',
              'Ride operators then brought the wheel around, released the locked seat and helped all the riders off, the park said. No injuries were reported by either station.',
              'WSVN added one small, perfect detail: one of the riders lost a sandal in midair. It was later found. Somewhere a festival worker was minding their own business when footwear rained from '
              'above, which is a very South Florida way to start the holidays.',
              '## Closed until the state says so',
              'The ride was shut down Saturday evening, and Christmas Wonderland reported the incident to the Florida Department of Agriculture and Consumer Services, NBC 6 reported. In Florida, that '
              "department's fair rides inspectors are the ones who decide when a ride like this can run again.",
              'A Christmas Wonderland spokesperson told WSVN the ride will stay closed pending inspection and state authorization to reopen. "The safety of our guests and employees remains our highest '
              'priority," the spokesperson said.',
              '## The lesson',
              'No charges were reported, and the teens were not named.',
              'So the takeaway for anyone planning a holiday night out: ride the wheel, take the photo, hold onto your shoes. And whatever you do up there, do not rock the boat. Or the gondola. Florida '
              'has enough things tilting sideways already.'],
     'sources': [('NBC 6 South Florida', 'https://www.nbcmiami.com/news/local/ferris-wheel-at-christmas-wonderland-to-be-closed-after-seating-mechanism-locked/3893764/'),
                 ('WSVN 7News', 'https://wsvn.com/news/local/miami-dade/2-rescued-after-getting-stuck-on-christmas-wonderland-ferris-wheel-ride-under-inspection/')]},
    {'slug': 'alaska-man-accused-stealing-anchorage-ambulance-during-thanksgiving-call',
     'title': 'Alaska Man Allegedly Drives Off in an Ambulance While Its Crew Is Inside on a Thanksgiving Call',
     'dek': "Prosecutors say he told police he needed it to check on job sites. Police found it with the ambulance's own GPS.",
     'state': 'Alaska',
     'category': 'Across America',
     'location': 'Anchorage, Alaska',
     'date': '2026-11-30',
     'emoji': '🚑',
     'color': '#b91c1c',
     'image_prompt': 'Photorealistic, over-the-top night scene on a snowy Anchorage street: a boxy red-and-white ambulance with no markings or text parked crookedly in an apartment parking lot, '
                     'completely boxed in by four police cruisers with flashing lights, steam rising from exhaust, snowbanks and dark mountains in the distance, two fictional paramedics in the '
                     'foreground standing on an empty curb downtown with a stretcher and arms thrown up in disbelief, warm streetlight glow on fresh snow, cinematic news-photo look, invented fictional '
                     'people only, no logos, no readable text',
     'quick': 'Anchorage police say a 33-year-old man drove off in Anchorage Fire Department ambulance Medic-81 around 9:30 p.m. on Thanksgiving while its two-person crew was inside a downtown building '
              "treating a patient; prosecutors say the keys were inside. Officers tracked it with the rig's GPS and city cameras and boxed it in at an apartment lot near Austin Street and Dowling Road. "
              'He faces felony vehicle theft and other charges, and a different ambulance took the patient to the hospital.',
     'body': ['Florida has seen its share of stolen golf carts, school buses and the occasional street sweeper. Alaska would like to enter the competition, and it brought lights and a siren.',
              'According to Anchorage police and prosecutors, a 33-year-old man drove off in an Anchorage Fire Department ambulance on Thanksgiving night while the crew was inside a building on a '
              'medical call. No injuries were reported, and police got it back the same night.',
              '## The call',
              'The ambulance, Medic-81 out of Station 1, was parked outside the Guest House at Cordova Street and Fifth Avenue in downtown Anchorage around 9:30 p.m. Thursday, Nov. 26, the Anchorage '
              'Daily News reported. Its two-person crew was inside with a patient.',
              'The keys, prosecutors said, were in the ambulance. Security camera footage showed a person who appeared to be the suspect walk out of the building and circle the vehicle several times '
              'before it pulled away, according to the charging document described by the ADN.',
              'The crew came out to an empty curb. A prosecutor wrote that the theft left them "without transport for the patient during an active medical call." Fire department spokeswoman Megan Peters '
              'told the ADN a different ambulance took the patient to the hospital.',
              '## The very slow getaway',
              "Here's the problem with stealing an ambulance: it has GPS, and it is extremely easy to spot. Police used the rig's tracking and city security cameras, the ADN reported, and officers "
              'caught up with it on Gambell Street near 15th Avenue.',
              'Prosecutors say the driver weaved between lanes, drove 15 to 20 mph under the speed limit and honked for no reason. He pulled into an apartment lot on Austin Street just off Dowling Road, '
              'where officers boxed in the ambulance and arrested him without incident.',
              '## His explanation',
              'According to prosecutors, he told police he took the ambulance to check on job sites. Investigators said he showed signs of impairment and failed field sobriety tests; a breath test '
              'showed zero alcohol, and blood was drawn for testing, the ADN reported.',
              '## The charges',
              'He faces felony vehicle theft, operating under the influence and reckless endangerment, according to the ADN; KTUU listed first-degree theft and first-degree vehicle theft among the '
              'counts. At a Friday hearing, a judge set a $1,000 cash performance bond, and he did not enter a plea. He is presumed innocent until proven guilty.',
              'So, Florida, consider this a friendly warning from the north: the competition is real. But in fairness, at least ours usually take the getaway vehicle to Wawa.'],
     'sources': [('Anchorage Daily News (via Yahoo News)', 'https://www.yahoo.com/news/us/articles/man-accused-stealing-anchorage-fire-231100052.html'),
                 ("Alaska's News Source (KTUU)", 'https://www.alaskasnewssource.com/2026/11/27/man-arrested-allegedly-stealing-ambulance-anchorage-police-say/')]},
    {'slug': 'volusia-uber-driver-wrong-way-i-95-on-ramp-passenger-video', 'title': 'Florida Uber Driver Misses His Exit, Fixes It by Driving Up the I-95 On-Ramp the Wrong Way', 'dek': "His passenger filmed the whole thing. Uber cut him off, but deputies couldn't arrest him because none of them saw it.", 'category': 'Florida Man', 'location': 'Volusia County', 'date': '2026-11-29', 'emoji': '🚗', 'color': '#b45309', 'image_prompt': 'Photorealistic, over-the-top dusk scene on a Florida interstate on-ramp lined with palm trees and pine scrub: a plain silver rideshare sedan driving the wrong way up the ramp, hugging the shoulder, as a wall of oncoming headlights and a huge semi truck blast their horns and swerve, the view partly framed through the back seat of the car where a fictional young woman passenger holds up her phone filming with a look of pure disbelief, the fictional driver gripping the wheel calmly as if nothing is wrong, giant green highway signs glowing overhead but with no readable text, cinematic lighting, vivid orange Florida sunset, phone-snapshot news-photo look, invented fictional people only, no logos, no rideshare branding, no readable text', 'quick': "A Volusia County woman told FOX 35 that her Uber driver missed an exit, turned around through a law-enforcement-only cutout and drove the wrong way up an I-95 on-ramp while traffic came at them. She filmed it, and Uber says it removed the driver from its platform. The Volusia County Sheriff's Office says deputies couldn't arrest him because no officer saw it, but a deputy can send the video to prosecutors to review for a possible reckless driving charge.", 'body': ['Everybody misses an exit. Most of us sigh, take the next one and add four minutes to the trip. One Volusia County Uber driver, according to his passenger, chose a bolder path: the wrong way up an I-95 on-ramp.', "Passenger Alyssa Parnell told FOX 35 Orlando she was riding to a friend's home when the trip went from routine to roller coaster. She pulled out her phone and filmed it, which is the only reason the rest of us know this happened.", '## The missed exit', 'Parnell told the station the ride started out normal. Then the driver missed his exit, and she said his whole demeanor suddenly changed.', 'Instead of rerouting like a GPS with a calm British accent, the driver turned around, FOX 35 reported, using a highway cutout that is reserved for law enforcement. That is the little gap in the median where troopers sit with radar guns. It is not, as a rule, a rideshare shortcut.', '## Up the ramp, the wrong way', 'From there, according to the report, the driver sped the wrong way up the on-ramp, hugging the shoulder while traffic rushed toward the car. On-ramps, for the record, are a one-way experience. They are the waterslide of the highway system: you only go down.', 'In the video, Parnell can be heard gently suggesting they just get back on the interstate the right way. The driver\'s reply, per FOX 35: "No, we don\'t have to." It is the single most relaxed sentence ever spoken while facing oncoming traffic.', "Parnell told the station she didn't call 911 right away because she didn't want to startle the driver and make things more dangerous while she worked on getting out safely. No injuries were reported.", '## Uber pulls the plug', "Uber told FOX 35 that it had removed the driver's access to the platform. In a statement, the company said it couldn't imagine how terrifying the ride must have been, that every driver is responsible for knowing and obeying the rules of the road at all times, and that it has a team of former law enforcement professionals who work with police around the clock.", "So the driver's rating, presumably, is now somewhere below one star. Possibly in the negatives, the way he was driving.", '## Why nobody was arrested', "Here's the twist that surprises a lot of people. The Volusia County Sheriff's Office confirmed to FOX 35 that it received Parnell's report, but deputies could not arrest the driver on the spot because no officer witnessed the traffic violation.", "That doesn't mean the case is closed. The sheriff's office said a deputy can file an affidavit with the State Attorney's Office, which can review the video and decide whether the driving showed a willful or wanton disregard for the safety of people or property. That is the legal test for reckless driving in Florida, and FOX 35 reported the driver could still face charges.", 'Under Florida law, a first reckless driving conviction can bring up to 90 days in jail and a fine of up to $500, with tougher penalties if someone is hurt. The driver was not named and has not been charged, and like anyone accused of anything, he is presumed innocent.', '## The lesson', "Florida drivers have long debated the best way to handle a missed exit on I-95. The answer, it turns out, was never in doubt: take the next one. Your passenger, the people coming up the ramp and the State Attorney's Office will all thank you."], 'sources': [('FOX 35 Orlando', 'https://www.fox35orlando.com/news/passengers-terrifying-video-catches-uber-driver-heading-wrong-way-down-highway-on-ramp')]},
    {
        "slug": 'south-florida-woman-stolen-1992-mercedes-canal-tow-lien-30-years-later',
        "title": "Florida Woman's Mercedes Was Stolen 30 Years Ago. It Turned Up in a Canal, and the Tow Bill Came to Her",
        "dek": 'Insurance paid her off decades ago. A lien still blocked her tag renewal until a TV consumer reporter made a call.',
        "category": 'Florida Woman',
        "location": 'South Florida',
        "date": '2026-11-29',
        "emoji": '🚗',
        "color": '#0e7490',
        "image_prompt": "Photorealistic, over-the-top scene at a murky South Florida canal lined with palm trees and mangroves at golden hour: a heavy-duty tow truck winching a vintage boxy 1990s luxury sedan out of the water, the old car completely encrusted with barnacles, algae and seaweed, water pouring from its doors and a startled fish flopping off the hood, a curious wading heron watching from the bank, a fictional middle-aged woman in sunglasses standing nearby staring in disbelief at an extremely long paper invoice unrolling to the ground in her hand, a sheriff's patrol car parked on the grass, cinematic news-photo look, vivid Florida color, invented fictional people only, no logos, no badges, no readable text",
        "quick": "A South Florida woman told WSVN 7News that her 1992 Mercedes 300 Diesel was stolen from her driveway more than 30 years ago; her insurance company paid her and took the title. In 2025, a sheriff's office called to say the car had been found at the bottom of a canal, and months later a lien from the tow company that pulled it out blocked her tag renewal. After WSVN's Help Me Howard team contacted the insurer, it paid the tow company, the lien was lifted and she renewed her tags.",
        "body": [
            'Some cars come back to haunt you. In South Florida, one came back from the bottom of a canal, three decades late, carrying a bill.',
            'A woman named Jan told WSVN 7News that the 1992 Mercedes 300 Diesel she once nicknamed "Trip" disappeared from her driveway more than 30 years ago. The car was gone. The insurance check was cashed. The story was over. Until, it turns out, it very much wasn\'t.',
            '## The theft',
            "Jan told the station she had owned the Mercedes for about two years when it vanished overnight. She parked it in the driveway, she said, and the next morning it simply wasn't there.",
            'It was never found. She filed a claim, signed the title over to her insurance company and took the check, which is exactly what you are supposed to do. At that point, legally, the car belonged to the insurer. Jan moved on with her life, and so, presumably, did Trip, in whatever direction stolen Mercedes go.',
            '## The canal',
            "Fast forward to 2025. According to WSVN, a sheriff's office called Jan to tell her the car had been found at the bottom of a canal. She told them, reasonably, that it wasn't hers anymore; she had signed it over to the insurance company ages ago.",
            'In Florida, of course, a canal is less a body of water than a long-term storage unit. Shopping carts, scooters, the occasional getaway car. A 1992 Mercedes is practically an antique by canal standards. Somewhere a gator has been using it as a studio apartment.',
            '## The bill',
            'Months later, Jan went to renew her tags and hit a wall. A tow company that had hauled the car out of the water had placed a lien on it, and the lien was blocking her registration. She told WSVN she assumed it was a mistake, since she had not had a car towed recently. Technically true. Not since roughly the first Bush administration.',
            "WSVN's consumer team at Help Me Howard took the case. Howard Finkelstein explained that once the insurer declared the car a total loss and paid her, the insurer became the owner, so the tow bill was its responsibility, not hers. His advice for anyone who settles a stolen-car claim: ask your insurer for proof that it notified the state's motor vehicle office of the change in ownership.",
            '## The happy ending',
            'WSVN said the insurance company thanked the station for flagging it, and that same week it sent a check to the tow company. The tow company lifted the lien, and Jan renewed her tags. "Within 24 hours, things were moving on this," she told the station.',
            'The insurer and the tow company were not named, and WSVN did not report the size of the bill. Backfire News, which picked up the story, pointed to the Florida laws that let tow liens hold up a registration until removal and storage costs are paid, though WSVN did not say which rule applied here.',
            'So the moral, as always in Florida: keep your paperwork, check your title transfers, and never assume a car is truly gone. It may just be resting at the bottom of a canal, waiting for the right moment to send you an invoice.',
        ],
        "sources": [
            ('WSVN 7News (Help Me Howard)', 'https://wsvn.com/news/help-me-howard/stolen-mercedes-lien-resolved/'),
            ('Backfire News via Yahoo News', 'https://www.yahoo.com/news/us/articles/florida-woman-stolen-1992-mercedes-160000267.html'),
        ],
    },
    {
        "slug": 'colorado-man-extradited-bomb-threat-orlando-furry-convention-megaplex',
        "title": 'Man Accused of Bomb Threat Against Orlando Furry Convention Already Had a History There. It Involved Meowing.',
        "dek": "Deputies say the threat came from an X account, and a phone number led them to Colorado. He's now in the Orange County Jail.",
        "category": 'Florida Man',
        "location": 'Orlando, Orange County',
        "date": '2026-11-29',
        "emoji": '🐾',
        "color": '#7c3aed',
        "image_prompt": "Photorealistic, over-the-top scene in a grand hotel convention lobby in Orlando: dozens of fictional convention-goers in colorful full-body plush animal costumes (a blue wolf, an orange fox, a pink cat, a green dragon) frozen mid-step and turning their big cartoon heads toward a pair of sheriff's deputies calmly walking through the crowd, a bomb-sniffing police dog sitting politely next to a giant plush tail, palm trees and a glass atrium behind them, warm cinematic lighting, absurd but calm mood, news-photo look, invented fictional people only, no real costumes or characters, no logos, no readable text",
        "quick": "The Orange County Sheriff's Office says a 28-year-old Colorado man posted a bomb threat on X in March 2026 against the Hyatt Regency Orlando, home of the Megaplex furry convention. Detectives say they tied the account to him through photos from the 2025 convention, where an affidavit says he slapped an off-duty deputy and began meowing at officers, and through the phone number on the account. He was extradited and booked into the Orange County Jail on Nov. 23, charged with transmitting an electronic threat to conduct an act of terrorism.",
        "body": [
            'Most people who get kicked out of a convention write a bad review. Deputies say one man went a different way, and now he is back in Orlando, this time without the costume.',
            "According to the Orange County Sheriff's Office, a 28-year-old Colorado man was extradited and booked into the Orange County Jail on Monday, Nov. 23, accused of posting a bomb threat aimed at the Hyatt Regency Orlando, where the Megaplex furry convention is held. For the uninitiated: furries are fans of anthropomorphic animal characters, many of whom attend in elaborate full-body costumes. For the initiated: you already knew.",
            '## The threat',
            'Deputies say the threat was posted on March 11, 2026, from an X account called @hehe_gaz, according to News 6 and WFTV. The post claimed a bomb had been placed at the Hyatt Regency Orlando and was set to go off on Sept. 1. A later reply said a friend had planted it.',
            'The convention itself ran Aug. 20 to 23. No bomb was ever reported, and nothing exploded except, presumably, a lot of group chats.',
            '## How they found him',
            'Here is where it gets very specific. According to News 6, a detective connected the account to photos of a man in a furry costume taken during an incident at the 2025 Megaplex. Then the phone number registered to the account came back to the suspect. Case: cracked, like a whip, or a cat toy.',
            'And about that 2025 incident. News 6 reported that, according to an arrest affidavit, the man slapped a security officer at the convention, who turned out to be an off-duty deputy, and resisted arrest. The affidavit says he "began meowing at them." The resisting-with-violence charge from that case was later dropped, and adjudication was withheld on the rest.',
            "Mock-serious note: meowing at deputies is not a recognized legal defense in any of Florida's 67 counties. We checked. Well, we assumed.",
            '## The charge',
            "He now faces one count of transmitting an electronic threat to conduct an act of terrorism. Under Florida's threats law, making a written or electronic threat to commit an act of terrorism is generally a second-degree felony, punishable by up to 15 years in prison. No bond amount was reported.",
            'The Colorado Springs Gazette, which covered the extradition, reported that he is from the Security-Widefield area outside Colorado Springs.',
            '## What happens next',
            "The case now moves through the Orange County court system. Like anyone charged with a crime, he is presumed innocent until proven guilty. And to everyone planning to attend next year's Megaplex: enjoy the con, hydrate inside the suit, and keep the meowing among friends.",
        ],
        "sources": [
            ('News 6 WKMG (ClickOrlando)', 'https://www.clickorlando.com/news/local/2026/11/24/furry-fury-colorado-man-blamed-for-bomb-threat-at-orlando-furry-convention/'),
            ('WFTV Channel 9', 'https://www.wftv.com/news/local/man-extradited-florida-bomb-threat-targeting-furry-convention/FHZWFQPBQNCQTHEPBWXGQ7DVU4/'),
            ('Colorado Springs Gazette', 'https://gazette.com/2026/11/27/colorado-man-extradited-after-bomb-threat-at-florida-furry-convention/'),
        ],
    },
    {
        "slug": 'bradenton-man-home-depot-refund-scheme-149000-guilty-plea',
        "title": 'Florida Man Admits He Got $149,000 in Home Depot Refunds for Stuff He Kept',
        "dek": "Prosecutors say he claimed items were damaged, wrong or never delivered, then sometimes 'returned' random cheap junk instead.",
        "category": 'Florida Man',
        "location": 'Bradenton, Manatee County',
        "date": '2026-11-29',
        "emoji": '🧰',
        "color": '#ea580c',
        "image_prompt": 'Photorealistic, over-the-top scene in a sunny Bradenton suburban garage stuffed floor to ceiling with brand-new home improvement gear still in boxes: stacked power tools, lawn mowers, ceiling fans, toilets, patio heaters and rolls of carpet, a fictional middle-aged man in a tropical shirt sitting on a pile of boxes happily holding a long paper refund receipt that spills onto the floor, a lone cheap rubber doorstop sitting on a return counter in the foreground under a dramatic spotlight, palm trees visible through the open garage door, an FBI-style unmarked sedan parked at the curb, cinematic lighting, news-photo look, invented fictional people only, no logos, no store branding, no readable text',
        "quick": 'Federal prosecutors say a 41-year-old Bradenton man pleaded guilty on Nov. 23 to wire fraud for a refund scheme that cost Home Depot about $149,000. From January 2024 to December 2025, he bought items and then falsely claimed they were damaged, wrong, mis-shipped or never received, kept the products, and sometimes returned unrelated low-value items or nothing at all. He agreed to forfeit $149,473.50 and faces up to 20 years in federal prison; no sentencing date has been set.',
        "body": [
            'Every Florida homeowner knows the Home Depot return desk: a long line, a receipt the length of a CVS coupon and a person holding a toilet seat like evidence. Federal prosecutors say one Bradenton man found a way to skip the hard part. Specifically, the returning-the-stuff part.',
            "According to the U.S. Attorney's Office for the Middle District of Florida, a 41-year-old Bradenton man pleaded guilty on Monday, Nov. 23, to one count of wire fraud for a refund scheme that drained about $149,000 from the home improvement chain. He gets a lot of products. Home Depot gets a lesson.",
            '## The scheme',
            'Prosecutors say it ran from January 2024 through December 2025. The method, as described in the federal press release, was almost elegant in its simplicity. He bought items with a debit or credit card. Then he filed refund claims saying the items were damaged, mis-shipped, never received or simply the wrong thing.',
            'The refunds came in. The products, prosecutors say, stayed put. Sometimes he returned unrelated, low-value items in their place. Sometimes he returned nothing at all.',
            'Imagine the warehouse worker opening that box. You were promised a cordless drill. You received a sad little item worth a few bucks and the faint sound of the wind.',
            '## The disguises',
            'To keep the store from catching on, prosecutors say, he used different names and email addresses. Over the life of the scheme, it covered hundreds of products. That is not a side hustle. That is a supply chain.',
            'The case was investigated by the Bradenton Police Department and the FBI, according to the release, and is being prosecuted by Assistant U.S. Attorney Ross Roberts.',
            '## The damage',
            'As part of his plea, he agreed to pay restitution and forfeit $149,473.50, the amount prosecutors tied to the scheme. Mock-serious financial advice: if your refund total starts to look like a starter home in Manatee County, the universe is trying to tell you something.',
            '## What happens next',
            'Wire fraud carries a maximum penalty of 20 years in federal prison. No sentencing date has been set, and the final sentence will be up to a federal judge. Until then, he has admitted the scheme as part of his plea, and the next chapter belongs to the court. The rest of us will keep standing in that return line, receipt in hand, like honest Floridians.',
        ],
        "sources": [
            ("U.S. Attorney's Office, Middle District of Florida", 'https://www.justice.gov/usao-mdfl/pr/bradenton-man-pleads-guilty-defrauding-home-depot-refund-fraud-scheme'),
            ('News4JAX', 'https://www.news4jax.com/news/local/2026/11/23/florida-man-faces-up-to-20-years-in-prison-for-home-depot-refund-fraud/'),
        ],
    },
    {
        "slug": 'massachusetts-ben-franklin-impersonator-arraigned-in-costume-boston',
        "title": 'Massachusetts Man Dressed as Ben Franklin Gets Arrested in Boston, Shows Up to Court Still in Costume',
        "dek": 'Police say officers on a warrant sweep recognized the tour guide, not the Founding Father. The judge let him go home anyway.',
        "category": 'Across America',
        "state": 'Massachusetts',
        "location": 'Boston, Massachusetts',
        "date": '2026-11-29',
        "emoji": '🪶',
        "color": '#78350f',
        "image_prompt": 'Photorealistic, over-the-top scene in a wood-paneled Boston courtroom: a fictional older man in a full colonial Benjamin Franklin-style costume with long gray hair, round spectacles, a brown frock coat, knee breeches and buckled shoes standing very seriously at the defense table beside a fictional modern lawyer in a suit, a stern fictional judge peering over her glasses, a quill pen and a three-cornered hat resting on the table, a kite with a key on a string leaning absurdly against the jury box, cinematic warm lighting, news-photo look, invented fictional people only, no real person depicted, no logos, no readable text',
        "quick": 'Boston police say officers on a planned warrant sweep near Hanover Street on Nov. 23 spotted a 66-year-old tour guide dressed as Benjamin Franklin and recognized him as a man with two active warrants. He spent the night in jail and was arraigned the next morning in Boston Municipal Court still in full costume, pleading not guilty to charges tied to shoplifting and an assault and battery case. The judge released him on personal recognizance, and he is due back in court Jan. 13.',
        "body": [
            "Benjamin Franklin famously said that in this world nothing is certain except death and taxes. He did not mention outstanding warrants, but in fairness, he never met the Boston Police Department's warrant squad.",
            'According to Boston police, officers running a planned warrant sweep in the Hanover Street area on Monday, Nov. 23, spotted a man dressed as the Founding Father. They did not see a historical icon. They saw a 66-year-old Beacon Hill tour guide with two active warrants, CBS Boston and Boston 25 News reported.',
            '## The arrest',
            'The man has given tours dressed as Franklin for about six years, according to CBS Boston. Police took him into custody shortly after 2 p.m. at Cambridge and Staniford streets, and he spent the night at the Nashua Street Jail.',
            'We are going to assume the wig stayed on the whole time. History demands it.',
            '## The arraignment',
            'The next morning he was arraigned in Boston Municipal Court still in full costume, according to Boston 25 News. CBS12 reported he appeared in handcuffs as well, which is the least colonial accessory imaginable.',
            'The warrants involved a default tied to a shoplifting case and a separate assault and battery case. Prosecutors said that case stems from an altercation on March 2 at Washington and School streets, according to CBS Boston. His attorney linked the incident to alcohol issues and said his client has been sober for eight months.',
            '"It takes guts. He\'s committed," the attorney said of the courtroom wardrobe, according to CBS Boston. Hard to argue. Most people show up to court in their one good blazer. This man showed up as the face of the hundred-dollar bill.',
            '## The ruling',
            'He pleaded not guilty. Prosecutors asked for $500 bail, but the judge released him on personal recognizance and ordered him to stay away from the accuser, the reports said.',
            'Florida, for the record, has had its share of costumed court appearances and arrests in onesies. But showing up as a signer of the Declaration of Independence is a level of commitment we have to respect from down here.',
            '## What happens next',
            'He is due back in court Jan. 13, 2027, for a pretrial hearing. He is presumed innocent until proven guilty. And as the man himself once wrote, an ounce of prevention is worth a pound of cure. Or, in this case, a quick check for open warrants before the next walking tour.',
        ],
        "sources": [
            ('CBS Boston', 'https://www.cbsnews.com/boston/news/ben-franklin-impersonator-arrested-boston-timothy-kingman/'),
            ('Boston 25 News', 'https://www.boston25news.com/news/local/benjamin-franklin-impersonator-wears-full-costume-court-day-after-boston-arrest/UG53N5674RBLZGZB2JTP6IEBZY/'),
            ('CBS12 News', 'https://cbs12.com/news/local/a-founding-father-in-court-man-in-benjamin-franklin-costume-arraigned-in-boston-handcuffs-shoplifting-assault-battery'),
        ],
    },
    {
        "slug": 'virginia-pair-fake-us-marshall-patch-bb-gun-leesburg',
        "title": "Virginia Man Allegedly Poses as a Federal Agent. His Vest Patch Said 'U.S. Marshall'",
        "dek": 'Police say the holstered gun was a BB gun, and the pair also carried knives, handcuffs and two-way radios.',
        "category": 'Across America',
        "state": 'Virginia',
        "location": 'Leesburg, Virginia',
        "date": '2026-11-29',
        "emoji": '🎖️',
        "color": '#1e3a8a',
        "image_prompt": 'Photorealistic, over-the-top street scene in a small Virginia town on a gray November afternoon: a fictional young man in an oversized black tactical vest covered with mismatched patches, walkie-talkies clipped everywhere, a toy-looking pistol in a holster and a dangling pair of handcuffs, standing stiffly with his arms crossed beside a fictional woman holding a two-way radio, both facing real-looking local police officers who look unimpressed, brick storefronts and fall leaves behind them, a single bright yellow patch on the vest glowing as if spotlighted, cinematic news-photo look, invented fictional people only, no logos, no readable text',
        "quick": 'Leesburg police say officers responding to a report of someone in tactical gear carrying what looked like a gun on Nov. 23 found a 21-year-old man in a vest with a U.S. Marshals patch and a separate patch reading "U.S. Marshall," misspelled. Police say his holstered gun was a BB gun, and he and a 31-year-old woman also had knives, handcuffs and two-way radios and claimed ties to several federal agencies. He is charged with felony assault on an officer and impersonating an officer, among other counts; she is charged with impersonating an officer and giving a false identity.',
        "body": [
            'If you are going to pretend to be a federal agent, there is one thing you absolutely have to get right. Not the vest. Not the radio. The spelling.',
            'According to the Leesburg Police Department in Virginia, officers on Monday, Nov. 23, found a 21-year-old man in tactical gear wearing a patch that read "U.S. Marshall." With two L\'s. The real agency, for anyone keeping score at home, is the U.S. Marshals Service. One L. Always one L.',
            '## The call',
            'Police say they got a report of someone in tactical-style gear walking around in the 900 block of Edwards Ferry Road NE with what appeared to be a gun, WJLA reported. Officers found the man wearing a tactical vest with a round U.S. Marshals patch and, separately, a yellow patch with the bonus L, according to WFMD radio.',
            'The holstered "gun," police say, turned out to be a BB gun.',
            '## The gear',
            'Officers also found knives, handcuffs and two-way radios, according to WJLA. Police say both the man and a 31-year-old woman with him claimed to be affiliated with several federal agencies, which is a bold strategy when you are standing in front of actual police.',
            'Police say the man also assaulted one of the officers who arrested him. No injuries were described in the reports.',
            '## The charges',
            'The man is charged with felony assault on a law enforcement officer, felony impersonating an officer, misdemeanor obstruction of justice and misdemeanor unlawful wearing of a law enforcement uniform or insignia, WJLA reported. He is being held without bond at the Loudoun County Adult Detention Center.',
            'The woman is charged with impersonating an officer and providing a false identity. She was released on an unsecured bond, according to the reports.',
            'Police are asking anyone who had a similar encounter with the pair to call them at 703-771-4500.',
            '## Meanwhile, in Florida',
            'Down here we have had fake cops try to pull over real cops, which feels like the same energy. But Florida, take note: Virginia just raised the bar for proofreading in impersonation cases.',
            'No court dates were reported. Both are presumed innocent until proven guilty. And the real U.S. Marshals would like everyone to know that their name is spelled correctly on all official merchandise.',
        ],
        "sources": [
            ('WJLA ABC7 News', 'https://wjla.com/news/local/2-busted-in-leesburg-accused-of-posing-as-cops-while-carrying-bb-gun-knives-handcuffs'),
            ('WFMD', 'https://www.wfmd.com/2026/11/25/leesburg-police-arrest-two-accused-of-impersonating-officers-vest-displayed-misspelled-u-s-marshals-patch/'),
        ],
    },
    {
        "slug": "tampa-dui-driver-paint-pallet-challenger-on-concrete-slab",
        "title": "Florida Man Allegedly Plows a Challenger Through a Tampa Work Zone, Paints the Highway and Parks on a Concrete Slab",
        "dek": "Troopers say his BAC was 0.181. Crews spent the wee hours of Black Friday scraping wet paint off SR 400.",
        "category": "Florida Man",
        "location": "Tampa, Hillsborough County",
        "date": "2026-11-28",
        "emoji": "🎨",
        "color": "#c2410c",
        "image_prompt": "Photorealistic, over-the-top late-night scene in a Tampa highway construction zone under harsh orange work lights: a glossy dark muscle car perched improbably on top of a huge gray concrete slab like a trophy on a pedestal, a shattered pallet of paint cans beside it with bright red, yellow and white paint splashed across every lane in giant abstract-art swirls, knocked-over orange traffic barrels and a flattened construction sign, Florida Highway Patrol cruisers with flashing blue lights, fictional road workers in safety vests staring in disbelief holding squeegees, palm trees silhouetted against the night sky, news-photo look with cinematic color, invented fictional people only, driver not visible, no logos, no readable text",
        "quick": "Florida Highway Patrol troopers say a 31-year-old Melbourne man drove his Dodge Challenger off westbound State Road 400 near I-275 in Tampa around 11:14 p.m. on Thanksgiving night, plowed through barrels, a sign, a pallet of paint and construction equipment, and came to rest on top of a large concrete slab. FHP says his blood alcohol content was 0.181, more than twice the legal limit. He was charged with DUI with property damage and refusing to submit to testing, and part of the highway stayed closed until about 3 a.m. while crews cleaned up the wet paint.",
        "body": [
            "Most people celebrate Thanksgiving night by loosening a belt and falling asleep on the couch. In Tampa, troopers say one driver went with abstract expressionism instead. His canvas was State Road 400. His brush was a Dodge Challenger.",
            "According to the Florida Highway Patrol, a 31-year-old Melbourne man turned a highway work zone into a splatter painting late on Thanksgiving, then finished the piece by parking his car on top of a concrete slab. Troopers say his blood alcohol content was 0.181. That is more than twice Florida's legal limit of 0.08, and roughly the BAC of a cranberry sauce left out on the porch since noon.",
            "## The route",
            "FHP says it happened around 11:14 p.m. on Thursday, Nov. 26, on westbound State Road 400 near Interstate 275. If that stretch sounds familiar, it should: SR 400 is the official name for I-4, the highway Floridians already treat like a contact sport.",
            "Troopers say the driver veered off the road and hit multiple traffic barrels and a construction zone sign. That alone would have been a bad night. But according to FOX 13, he kept going westbound, deeper into the work zone.",
            "There, troopers say, the Challenger hit a pallet of paint, then construction equipment, then a large concrete slab. The car came to rest on top of the slab. Not next to it. On it. Like a muscle car on a museum pedestal, which, to be fair, is the only way most of us will ever see a Challenger sit still on I-4.",
            "## The cleanup",
            "The paint went everywhere. ABC7 Sarasota reported it spilled across the roadway, and FOX 13 says parts of the highway stayed closed until about 3 a.m. Friday while crews worked to remove it.",
            "So while the rest of Tampa Bay was setting alarms for Black Friday doorbusters, a road crew was out there with the world's least festive art-restoration project. Somewhere, a construction foreman is filling out a form that asks, \"Describe the incident,\" and simply writing \"paint.\"",
            "No injuries were mentioned in the reports. The concrete slab is expected to make a full recovery.",
            "## The charges",
            "Hillsborough County jail records show he was booked into the Orient Road Jail early Friday morning, according to FOX 13. He faces a charge of DUI with property damage or personal injury, plus refusing to submit to testing.",
            "Under Florida law, a BAC of 0.15 or higher triggers tougher DUI penalties than a standard first offense, including higher fines. And under the state's implied consent law, refusing a breath, blood or urine test can cost a driver their license, separate from whatever happens with the DUI itself.",
            "## What happens next",
            "The reports did not mention a bond amount or a court date. Like everyone charged with a crime, he is presumed innocent until proven guilty in court. The paint, sadly, has already been convicted of being on the highway, and it did not even get a lawyer.",
            "The lesson, as always, is simple: if you've had a few on Thanksgiving, call a ride. The only thing anyone should be dragging across a road on Thanksgiving night is a leftover plate to the neighbor's house.",
        ],
        "sources": [
            ("FOX 13 Tampa Bay", "https://www.fox13news.com/news/florida-man-accused-dui-crash-paint-tampa-construction-zone-fhp"),
            ("ABC7 Sarasota (mysuncoast.com)", "https://www.mysuncoast.com/2026/11/28/accused-drunk-driver-crashes-into-i-4-construction-zone-tampa/"),
            ("WFLA News Channel 8", "https://www.wfla.com/news/hillsborough-county/dui-driver-crashes-into-highway-construction-zone-in-tampa-splattering-paint-everywhere-fhp/"),
        ],
    },
    {
        "slug": "idaho-turkey-tom-gobblesworth-charged-trespassing-ada-county-jail",
        "title": "Idaho Turkey Charged With Trespassing at Ada County Jail on Thanksgiving",
        "dek": "His name is Tom Gobblesworth. He got footprints and a mug shot, and he skipped dinner, in the good way.",
        "category": "Across America",
        "state": "Idaho",
        "location": "Boise, Idaho",
        "date": "2026-11-28",
        "emoji": "🦃",
        "color": "#92400e",
        "image_prompt": "Photorealistic, over-the-top scene inside a bright county jail booking area: a plump, proud wild turkey standing on a booking counter in front of a height-chart wall for a mug shot, chest puffed out, a camera flash going off, a fictional deputy in a tan uniform gently pressing one scaly turkey foot onto an ink pad while a second fictional deputy tries hard not to laugh, a single feather floating in the air, a tiny paper Thanksgiving pilgrim hat on the counter, fluorescent light with a warm cinematic grade, news-photo look, invented fictional people only, no logos, no readable text, height chart has only blank lines",
        "quick": "The Ada County Sheriff's Office in Boise, Idaho, says a turkey stopped by the jail's booking team on Thanksgiving Day, Nov. 26, and was charged with trespassing. In a Facebook post, the sheriff's office named the bird Tom Gobblesworth, and a CNN Newsource report says he got prints of his scaly feet and a mug shot. No humans were arrested, and the turkey appears to have avoided the dinner table.",
        "body": [
            "Every Thanksgiving, millions of turkeys face the same grim fate. One Idaho bird looked at his options, saw the oven on one side and the county jail on the other, and chose the jail. Honestly? Smart.",
            "The Ada County Sheriff's Office in Boise says a turkey stopped by the jail's booking team on Thanksgiving Day and was charged with trespassing. The sheriff's office even gave the suspect a name in its Facebook post: Tom Gobblesworth.",
            "## The booking",
            "According to a CNN Newsource report carried by KOLD and WOWT, the visit came on Thursday, Nov. 26. There was no gravy, no stuffing and no cranberry sauce, the report says. Just prints of his scaly feet and a mug shot.",
            "Picture the paperwork. Height: about knee-high. Weight: holiday-adjacent. Distinguishing marks: wattle. Known associates: the rest of the flock, who are presumably laying low.",
            "KBOI, the CBS station in Boise, shared a photo of Tom courtesy of the sheriff's office and noted the turkey apparently tried to dodge Thanksgiving dinner. The sheriff's office used the moment to wish everyone a happy Thanksgiving.",
            "## Florida takes notes",
            "Down here, a jail visit on a holiday usually involves somebody's brother-in-law and a disagreement over a football game. Florida has also had its share of animals with a criminal streak, from gators that let themselves into garages to the occasional pig on the interstate. But a turkey walking into a jail, on Thanksgiving, and walking back out with a nickname? That is a level of holiday instinct we can only respect.",
            "## What happens next",
            "None of the reports said what became of Tom after booking, and none mentioned a court date. We would like to formally request that he be released on his own recognizance, and that the judge consider the circumstances: it was Thanksgiving, and he was running for his life.",
            "As with any suspect, Tom is presumed innocent. Of trespassing, anyway. Of being delicious, the jury is permanently out.",
        ],
        "sources": [
            ("KBOI / CBS2 Idaho News", "https://idahonews.com/news/local/turkey-makes-surprise-visit-to-ada-county-jail-sheriffs-office-says"),
            ("KOLD (CNN Newsource)", "https://www.kold.com/2026/11/28/trespassing-turkey-booked-jail/"),
            ("WOWT (CNN Newsource)", "https://www.wowt.com/2026/11/28/trespassing-turkey-booked-jail/"),
        ],
    },
    {
        "slug": "polk-county-detainee-corkscrew-inside-colon",
        "title": "Florida Man Shows Up to Polk County Booking With a Corkscrew Inside His Colon",
        "dek": "He told deputies it had been in there for a year. A laxative did not change its mind.",
        "category": "Florida Man",
        "location": "Polk County",
        "date": "2026-11-28",
        "emoji": "🍷",
        "color": "#7f1d1d",
        "image_prompt": "Photorealistic, over-the-top scene inside a brightly lit Central Florida county jail intake room: two fictional deputies in green uniforms leaning in with wide eyes and raised eyebrows toward a glowing medical X-ray light box on the wall that shows a cartoonishly large, clearly visible metal wine corkscrew silhouette, a fictional nurse in scrubs holding a giant bottle of laxative tablets like a trophy, a lonely unopened wine bottle sitting on the intake counter as if waiting for its partner, fluorescent light with a cinematic teal-and-orange grade, news-photo look, invented fictional people only, no faces of real people, no logos, no readable text",
        "quick": "Polk County Sheriff Grady Judd said in a Friday morning video that a man arrived for booking at the county jail with a corkscrew inside his colon. According to WFLA, the man told deputies it had been there for a year and said he was not in pain. Deputies took him to a hospital, where a laxative did not work, and he was moved to the jail's medical dorm with the corkscrew still inside.",
        "body": [
            "Florida has seen people try to sneak a lot of things into jail. Phones. Pills. In one famous Polk County case, an entire thermos. But this week's booking brought a new item to the inventory, and it came with no wine.",
            "Sheriff Grady Judd says a man showed up to the Polk County Jail with a corkscrew inside his colon. Not in his pocket. Not in his shoe. In his colon. And, by his own account, it had been living there for about a year.",
            "## The booking",
            "Judd shared the news in a social media video on Friday morning, Nov. 27, as part of his regular morning briefing, according to WFLA. The sheriff referred to the man only by his first name, and his full name and the charges that brought him to jail have not been released.",
            "WFLA reports the man told deputies the corkscrew had been \"in his system\" for a year. He also told them he was not in pain, which is either a medical miracle or the most Florida sentence ever spoken.",
            "How it got there, the reports do not say. That is probably for the best. Some mysteries are better left in the evidence room. Or, in this case, not in the evidence room.",
            "## The treatment plan",
            "Deputies did what any reasonable person would do: they took him to the hospital. According to WFLA, the plan there was a laxative. The laxative, sadly, did not get the job done.",
            "So deputies brought him back to the medical dorm at the jail. As of WFLA's report, the corkscrew was still inside him.",
            "The sheriff, never one to skip a punchline, had a short summary of the situation: \"We can't get it out; he didn't want it out.\" He also noted that the man did not even bring a bottle of wine, and joked about the corkscrew's route in, describing it as going north in the southbound lane.",
            "## Polk County's greatest hits",
            "If this all sounds familiar, it is because Polk County has a track record. A few years back, Judd went viral describing a man who allegedly tried to smuggle a full-size thermos into the same jail by hiding it in his body. The sheriff called that hiding place the exit ramp, and the internet never forgot.",
            "The corkscrew is smaller than a thermos. It is also pointier. Doctors everywhere would like you to know that neither one is a good idea, and that a corkscrew belongs in a kitchen drawer, next to the bottle opener and the takeout menus.",
            "## What happens next",
            "The sheriff's office has not said whether surgery will be needed, and no new charges related to the corkscrew have been reported. The man's original charges have not been released either. Whatever brought him to jail, he is presumed innocent until proven guilty. The corkscrew, meanwhile, appears to be serving a life sentence.",
        ],
        "sources": [
            ("WFLA News Channel 8", "https://www.wfla.com/news/polk-county/all-screwed-up-polk-county-detainee-arrives-with-corkscrew-inside-colon/"),
            ("WFLA via Yahoo News", "https://www.yahoo.com/news/articles/screwed-polk-county-detainee-arrives-204720897.html"),
        ],
    },
    {
        "slug": "deland-teen-revs-chainsaw-at-mom-over-xbox",
        "title": "Florida Teen Allegedly Revs a Chainsaw at His Mom After She Takes Away His Xbox",
        "dek": "Deputies say she filmed it. When she said she'd call the law, he said they wouldn't get there in time.",
        "category": "Florida Man",
        "location": "DeLand, Volusia County",
        "date": "2026-11-28",
        "emoji": "🎮",
        "color": "#166534",
        "image_prompt": "Photorealistic, over-the-top late-afternoon scene in front of a modest single-wide trailer in rural Central Florida with palm trees and Spanish moss: a green video game controller lying dramatically in the sandy front yard under a single beam of golden sunset light, a bright green chainsaw resting on a plastic lawn chair nearby like a villain taking a break, a fictional mother in a sun hat standing at the edge of the driveway holding up her phone to record, a sheriff's patrol car with flashing lights pulling up on the dirt road in the background, cinematic movie-still look, invented fictional adults only, no children shown, no logos, no readable text",
        "quick": "Volusia Sheriff's Office deputies say a 16-year-old DeLand boy revved a chainsaw in his mother's face and threatened her after she took away his Xbox around 5 p.m. on Saturday, Nov. 21. The mother recorded video on her phone and fled outside to wait for deputies. No one was hurt, and the teen was charged with aggravated assault with a deadly weapon.",
        "body": [
            "Every parent knows the moment. You take the game controller, the room goes quiet, and you brace for the slammed door. In DeLand, deputies say, the slammed door was skipped. The chainsaw was not.",
            "According to the Volusia Sheriff's Office, a 16-year-old boy grabbed a chainsaw, fired it up and revved it in his mother's face after she took away his Xbox. Nobody was hurt. Everybody, presumably, needs a nap.",
            "## The argument",
            "Deputies say the mother called 911 around 5 p.m. on Saturday to report a disturbance at a home on Lingering Lane, News 6 reported. Sources told the station the fight started when she confiscated his Xbox, and it also involved cosmetics the teen had hidden from her.",
            "Things then went from grounded to horror movie. According to the arrest affidavit, as reported by News 6, the teen picked up a nearby chainsaw, turned it on and revved it in her face while threatening to kill her. News4JAX reported he also chased her and threatened to harm the family pets.",
            "## The video",
            "The mother did what modern Floridians do in a crisis: she hit record. Deputies say her cellphone video shows the teen holding a green chainsaw and revving it again and again.",
            "When she told him she was calling law enforcement, he answered, according to the affidavit: \"They won't get here in time.\" It was meant as a threat. It plays more like a trailer for a movie nobody should make.",
            "She left the trailer and waited outside for deputies, telling investigators she feared for her life.",
            "## What he told deputies",
            "Deputies say the teen admitted he picked up the chainsaw to scare his mother, acknowledged chasing her and said he wanted to \"beat\" her. No injuries were reported.",
            "Mock-serious public service announcement: screen time limits are not a matter for power tools. If you need to settle a dispute over a video game, the approved Florida methods are sulking, slamming a door, or negotiating for 15 more minutes like everybody else.",
            "## The charge",
            "The teen was charged with one count of aggravated assault with a deadly weapon without intent to kill, a third-degree felony, according to News 6. For an adult, that kind of felony can carry up to five years in Florida prison, though cases involving minors usually go through the juvenile system. He was taken to the Volusia Sheriff's Office Family Resource Center.",
            "Because he is a minor, his name has not been released, and we would not print it anyway. He is presumed innocent until proven guilty. If there is any justice, the chainsaw is grounded, too.",
        ],
        "sources": [
            ("News 6 WKMG (ClickOrlando)", "https://www.clickorlando.com/news/local/2026/11/23/deland-teen-accused-of-revving-chainsaw-in-mothers-face-during-argument-over-xbox-hidden-cosmetics/"),
            ("News4JAX", "https://www.news4jax.com/news/local/2026/11/23/florida-teen-accused-of-chasing-mom-with-chainsaw-after-xbox-taken-away/"),
        ],
    },
    {
        "slug": "gainesville-man-776-candy-theft-100000-bail",
        "title": "Florida Man Allegedly Bags $776 of Candy in Two Trips. Judge Sets Bail at $100,000",
        "dek": "Police say the Circle K manager spotted him the next day at a Wawa. He has 51 prior convictions.",
        "category": "Florida Man",
        "location": "Gainesville, Alachua County",
        "date": "2026-11-28",
        "emoji": "🍬",
        "color": "#be185d",
        "image_prompt": "Photorealistic, over-the-top nighttime scene at a brightly lit Florida convenience store with palm trees outside: a fictional middle-aged man in a ball cap and flip-flops hurrying out the glass doors with an absurdly overstuffed shopping bag bursting with an avalanche of colorful unbranded candy bars, lollipops and gummy bears spilling onto the sidewalk behind him like a trail, a fictional store manager in a polo shirt pointing in disbelief from behind the counter, empty candy display boxes stacked on the shelves, cinematic neon glow, phone-snapshot news-photo look, invented fictional people only, no logos, no readable text",
        "quick": "Gainesville police say a 56-year-old man emptied boxes of candy into a bag at a Circle K on North Main Street on Nov. 23 and again on Nov. 24, walking out without paying for about $776 worth. The store manager found him at a nearby Wawa on Nov. 25, and police arrested him on a grand theft charge. A judge set his bail at $100,000, citing a record of 51 prior convictions.",
        "body": [
            "Halloween is over. Somebody apparently did not get the memo.",
            "Gainesville police say a 56-year-old man walked into the same Circle K two days in a row, poured boxes of candy into a bag and walked out without paying. The alleged haul: $776.33 worth of sweets, according to the Alachua Chronicle. That is not a sweet tooth. That is a full set of dentures' worth of trouble.",
            "## The candy run",
            "According to the arrest report, as reported by the Alachua Chronicle, the man went into the Circle K at 1515 N. Main Street on Nov. 23, emptied several boxes of candy into a bag and left. On Nov. 24, police say, he came back and did it again.",
            "Without discounts, the candy rang up at $952.40, the Chronicle reported. With discounts, $776.33. Either way, it is more candy than most people buy in a year, and well past the $750 line where theft becomes grand theft in Florida.",
            "## The Wawa encounter",
            "Here is where it gets very Florida. On Nov. 25, the Circle K manager happened to spot the man at a Wawa on NW 13th Street, according to the report. Rival convenience store, same suspect. An officer who had reviewed the Circle K video recognized him, police said.",
            "The man denied stealing from the Circle K, the Chronicle reported. He was arrested and charged with grand theft.",
            "Mock-serious reminder: if you are going to allegedly clean out one gas station's candy aisle, perhaps do not do your next round of shopping in the same town while the manager is out running errands.",
            "## The bail",
            "Judge Robert Groeb set bail at $100,000. That is roughly 129 times the value of the candy.",
            "The reason is the man's record. The Chronicle reported he has 26 non-violent felony convictions and 25 non-violent misdemeanor convictions, has been sent to state prison nine times, and was most recently released on Oct. 21. Judges tend to notice numbers like that.",
            "## What happens next",
            "In Florida, grand theft of property worth $750 to $20,000 is a third-degree felony that can bring up to five years in prison. The case now heads into the Alachua County court system.",
            "He is presumed innocent until proven guilty. The candy aisle, we assume, is breathing easier.",
        ],
        "sources": [
            ("Alachua Chronicle", "https://alachuachronicle.com/gainesville-man-with-51-convictions-arrested-for-stealing-over-770-of-candy-from-convenience-store/"),
        ],
    },
    {
        "slug": "colorado-man-traps-waymos-with-cones-eggs-them",
        "title": "Colorado Man Allegedly Traps Waymo Robotaxis With Traffic Cones, Then Eggs Them",
        "dek": "Waymo's investigator counted 30 incidents in Denver. Prosecutors say it's a civil matter, for now.",
        "category": "Across America",
        "state": "Colorado",
        "location": "Denver, Colorado",
        "date": "2026-11-28",
        "emoji": "🥚",
        "color": "#0e7490",
        "image_prompt": "Photorealistic, over-the-top nighttime scene on a downtown Denver street with the Rocky Mountains faintly silhouetted in the distance: a sleek white self-driving electric robotaxi with a rooftop sensor dome sitting completely surrounded by a perfect ring of bright orange traffic cones, egg yolk dripping comically down its windshield and sensors, a fictional man in a hoodie leaning out of a silver compact sedan mid-throw with an egg frozen in the air, a carton of eggs on the passenger seat, streetlights glinting off the wet pavement, cinematic movie-still look, invented fictional people only, no brand logos, no readable text",
        "quick": "A Denver Police report says a man repeatedly stopped his car in front of Waymo robotaxis, boxed them in with orange traffic cones and pelted them with eggs before driving off. Waymo's investigator counted 30 incidents and brought seven to police. The Denver District Attorney's Office declined to file criminal charges, calling it a civil matter, though it said it is working with the City Attorney's Office to make the behavior stop.",
        "body": [
            "For years, the robots were supposed to take over. Nobody told them about a guy in Denver with a carton of eggs and a trunk full of traffic cones.",
            "According to a Denver Police report, a man has found a low-tech way to stop Waymo's high-tech robotaxis cold: block them, cone them, egg them, leave. Florida, for once, can only watch and take notes.",
            "## The method",
            "Here is how it allegedly works, according to the report as described by 9News and Electrek. The man stops his car in front of a Waymo, and the driverless car, being polite, stops too. He then pulls orange traffic cones out of his trunk and arranges them around the robotaxi so it cannot drive away.",
            "Then come the eggs. Sometimes, police say, he throws them from the driver's seat. Sometimes he gets out to do it. Then he drives off and leaves the robot sitting in its little cone jail, dripping.",
            "It is a crime with a certain old-school charm. Picture Wile E. Coyote, if Wile E. Coyote had a fleet rental and a grocery list.",
            "## The count",
            "Waymo's investigator recorded 30 incidents, 9News reported, and brought seven of them to police. Electrek says the car involved was a silver Toyota Corolla registered to a company that leases fleet vehicles to rideshare drivers. Waymo takes egged vehicles out of service for professional cleaning, which Electrek put at about $2,000. No permanent damage was reported.",
            "The man has not been identified publicly, and no motive has been reported.",
            "## The robots' revenge (not yet)",
            "Denver's robotaxis have had a rough fall. Waymo launched in the city in September, and the Denver Gazette reported in October that riders were already filming eggs splattering their windshields.",
            "Electrek, citing The New York Times, reports that the Denver District Attorney's Office declined to file criminal charges and called it a civil matter. A DA spokesperson told 9News the office is collecting evidence on potential damage and will work with the City Attorney's Office to find the right legal tool to make the behavior stop.",
            "## What happens next",
            "For now, no charges, no arrest and no name. The man is presumed innocent, and the case may end up in civil court instead of criminal court.",
            "As for the robotaxis, their best defense may be the simplest one: learn to drive around a traffic cone. Florida drivers do it every day on I-4, and nobody gives them a medal either.",
        ],
        "sources": [
            ("Electrek", "https://electrek.co/2026/11/26/denver-man-cones-eggs-waymo-robotaxis/"),
            ("9News via Yahoo News", "https://www.yahoo.com/news/us/articles/man-trapped-egged-waymo-vehicles-230718562.html"),
            ("The Denver Gazette", "https://www.denvergazette.com/2026/10/18/denver-waymos-are-being-egged/"),
        ],
    },
    {
        "slug": "ohio-man-power-saw-flock-cameras-nine-felonies",
        "title": "Ohio Man Allegedly Takes a Power Saw to 3 of His Town's 8 License Plate Cameras",
        "dek": "Police in Louisville, Ohio, say the cameras came down on two different nights. Now he faces 9 felony counts.",
        "category": "Across America",
        "state": "Ohio",
        "location": "Louisville, Ohio",
        "date": "2026-11-28",
        "emoji": "🪚",
        "color": "#78350f",
        "image_prompt": "Photorealistic, over-the-top night scene in a small Midwestern town: a tall gray roadside pole with a boxy license-plate-reader camera on top toppling over in slow motion, sawdust and sparks flying, a fictional man in a dark hoodie and work gloves standing at the base with a cordless power saw raised triumphantly, a quiet park with a swing set and an empty two-lane road under amber streetlights behind him, two more fallen camera poles lying in the grass in the distance, cinematic movie-still look with dramatic backlighting, invented fictional people only, no logos, no readable text",
        "quick": "Police in Louisville, Ohio, say a 27-year-old man used a power saw to cut down three of the city's eight Flock license plate cameras, one on the night of Aug. 22 and two on the night of Sept. 21. He was charged Nov. 18 with nine felony counts, including disrupting public services, possessing criminal tools and vandalism, plus misdemeanor trespass counts. He was released on bond and has not been convicted.",
        "body": [
            "Some people write a letter to the editor. Some people speak at the city council meeting. And some people, police in Louisville, Ohio, say, bring a power saw.",
            "Police say a 27-year-old man cut down three of the small city's eight Flock license plate cameras. That is 37.5 percent of the town's camera network, gone, one cut at a time. Florida has seen a lot of things, but this is a level of commitment usually reserved for hurricane prep.",
            "## The nights in question",
            "According to The Repository in Canton, the first camera came down on the night of Aug. 22. Two more were cut on the night of Sept. 21.",
            "The cameras stood at Metzger Park, in the 800 block of North Nickelplate Avenue and at California Avenue and West Reno Drive. Police say he trespassed on private property to reach the last two.",
            "The Repository credited Detective Zachary Clark with the investigation. How the man was identified has not been reported.",
            "## The charges",
            "Charges were filed Nov. 18 in Canton Municipal Court, according to Backfire News, which reviewed the court docket. He faces three counts each of disrupting public services, possessing criminal tools and vandalism, all felonies, plus three misdemeanor counts of criminal trespass.",
            "That is nine felonies for three cameras. Do the math and that is three felonies per pole, which seems like a lot until you remember that each one took a saw, a ladder of bad decisions and a dark night.",
            "## The bigger fight",
            "Flock cameras, which read license plates and help police track vehicles, have become a flashpoint across the country, with critics raising privacy concerns. Louisville's police chief, Rachel Carosello, acknowledged as much to The Repository: \"I know there is a lot of controversy out there on these cameras.\" She said the destroyed cameras are being replaced. No motive has been stated in the case.",
            "## What happens next",
            "Backfire News reported he was arrested on a warrant Nov. 19, released on bond, and arraigned Nov. 23, with a status conference set for Nov. 25. No defense attorney was listed on the docket.",
            "These are accusations, and he is presumed innocent until proven guilty. The cameras, for their part, are coming back. Somebody may want to keep an eye on them.",
        ],
        "sources": [
            ("The Repository via Yahoo News", "https://www.yahoo.com/news/articles/louisville-man-accused-using-power-210042677.html"),
            ("Backfire News via Yahoo News", "https://www.yahoo.com/news/us/articles/louisville-ohio-man-took-power-190000030.html"),
        ],
    },
    {
        "slug": "bartow-felon-taser-flees-traffic-stop-posted-gun-photo",
        "title": "Florida Man Allegedly Runs From a Bartow Traffic Stop, Takes a Taser Below the Belt, Keeps Running",
        "dek": "Deputies say the 21-year-old felon had also posted a photo of himself with a gun online. Sheriff Grady Judd had thoughts.",
        "category": "Florida Man",
        "location": "Bartow, Polk County",
        "date": "2026-11-27",
        "emoji": "⚡",
        "color": "#1e3a8a",
        "image_prompt": "Photorealistic, over-the-top dusk scene on the edge of a Central Florida highway near a scrubby field and a line of pine woods: a fictional young man in a white tank top and basketball shorts sprinting full speed toward the trees, mid-stride and wincing comically, while a fictional sheriff's deputy in a green uniform stands back by a parked sedan with a yellow stun device extended and two thin wires trailing through the air, a second deputy jogging after him, a small temporary paper license plate dangling crookedly from the sedan's bumper, warm orange sunset light, cinematic news-photo look, invented fictional people only, no logos, no readable text",
        "quick": "Polk County deputies say a 21-year-old Bartow man ran from a Nov. 17 traffic stop that started over a badly attached temporary tag, got hit by a Taser in the groin, got back up and kept running before he was caught. Deputies say they found two guns in the car, one reported stolen, and the sheriff says the man, a convicted felon, had posted a photo of himself with a gun online. He faces 10 charges.",
        "body": [
            "Some traffic stops end with a warning. Some end with a ticket. And some, in Polk County, end with a sheriff's press conference and a Thanksgiving roast.",
            "This one started with a temporary license plate that, according to the Polk County Sheriff's Office, simply wasn't attached properly. It ended with 10 charges, a trip to the hospital for medical clearance and a Taser shot to the one place nobody wants a Taser shot.",
            "## The stop",
            "According to the arrest affidavit, as reported by FOX 13, deputies pulled over a Toyota sedan near U.S. Highway 60 and Flamingo Drive in Bartow on Nov. 17 over that loose temporary tag. A deputy said he smelled marijuana, then saw the front-seat passenger, a 21-year-old Bartow man, trying to empty a small baggie of something green and leafy.",
            "Deputies told him to step out. Instead, deputies say, he pulled the oldest trick in the book: he pointed off into the distance and asked what happened over there. The deputy looked. The man ran.",
            "It is the classic look-over-there move. It works in cartoons. It works on toddlers. It works, briefly, on deputies, which is not the same thing as working.",
            "## The chase (and the Taser)",
            "Deputies say he ran east toward a field along Highway 60, then turned north into the woods. A deputy fired a Taser. The first cartridge missed. The second, according to the affidavit, hit him in the testicles and he went down.",
            "Then, deputies say, he got back up and kept running. Florida has produced a lot of determined men over the years, but this is a special kind of commitment.",
            "Deputies eventually caught him. The affidavit says he fought the handcuffs and struck a deputy on the head hard enough to knock the deputy's hat off.",
            "## What was in the car",
            "Back at the Toyota, deputies say they found less than 20 grams of marijuana and a duffel bag behind the driver's seat holding two guns: a 9 mm pistol reported stolen in Winter Haven on Aug. 21, and an AR-style pistol with an extended magazine. Detectives were still checking whether the second gun was stolen, too.",
            "Here's the problem, according to the sheriff's office: the man already has a record, including an August 2024 conviction for possession of ammunition by a convicted felon. In Florida, a felon possessing a firearm is generally a second-degree felony that can bring up to 15 years in prison.",
            "Asked why he ran, deputies say, he told them he figured he was headed to state prison anyway and decided to give it a try. Points for honesty. Fewer points for the plan.",
            "## The sheriff weighs in",
            "Sheriff Grady Judd said the man had posted a photo online of himself pointing a gun with another firearm in his lap, and wondered aloud how a convicted felon decides that is a good idea. Then he served up a holiday message, telling the man he was \"gonna be eating turkey off a square loaf.\" (That's jail food, for the uninitiated.)",
            "## The charges",
            "He faces 10 charges, including two counts of possession of a firearm by a convicted felon, grand theft of a firearm, battery on a law enforcement officer, resisting an officer with violence, possession of 20 grams or less of cannabis, possession of drug paraphernalia and attempted tampering with evidence. No bond or court date was reported.",
            "So the lesson, once again: attach your temporary tag, don't post gun selfies if you're a felon, and if a deputy is holding a Taser, the woods are not as far away as they look. He is presumed innocent until proven guilty, though he may want to sit down for a while either way.",
        ],
        "sources": [
            ("FOX 13 Tampa Bay", "https://www.fox13news.com/news/bartow-felon-tased-fleeing-traffic-stop"),
        ],
    },
    {
        "slug": "port-st-lucie-man-ai-voice-clone-streamer-n3on-crypto-scam-sentenced",
        "title": "Florida Man Gets Nearly 4 Years for Using an AI Clone of a Famous Streamer's Voice to Score $260,000 in Crypto",
        "dek": "He signed deals in Kick star N3on's name and sent a fake voice memo as proof. The meme coin crew paid up.",
        "category": "Florida Man",
        "location": "Port St. Lucie, St. Lucie County",
        "date": "2026-11-27",
        "emoji": "🤖",
        "color": "#4c1d95",
        "image_prompt": "Photorealistic, over-the-top late-night scene in a cluttered Port St. Lucie spare bedroom lit by neon purple and green gaming lights: a fictional man in his thirties wearing an oversized hoodie and flashy gold chains hunched over a microphone and a laptop showing glowing, abstract audio waveforms, a cardboard cutout of a generic faceless streamer silhouette propped beside him like a co-conspirator, piles of cartoonish golden coins with no symbols spilling off the desk, a palm tree visible through the window under a full moon, and the faint red-and-blue glow of approaching police lights on the blinds, cinematic movie-still look, invented fictional people only, no logos, no readable text",
        "quick": "A 36-year-old Port St. Lucie man was sentenced to 47 months in federal prison after prosecutors say he posed as Kick streamer N3on, signed deals in his name and sent an AI-generated recording of the streamer's voice to the organizers of a meme coin project. They sent about $260,000 in cryptocurrency to accounts he controlled. He pleaded guilty to money laundering and aggravated identity theft, and the U.S. Attorney's Office in South Florida announced the sentence on Nov. 24.",
        "body": [
            "Once upon a time, a Florida con man needed a fake mustache and a good accent. Now he just needs a laptop, a famous voice he doesn't own and a group of crypto investors who really, really want a celebrity endorsement.",
            "Federal prosecutors say a 36-year-old Port St. Lucie man had all three. It worked to the tune of about $260,000. Then it worked out to 47 months in federal prison.",
            "## The voice",
            "According to the U.S. Attorney's Office for the Southern District of Florida, as reported by Decrypt and Dexerto, the man set up online accounts made to look like they belonged to N3on, a popular streamer on the platform Kick, and his representatives.",
            "Posing as the streamer's camp, he reached out to the organizers of a cryptocurrency meme coin project. Prosecutors say he signed agreements using N3on's identity. And when the organizers wanted proof, he sent them an AI-generated recording that mimicked the streamer's voice and confirmed he was on board.",
            "Mock-serious reminder to anyone in crypto: if your big-name endorsement arrives as a voice memo from someone you've never met, it's possible you are not, in fact, partnering with a celebrity.",
            "## The money",
            "Believing the deal was real, prosecutors say, the organizers sent about $260,000 in cryptocurrency to accounts the man controlled. He then converted a big chunk of it into U.S. dollars through transactions designed to hide where the money came from and who owned it, and spent it on himself. The press release did not name the meme coin project.",
            "Acting U.S. Attorney Yara Lorenzo Klukas said the man \"exploited artificial intelligence to manipulate the trust of unsuspecting victims.\" The FBI's Miami field office investigated.",
            "## The sentence",
            "The man pleaded guilty to money laundering and aggravated identity theft. U.S. District Judge Melissa Damian sentenced him to 47 months in federal prison and ordered him to pay restitution to the victims. Prosecutors announced the sentence on Nov. 24.",
            "For context, aggravated identity theft is the federal charge that comes with a mandatory two years tacked on to the sentence for the underlying crime, and money laundering can carry up to 20 years. In other words, borrowing someone else's identity is one of the more expensive things you can do with a microphone.",
            "## Why it matters",
            "AI voice cloning used to be a party trick. Now it's showing up in courtrooms. Scammers have used fake voices of grandkids, bosses and bank officers to talk people out of money, and this case adds a new twist: a fake influencer endorsing a coin built on hype.",
            "If you're ever offered a deal on the strength of a celebrity's voice note, call the celebrity's real people. Not the number in the voice note. The real ones.",
            "## What's next",
            "He heads to federal prison, where the only streaming will be the water from the sink. His case is closed with a guilty plea, so the jokes here are aimed at the plan, not a pending trial. And N3on, for the record, never signed anything. His voice just got a side gig without him.",
        ],
        "sources": [
            ("Decrypt", "https://decrypt.co/383941/florida-man-jailed-for-using-ai-to-pose-as-streamer-n3on-in-260k-crypto-scam"),
            ("Dexerto", "https://www.dexerto.com/kick/florida-man-sentenced-to-nearly-4-years-after-impersonating-n3on-in-260k-ai-voice-scam-3431117/"),
        ],
    },
    {
        "slug": "plant-city-content-creator-poached-buck-posted-video",
        "title": "Florida Man Allegedly Poaches an 8-Point Buck, Then Posts the Video Online",
        "dek": "FWC says the Plant City content creator reported the deer as a public-land harvest. His own footage had other ideas.",
        "category": "Florida Man",
        "location": "Sumter County",
        "date": "2026-11-27",
        "emoji": "🦌",
        "color": "#78350f",
        "image_prompt": "Photorealistic, over-the-top phone-snapshot scene in a sunny Central Florida pasture with a barbed-wire fence and a hand-painted no-trespassing style sign with no readable text: a grinning fictional man in camouflage and a backwards cap holding a selfie stick with a phone, posing proudly beside a cartoonishly large antler rack resting on a hay bale, completely unaware that two fictional wildlife officers in tan uniforms are standing right behind him with arms crossed and eyebrows raised, a ring light clipped to the fence post, palm trees and oak hammocks in the distance, vivid colors, news-photo look, invented fictional people only, no logos, no readable text",
        "quick": "The Florida Fish and Wildlife Conservation Commission says a 41-year-old Plant City content creator harvested an eight-point buck while trespassing on private property in Sumter County, then filed a harvest report claiming he took it legally on public land. Officers got a tip on Oct. 26, reviewed a video he had posted of himself with the deer, and charged him on Nov. 20 with armed trespass and providing false information.",
        "body": [
            "There are two golden rules of getting away with something. Rule one: don't do it. Rule two, for people who skipped rule one: whatever you do, don't film it and post it for the whole internet.",
            "The Florida Fish and Wildlife Conservation Commission says a 41-year-old Plant City man who makes content online went zero for two.",
            "## The buck",
            "According to an FWC news release, officers received information on Oct. 26 that the man had illegally harvested a male white-tailed deer with eight antler points. The problem, FWC says, was where he got it: on private property in Sumter County, where he was allegedly trespassing.",
            "The man then posted a video of himself with the eight-point buck online. Which, to be fair, is what content creators do. It is also what investigators love.",
            "## The paperwork",
            "In Florida, hunters have to log a deer harvest before moving the animal and report it within 24 hours, no matter where it was taken. FWC says the man did file a harvest report. He just allegedly filled it out with a little creative writing, saying the buck was legally taken on public land.",
            "Officers reviewed the video and investigated. FWC says that work backed up the original tip and turned up additional evidence showing the deer was not harvested where he reported. The agency did not spell out what that evidence was, but it is safe to say the video did not help his case.",
            "Mock-serious note to every aspiring outdoors influencer: the comment section is not the only audience. Sometimes the people watching have badges.",
            "## The charges",
            "On Nov. 20, FWC officers charged the man with trespass on property other than a structure or conveyance while armed with a firearm, and providing false information. The agency describes it as one felony and one misdemeanor. In Florida, trespassing on land while armed is generally a third-degree felony, which carries up to five years in prison. FWC says a warrant was issued and he was taken to jail without incident. No bond or court date was listed.",
            "FWC Lt. Michael Rice did not hold back, calling the alleged trespassing, false records and video \"a serious lack of judgement and blatant disregard for the law.\" He added that the agency will keep holding violators accountable.",
            "## Why it matters",
            "Florida's hunting rules aren't just red tape. Harvest reports help wildlife managers track deer numbers, and landowners have the right to decide who hunts on their property. Lying on the form undercuts both, which is why FWC treats it as a crime and not a typo.",
            "So the buck is no longer on the hoof, the video is evidence and the man's next post may need to be a court calendar. He is presumed innocent until proven guilty. But if he is looking for content, he certainly has some now.",
        ],
        "sources": [
            ("Florida Fish and Wildlife Conservation Commission", "https://myfwc.com/news/all-news/poaching-arrest-1126/"),
            ("WFLA", "https://www.wfla.com/news/hillsborough-county/plant-city-content-creator-accused-of-illegally-harvesting-8-point-buck-on-private-property/"),
        ],
    },
    {
        "slug": "north-fort-myers-woman-license-suspended-nebraska-plate-camera-ticket",
        "title": "Florida Woman Loses Her License Over a Miami-Dade Camera Ticket for a Nebraska Plate That Expired in 2003",
        "dek": "She hadn't been to Miami-Dade in nearly 20 years and has never been to Nebraska. The camera didn't care.",
        "category": "Florida Woman",
        "location": "North Fort Myers, Lee County",
        "date": "2026-11-27",
        "emoji": "📸",
        "color": "#7c2d12",
        "image_prompt": "Photorealistic, over-the-top scene in a sunny Southwest Florida kitchen: a bewildered fictional middle-aged woman in a sundress holding up a single sheet of paper in one hand and a phone in the other, mouth open in disbelief, while through the window behind her a giant, comically oversized traffic camera on a pole peers in at her like a nosy neighbor, a dusty vintage license plate with no readable text and a cornfield sticker sitting on the counter like evidence, palm trees outside, bright vivid colors, cinematic movie-still look, invented fictional people only, no logos, no readable text",
        "quick": "A North Fort Myers woman learned in September 2026 that her driver's license was suspended over an unpaid 2025 school-zone speeding ticket from a Miami-Dade camera. The citation listed a Nebraska plate that expired in 2003; she says she hasn't been to Miami-Dade in nearly 20 years and has never been to Nebraska. The Miami-Dade Sheriff's Office blamed a vendor error, and the ticket was dismissed, but she spent weeks unable to drive and still had to pay to get her license back.",
        "body": [
            "Florida has a lot of ways to lose your driver's license. Racing on I-75. Driving a golf cart through a Publix. Doing donuts in a Waffle House parking lot. But a North Fort Myers woman found a brand-new one: getting a speeding ticket in a county you haven't visited in nearly two decades, for a car from a state you've never been to.",
            "Her husband found out first. In September 2026 he tried to renew the plates on their vehicle and was told her license was suspended, according to WBBH. She got the news by phone, which is not how anyone wants to learn they're a wanted driver.",
            "## The mystery ticket",
            "When she got a copy of the citation, things got stranger. It was a 2025 school-zone speeding violation from Miami-Dade County, recorded by a camera, not an officer. And the plate on the ticket? A Nebraska tag that expired in 2003.",
            "She told WBBH she has never been to Nebraska and doesn't know anyone from there. She also hadn't been to Miami-Dade in nearly 20 years. Experts agree: it is very difficult to speed through a school zone from 150 miles away.",
            "## How the ticket found her",
            "Because the ticket went unpaid, the process ground forward on its own. Guessing Headlights, citing Florida law, explained that unpaid camera tickets lead to mailed notices, then a formal citation, and eventually a notice to the state that can trigger a license suspension. Nobody in that chain, apparently, stopped to ask why a Lee County woman was being blamed for a Nebraska car.",
            "The Miami-Dade Sheriff's Office later explained what went wrong. A spokesperson told WBBH it was a vendor user error: the vendor looked up a Florida license plate instead of the Nebraska one, sent it to the state motor vehicle agency, and the state sent back her information. The sheriff's office called it an isolated incident.",
            "## Weeks without wheels",
            "She filed a motion to get the ticket dismissed and her license reinstated, then waited. And waited. In Southwest Florida, where a trip to the grocery store can mean a 20-minute drive, she had to rely on other people for rides. \"By week 5 — it was no longer cute,\" she told WBBH.",
            "The ticket was eventually dismissed. But she still had to pay to get her license reinstated, according to both outlets, which is a bit like getting a refund on a sandwich you never ordered and then being charged for the napkin.",
            "## The bigger picture",
            "WBBH noted that camera tickets have caused other headaches in the region. Cape Coral's school-zone cameras generated more than 37,000 violation notices from August 2025 to June 2026, and more than 3,500 were dismissed. On Sanibel, a camera vendor refunded more than $130,000 after recording the wrong speeds.",
            "The moral: check your mail, double-check the plate on any ticket you get, and if a camera says you were speeding in a car from Nebraska, you are allowed to be suspicious. The robots are watching. They just aren't always reading carefully.",
        ],
        "sources": [
            ("WBBH Gulf Coast News", "https://www.gulfcoastnewsnow.com/article/florida-camera-ticket-error-miami-dade-lee-traffic/74524514"),
            ("Guessing Headlights (via Yahoo News)", "https://www.yahoo.com/news/us/articles/florida-woman-loses-her-license-140438902.html"),
        ],
    },
    {
        "slug": "tennessee-man-stolen-street-sweeper-90-mph",
        "title": "Tennessee Man Allegedly Takes a Stolen Street Sweeper for a 90 MPH Thanksgiving Spin",
        "dek": "Nothing says holiday spirit like a curb-cleaning truck doing double the speed limit at 12:30 a.m.",
        "category": "Across America",
        "state": "Tennessee",
        "location": "Mt. Juliet, Tennessee",
        "date": "2026-11-27",
        "emoji": "🧹",
        "color": "#ca8a04",
        "image_prompt": "Photorealistic, over-the-top nighttime dashcam-meets-movie-still scene on a dark suburban Tennessee highway: a small pickup-truck-based street sweeper with spinning round brushes throwing up sparks and a dramatic plume of dust as it rockets down the road with exaggerated motion blur, orange warning lights flashing, a police cruiser with blue lights far behind, fall trees and a gas station glowing in the background, cinematic lighting, vivid colors, the driver not visible, no people visible, no logos, no readable text",
        "quick": "Around 12:30 a.m. on Thanksgiving, Nov. 26, a Mt. Juliet, Tennessee, police officer spotted a pickup-based street sweeper going more than 90 mph in a 45 mph zone on Lebanon Road. The driver took off, the officer didn't chase, and a Wilson County deputy later spotted the sweeper heading toward Lebanon. Police say the sweeper had been stolen in Nashville; a 24-year-old La Vergne man faces felony evading and other charges.",
        "body": [
            "Florida has spent years as the undisputed champion of strange vehicles at strange speeds. Golf carts on the interstate. Lawn mowers at the drive-thru. Then Tennessee showed up on Thanksgiving morning and said: hold my brush.",
            "At about 12:30 a.m. on Thursday, Nov. 26, a Mt. Juliet police officer on Lebanon Road saw something nobody expects to see in the rearview mirror, or anywhere: a pickup truck-based street sweeper going more than 90 mph, according to WSMV, FOX 17 and Rutherford Source. The speed limit there is 45.",
            "## The getaway vehicle nobody picks",
            "Street sweepers are many things. Helpful. Loud. Slow, generally, by design. They are built to crawl along curbs eating leaves and bottle caps, not to compete in drag races. Driving one at 90 mph is like taking a Roomba to a NASCAR qualifier.",
            "The officer tried to pull it over, and the driver kept going, police said. Because of road conditions, the officer chose not to chase. Instead, Mt. Juliet police shared the vehicle's description with other agencies. Mock-serious note: there are not many pickup-based street sweepers out joyriding at half past midnight on Thanksgiving. It is not a hard vehicle to describe.",
            "## The second sighting",
            "Sure enough, a Wilson County Sheriff's deputy spotted the sweeper still on Lebanon Road, heading east toward Lebanon. This time the driver stopped, and Mt. Juliet officers took him into custody, according to the reports.",
            "That's when the story got better. Police say the sweeper had been stolen in Nashville. And the driver, a 24-year-old La Vergne man, was already wanted by Nashville authorities, with FOX 17 reporting a warrant for aggravated reckless endangerment from Metro Nashville police.",
            "## The charges",
            "He faces a felony evading charge, all three outlets reported. FOX 17 reported a theft charge as well; WSMV and Rutherford Source said the stolen-vehicle report led to additional charges without naming them. No bond or court date was reported.",
            "Mt. Juliet police credited the officer's judgment and the department's partnership with the Wilson County Sheriff's Office for catching a wanted man and recovering the stolen vehicle without a high-speed chase. Nobody was reported hurt.",
            "## Florida's official reaction",
            "We have seen a lot of things down here. But a street sweeper at twice the speed limit, on Thanksgiving, while wanted? Tennessee, that was a Florida move, and we respect the hustle. The man is presumed innocent until proven guilty. The sweeper, at least, is presumably back to cleaning curbs at a more reasonable pace.",
        ],
        "sources": [
            ("WSMV 4", "https://www.wsmv.com/2026/11/26/police-wanted-man-arrested-after-driving-stolen-street-sweeper-90-mph-mt-juliet/"),
            ("FOX 17 Nashville", "https://fox17.com/news/local/stolen-speeding-street-sweeper-stopped-by-police-in-mt-juliet"),
            ("Rutherford Source", "https://rutherfordsource.com/la-vergne-man-accused-of-fleeing-mjpd-in-stolen-street-sweeper/"),
        ],
    },
    {
        "slug": "tampa-valet-hands-150000-g-wagon-to-wrong-man",
        "title": "Florida Man Allegedly Drives Off in a $150,000 G-Wagon After Telling the Valet It Was His",
        "dek": "No ticket, no problem: police say a downtown Tampa valet stand handed over the keys, and GPS did the rest.",
        "category": "Florida Man",
        "location": "Tampa, Hillsborough County",
        "date": "2026-11-27",
        "emoji": "🔑",
        "color": "#1e3a8a",
        "image_prompt": "Photorealistic, over-the-top movie-still scene at a glossy downtown Tampa waterfront hotel valet stand on a sunny afternoon: a smug fictional man in sunglasses and a wrinkled tank top casually strolling toward a gleaming boxy black luxury SUV while a cheerful fictional valet attendant in a red vest holds the door open and hands him the keys with a bow, a tall pegboard of hanging valet keys behind them, a stack of unread claim tickets blowing away in the breeze, palm trees and a glittering bay in the background, cinematic lighting, vivid Florida color, invented fictional people only, no logos, no brand badges on the vehicle, no readable text",
        "quick": "A woman left her 2021 Mercedes G63 with the valet at the Marriott Waterside in downtown Tampa on Friday, Nov. 20, and came back to learn someone had picked it up hours earlier. Tampa police say a 27-year-old man acted like the SUV was his, told attendants he was ready to leave and drove off. Officers tracked the G-Wagon by GPS and arrested him about 30 minutes after the call; he faces grand theft and three other charges.",
        "body": [
            "Every valet ticket in America comes with one sacred promise: show me the stub, and I will bring you your car. In downtown Tampa, police say, one man found a shortcut. He skipped the stub and went straight to confidence.",
            "The car in question was not a modest choice, either. It was a 2021 Mercedes G63, the boxy luxury SUV that costs about $150,000 and looks like a bank vault that learned to drive. Its owner had left it with the valet at the Marriott Waterside around 11 a.m. on Friday, Nov. 20.",
            "## The pickup",
            "According to FOX 13, she came back around 4 p.m. with her ticket in hand. The valets searched. Then they searched again. Then they delivered the news no G-Wagon owner wants to hear: somebody had already picked it up, at about 2 p.m.",
            "Tampa police say that somebody was a 27-year-old man who made it seem to the attendants that the SUV belonged to him. According to an arrest affidavit reported by WTSP, he walked up to the valet, got in acting as if the car was his and drove away. FOX 13 reported that officials had not explained how he pulled it off without a matching ticket, though the owner said nobody checked the ticket number against the keys.",
            "Mock-serious note for every valet in Florida: the little paper ticket is not decorative. It is the entire system.",
            "## Enter the GPS",
            "Here is the problem with stealing a car that expensive: it tends to know where it is. Police used the Mercedes' GPS tracking to follow it, first to Davis Islands and then along Bayshore Boulevard. Officers stopped the SUV on Platt Street, under the convention center, at about 5:05 p.m., roughly 30 minutes after the call came in.",
            "The affidavit says the man opened the door but would not fully get out, so officers pulled him out, and he resisted. Police then learned his license was suspended. Somewhere in there, a joyride along one of the prettiest stretches of road in Florida turned into the least relaxing afternoon of his year.",
            "## The charges",
            "According to the affidavit, he faces felony grand theft of a motor vehicle, driving with a canceled, suspended or revoked license, assault on a law enforcement officer and resisting an officer. Under Florida law, grand theft of a motor vehicle is a third-degree felony, punishable by up to five years in prison. FOX 13 listed his address as \"at large.\" Neither outlet reported a bond amount or court date.",
            "## The owner's review",
            "The G-Wagon came back without damage, though FOX 13 reported the owner found some random garbage inside and had it cleaned. She said she was thankful she and the car were OK, but she was still baffled that nobody verified the ticket. \"I don't know what to think,\" she told FOX 13. The parking company did not immediately respond to FOX 13, and WTSP said Marriott had not responded to its request for comment.",
            "So the lesson for valets everywhere is the same one your grandmother taught you about strangers: just because someone says it's theirs doesn't make it theirs. Check the ticket. As for the man accused of driving off with the keys, he is presumed innocent until proven guilty, which is more benefit of the doubt than he apparently needed at the valet stand.",
        ],
        "sources": [
            ("FOX 13 Tampa Bay", "https://www.fox13news.com/news/tampa-hotel-valet-theft-man-accused-stealing-150000-mercedes-g-wagon"),
            ("WTSP 10 Tampa Bay (via Yahoo News)", "https://www.yahoo.com/news/articles/man-stole-mercedes-g-wagon-020909411.html"),
        ],
    },
    {
        "slug": "west-virginia-alligator-found-in-mill-creek",
        "title": "West Virginia Grandpa and Grandson Go Fishing. They Find an Alligator. In November.",
        "dek": "A 38-inch gator turned up in a chilly creek off the New River, and Florida would like to know who gave out its address.",
        "category": "Across America",
        "state": "West Virginia",
        "location": "Fayette County, West Virginia",
        "date": "2026-11-27",
        "emoji": "🐊",
        "color": "#166534",
        "image_prompt": "Photorealistic, over-the-top phone-snapshot scene on a cold, misty November morning at a rocky Appalachian mountain creek lined with bare trees and fallen orange leaves: a fictional grandfather in a flannel jacket and knit cap and his fictional teenage grandson in a puffy coat, both holding fishing rods and frozen mid-double-take, staring at a small young alligator sitting on a mossy rock in the shallow water looking equally confused and slightly cold, frost on the rocks, breath visible in the air, vivid colors, news-photo look, invented fictional people only, no logos, no readable text",
        "quick": "On Saturday, Nov. 21, a man and his grandson fishing in Mill Creek, a tributary of the New River in Fayette County, West Virginia, found a 38-inch juvenile American alligator. The West Virginia Division of Natural Resources confirmed it and said it had gotten a tip about a week earlier that someone turned a gator loose in a pond nearby. West Liberty University took custody and will house it temporarily while officials look for a permanent home.",
        "body": [
            "Florida has a lot of things. Theme parks. Hurricanes. A governor's worth of headlines every week. And, famously, about a million alligators. What Florida does not usually have to do is share them with West Virginia.",
            "Then came Saturday, Nov. 21. A man and his grandson were fishing in Mill Creek, a tributary of the New River in Fayette County, when they spotted something that does not appear in any West Virginia fishing guide: a 38-inch juvenile American alligator, according to WHIO, which cited reports from WVNS and WTRF.",
            "## The worst possible weather for a gator",
            "This was not a tropical paradise. Air temperatures had dropped into the 40s that week, WHIO reported, which is the kind of weather that sends Floridians into full parka mode and sends alligators looking for a warmer life choice. The station put it plainly: not ideal weather for an alligator.",
            "Alligators are not native to West Virginia. They are cold-blooded animals built for swamps, not for mountain creeks in late November. Finding one there is a little like finding a snowman at a Key West bar. Possible, apparently, but somebody had to put it there.",
            "## The tip nobody could chase down",
            "The West Virginia Division of Natural Resources confirmed the animal was an American alligator. According to WHIO, Tim White of the WVDNR said the agency had received a tip about a week before the Saturday call that someone had turned an alligator loose in a pond in that area. Officers never found it. Not until a grandfather and grandson went fishing.",
            "Officials have not confirmed where the gator came from, but WHIO reported it was likely a pet that either escaped or was released. White did not mince words about that idea. \"They don't make good pets,\" he said, according to WHIO. He also said alligators should never be brought into the state as pets in the first place.",
            "Experts agree: if your pet will one day outgrow your bathtub, your pond and your neighborhood, it was never really a pet. It was a roommate with a long-term plan.",
            "## A new home, for now",
            "On Monday, Nov. 23, Zachary Loughman of West Liberty University met with WVDNR officials and took custody of the alligator, WHIO reported. The university will house it temporarily while working to find a permanent home, and Loughman called it a learning opportunity for its Zoo Science and Applied Conservation students.",
            "Nobody was hurt, nobody was charged and the gator is now somewhere considerably warmer than Mill Creek.",
            "## Florida's official response",
            "We are happy for the grandfather and grandson, who now have the greatest fishing story in Fayette County history. We are happy for the gator, who traded a freezing creek for a heated room full of students. But let the record show: West Virginia, you are welcome to our weird. Just maybe not our reptiles. Please send them home to a state that has a hotline for this.",
        ],
        "sources": [
            ("WHIO TV 7", "https://www.whio.com/news/trending/fishermen-discover-38-inch-alligator-chilly-west-virginia-creek/S6J6PUHMEJCYJM35Z6BI4CHWVQ/"),
        ],
    },
    {
        "slug": "bradenton-police-herd-runaway-sheep",
        "title": "Bradenton Police Try to Herd a Flock of Runaway Sheep. The Sheep Win.",
        "dek": "Officers showed up, bodycams rolling, and asked the question every Florida cop secretly fears: are sheep aggressive?",
        "category": "Wild Florida",
        "location": "Bradenton, Manatee County",
        "date": "2026-11-27",
        "emoji": "🐑",
        "color": "#a16207",
        "image_prompt": "Photorealistic, over-the-top phone-snapshot scene in a sunny Bradenton, Florida suburban side yard with palm trees and a chain-link fence: two fictional uniformed police officers with arms spread wide, crouched like nervous goalies, trying to herd a small flock of fluffy white sheep that are scattering in every direction across the lawn, one sheep staring defiantly straight into the camera, another munching a hibiscus bush, a patrol car parked at the curb with its lights off, a bemused fictional neighbor in flip-flops watching from a porch, bright midday light, vivid colors, news-photo look, invented fictional people only, no logos, no badges with text, no readable text",
        "quick": "On Friday, Nov. 20, a small flock of sheep wandered onto a neighbor's property in Bradenton, and Bradenton police were called to move them along. Bodycam video the department later shared shows officers struggling to round them up while the sheep ignored them completely. The owners eventually showed up and led the flock home, and the officers happily handed over herding duties.",
        "body": [
            "Florida police officers train for a lot of things. Traffic stops. Hurricanes. Gators in the pool. Golf carts on the highway. What the academy apparently does not cover is sheep.",
            "Bradenton found that out the hard way on Friday, Nov. 20, when a small flock wandered off and set up camp on a neighbor's property. Somebody called the police. The police came. The sheep were not impressed.",
            "## The standoff",
            "According to FOX 13, the Bradenton Police Department later posted bodycam footage and social media updates about the encounter, and the video shows officers trying, and mostly failing, to get the flock to leave. WWSB reported that the department said officers tried to communicate with the sheep. The sheep, by all accounts, were not taking questions.",
            "At one point an officer can be heard asking whether sheep are aggressive. It is a fair question. Nobody wants to be the first officer in Manatee County history to file a use-of-force report involving wool.",
            "## The department's review of the suspects",
            "The police department did not hold back in its official assessment. \"The sheep got sassy and refused to obey commands,\" the department said, according to FOX 13. The station added that the animals ignored every lawful baa, and the department summed up the whole operation with a pun about how badly it went, spelled with a few extra a's.",
            "Mock-serious note for the record: refusing to obey a lawful command is a big deal for humans. For sheep, it is basically the job description.",
            "## Enter the professionals",
            "The standoff ended the way most Florida neighborhood dramas end: the owners showed up. WWSB reported that the owners arrived and guided the flock home, and police said Officer Germain was happy to let them handle the sheep from there.",
            "Nobody was hurt, no one was charged and every sheep made it home. Neither station said how the flock got loose in the first place, or exactly how many sheep were involved, so those details remain a mystery known only to the sheep.",
            "## The takeaway",
            "If your livestock ever goes on a walkabout in Bradenton, the police will come. They will try their best. They will ask good questions. But if you really want the sheep to listen, you may need to bring the one voice they actually respect: yours.",
        ],
        "sources": [
            ("FOX 13 Tampa Bay", "https://www.fox13news.com/news/video-bradenton-police-herding-sheep"),
            ("WWSB ABC7", "https://www.mysuncoast.com/2026/11/24/sheep-wander-onto-property-prompting-bradenton-police-response/"),
        ],
    },
    {
        "slug": "fort-pierce-man-sits-on-8-foot-alligator-jetty-rescue",
        "title": "Florida Man Finds an 8-Foot Gator Stuck in the Jetty Rocks. So He Sat on It.",
        "dek": "A bait-shop road trip in Fort Pierce turned into an alligator rescue, a catch pole failure and one very warm seat.",
        "category": "Wild Florida",
        "location": "Fort Pierce, St. Lucie County",
        "date": "2026-11-26",
        "emoji": "🐊",
        "color": "#15803d",
        "image_prompt": "Photorealistic, over-the-top phone-snapshot scene on a rocky ocean jetty at a Florida beach on a chilly gray November afternoon: a sturdy fictional man in a hoodie and fishing cap sitting calmly on the back of a large alligator stretched across a flat boulder, holding its neck down with both hands, a uniformed wildlife officer kneeling beside him wrapping tape around the gator's snout, a catch pole lying on the rocks, a surprised fisherman with a rod watching from behind, waves splashing on the rocks, a lighthouse-free horizon, vivid colors, news-photo look, invented fictional people only, no logos, no readable text",
        "quick": "On Nov. 14, two friends from Okeechobee on a bait-shop road trip stopped at the Fort Pierce Inlet State Park jetty and spotted an 8-foot alligator wedged in the rocks. They called the park, a Florida Fish and Wildlife officer came out, and together they pulled the cold, sluggish gator free. When the catch pole couldn't hold it, one of the friends simply sat on it until its mouth was taped. FWC moved the gator to a nearby freshwater canal, and it survived.",
        "body": [
            "Most people visit the Fort Pierce Inlet jetty to fish, surf or stare at the ocean. Justin Southerland, 41, visited it to shop for junk. He and his friend Anthony Richards, 26, both from Okeechobee, were spending the day driving the coast and hitting pawn shops and bait stores. The jetty was just a stop. They had been there about 10 minutes.",
            "Then Southerland looked down between the rocks and saw an alligator. An 8-foot one. In the ocean rocks. At a surf spot. He assumed it was dead. It was not dead. It was just very, very stuck.",
            "## A freshwater animal in a saltwater mess",
            "Alligators are freshwater animals. The Florida Fish and Wildlife Conservation Commission says they prefer lakes, rivers and wetlands and can only handle saltwater for short stretches. This one had somehow ended up pinned under a slick rock on an oceanfront jetty, on one of the first genuinely chilly days of the season. Lows that day dipped into the 50s, after highs in the 80s earlier in the week.",
            "FWC later described the gator as lethargic. Southerland, who told TCPalm he has experience trapping alligators and grew up hunting and fishing, said it looked close to hypothermic. He also said he has a fear of drowning, and he was not about to stand there and watch something drown.",
            "## The rescue",
            "So he called the state park and asked for FWC. An officer came out, and the three of them worked the gator free from under the rock and onto a flat boulder. That is where the plan hit a snag: the catch pole would not hold it.",
            "Southerland's solution was the most Florida sentence of the week. He sat on the alligator. He stayed there until someone came back with tape for its mouth, and he told TCPalm the whole thing ended up warming him up. The gator, for its part, slapped him with its tail, which he described as not \"too spicy.\"",
            "## Where the gator ended up",
            "With its snout taped, the gator went into the officer's vehicle. FWC spokesperson Arielle Callender confirmed it was relocated to a freshwater canal nearby, and it survived the ordeal. Beachgoers' video of the gator in the rocks made the rounds on WPBF 25 News a few days later.",
            "## Please do not try this at home",
            "To be very clear: the right move when you see a gator somewhere it shouldn't be is to keep your distance and call the pros, which is exactly how this one started. The FWC Nuisance Alligator Hotline is 866-FWC-GATOR (866-392-4286). Sitting on it is a step you should leave to people with gator-trapping experience and a wildlife officer standing right next to them.",
        ],
        "sources": [
            ("WPBF 25 News", "https://www.wpbf.com/article/florida-alligator-8-foot-rescued-jetty-beach-treasure-coast/74456741"),
            ("A-Z Animals (citing TCPalm)", "https://a-z-animals.com/articles/fort-pierce-jetty-alligator-friends-rescue/"),
        ],
    },
    {
        "slug": "where-to-eat-florida-week-of-2026-11-22",
        "title": "Roaches' Choice: Where Florida's Bugs Ate This Week (and Where You Should Instead)",
        "dek": "17 restaurants got shut down by the state this week. Over a thousand others aced it. Here's the scoreboard.",
        "category": "Wild Florida",
        "location": "Statewide",
        "date": "2026-11-25",
        "emoji": "🍽️",
        "color": "#b45309",
        "image_prompt": "Photorealistic, over-the-top split-screen style restaurant scene: on the left half, a dim greasy kitchen where a cartoonishly huge cockroach in a tiny chef's hat sits at a table with a napkin tucked in, flies circling, a state inspector in a plain polo shirt holding a clipboard and staring in horror; on the right half, a bright gleaming Florida seafood counter with a perfect lobster roll, a tray of oysters on crushed ice and golden fries under warm light, a fictional happy diner giving a thumbs up, vivid colors, cinematic, invented fictional people only, no logos, no readable text",
        "quick": "Florida health inspectors ordered 17 restaurants to close temporarily in the week ending Nov. 22, mostly over roaches, rodents and flies; every one of them has since been cleared to reopen. Meanwhile, more than 1,100 Florida restaurants passed a routine inspection with zero violations in the last 30 days. Here's who got shut down, and a couple of spotless places worth a visit.",
        "body": [
            "Every week, the State of Florida quietly publishes a list of restaurants it had to shut down. And every week, we read it so you don't have to read it while holding a fork.",
            "This week's count: 17 emergency closures across the state, according to the Florida Division of Hotels and Restaurants. The good news: every single one has been cleared to reopen. The less good news: the reasons.",
            "## Who got shut down",
            "Flies led the pack this week, with five closures for fly activity alone. Roaches were close behind, and rodents showed up in another handful of kitchens, sometimes bringing friends.",
            "Pinellas County had the busiest week, with four St. Petersburg spots on the list: Halong Bay Vietnamese Cuisine (rodent, roach and fly activity, the full trifecta), Siam Garden Thai Restaurant (rodent activity), Mi Carreta Restaurant & Bakery (fly activity) and Pofolks (roach activity).",
            "Miami-Dade had four too: Popeyes 2563 in Miami (flies), Mo's Bagel & Deli in Aventura (rodents and flies), Dicrespo in Miami (roaches and flies) and a restaurant licensed as McDonald of Fla Corp in Opa Locka (rodents and flies).",
            "Elsewhere: El Patio in Fort Myers and Panda Rest in Wauchula (roaches), Nuevo Asados Al Carbon in Tampa (rodents), Casa Dora Italian Cafe in Jacksonville and Simon Parilla Bar and Grill in Longwood (roaches and rodents), Sabor Hispano in Margate (roaches), and Odd Birds Cocktail Lounge and Kitchen in St. Augustine, Sal's Italian Ristorante in Palm Beach Gardens and El Asador in Pensacola (flies).",
            "A quick fairness note: a closure is a snapshot of one bad day, not a conviction. All of these places passed a follow-up visit and were allowed to reopen. Casa Dora, for one, bounced back with a clean inspection two days later.",
            "## Where to eat instead",
            "Now the fun part. In the last 30 days, more than 1,100 Florida restaurants passed a routine state inspection with zero violations. Not one. That's harder than it sounds. Here are two that aced it this week.",
            "Kinderhook Raw Bar & Crab Co. at Sunseeker Resort in Charlotte Harbor is a seafood counter in the resort's Harbor Yards food hall, with an ice bar of oysters, cracked crab and shellfish. Its own page shows off a lobster roll with fries, which is exactly the kind of thing you want to eat from a kitchen the state just called spotless.",
            "Steaming Pots West Africa Cuisine in Tampa serves West African food, and its weekend breakfast includes African egg stew with yam. Delivery reviewers keep bringing up the egusi soup and puff puff, if you need a place to start.",
            "## Find your county",
            "Want the full list? Check the Clean Plate Club for spotless restaurants in your county, and the Roach Report for every closure the state publishes. The bugs don't take weekends off. Neither do we.",
        ],
        "sources": [
            ("Florida DBPR, Division of Hotels and Restaurants", "https://www2.myfloridalicense.com/hotels-restaurants/public-records/"),
            ("Sunseeker Resort: Kinderhook", "https://www.sunseekerresort.com/restaurant/kinderhook/"),
            ("DoorDash: Steaming Pots West Africa Cuisine", "https://page-service.doordash.com/en-GB/store/steaming-pots-west-africa-cuisine-24454979"),
        ],
    },
    {
        "slug": "lakewood-ranch-gator-feeding-four-alligators-removed",
        "title": "Lakewood Ranch Visitors Kept Feeding the Gators. Now Four of Them Are Gone.",
        "dek": "A viral video of a gator leaping at a bridge full of snack-holding humans ended the way these things always end: badly for the gator.",
        "category": "Wild Florida",
        "location": "Lakewood Ranch, Sarasota County",
        "date": "2026-11-23",
        "emoji": "🐊",
        "color": "#15803d",
        "image_prompt": "Photorealistic, over-the-top phone-snapshot scene at a pretty Florida lakeside town center at golden hour: a big alligator launching itself halfway out of the water toward a wooden footbridge, where a row of fictional tourists in resort wear lean over the railing dangling french fries and bread, mouths open in shock, restaurant patio umbrellas and palm trees behind them, a blank no-feeding warning sign with only an alligator pictogram, splashing water frozen mid-air, cinematic, invented fictional people only, no logos, no readable text",
        "quick": "Lakewood Ranch says four alligators had to be removed from Kingfisher Lake at Waterside Place this month after people kept feeding them, including restaurant staff and patrons. A viral video showed one gator leaping toward people on a bridge. Waterside Place says the gators went to a farm to be processed for meat and hides.",
        "body": [
            "Every Florida lake comes with a sign. It has a cartoon gator on it. It says, in so many words, do not feed the dinosaur. At Waterside Place in Lakewood Ranch, people apparently read that sign as a menu suggestion.",
            "Now four alligators are gone from Kingfisher Lake, and the humans who fed them are, as usual, totally fine.",
            "## The video",
            "The whole thing blew up thanks to a viewer video sent to ABC 7, according to the Observer. It shows an alligator lunging out of the lake toward people on a bridge. Just before the jump, you can see fingers poking through the railings, like someone was holding out a snack. A no-feeding sign is visible in the same shot. The sign did its best.",
            "Lakewood Ranch staff had noticed more people-and-gator encounters since early October, the Observer reports, including restaurant staff and patrons feeding the animals. FWC said the feeding made the gators in Kingfisher Lake too friendly with people.",
            "## The bill comes due",
            "Here's the thing about a gator that learns humans mean food: it doesn't unlearn it. Under state rules, FWC decides whether a gator counts as a nuisance, generally one at least 4 feet long that's a threat to people, pets or property. Nuisance gators aren't relocated, the Observer notes, because a gator that's lost its fear of people just causes the same trouble somewhere else.",
            "So four of them were removed this month, the most Lakewood Ranch has ever had to pull from one town center. Waterside Place said in a Nov. 11 post that they were taken to a farm to be processed for meat and hides. Their own message to the public was blunt: \"Don't do it because the alligators will have to pay the price.\"",
            "## Feeding a gator is a crime, by the way",
            "It's not just rude. Feeding wild alligators is illegal in Florida. Per the Observer, a first offense brings a $100 civil fine, and repeat offenses climb from misdemeanors up to a third-degree felony. Lakewood Ranch has added security patrols, FWC officers have been on site, and restaurant owners have been asked to post signs and stop the snacking.",
            "Lakewood Ranch executive Laura Cole put it simply, per the Observer: people shouldn't fear alligators, they should respect them.",
            "## The takeaway",
            "A gator is not a duck. It is not a koi. It is a prehistoric eating machine that will happily rearrange its entire personality around your french fries, and it's the gator that pays for it.",
            "If you see a gator that seems a little too comfortable around people, call FWC's Nuisance Alligator Hotline at 866-392-4286. And keep your lunch on your side of the railing.",
        ],
        "sources": [
            ("Your Observer", "https://www.yourobserver.com/news/2026/nov/23/removal-four-alligators-lakewood-ranch/"),
        ],
    },
    {
        "slug": "florida-grandma-steals-inflatable-halloween-ghost-for-grandkids",
        "title": "Florida Grandma Allegedly Steals a $15 Inflatable Ghost Because the Grandkids Wanted It",
        "dek": "Polk County deputies say the decoration tour came with a bonus stop. The bonus stop came with four charges.",
        "category": "Florida Woman",
        "location": "Lakeland, Polk County",
        "date": "2026-11-06",
        "emoji": "👻",
        "color": "#ea580c",
        "image_prompt": "Photorealistic, over-the-top doorbell-camera-style night scene on a Lakeland, Florida front porch decorated for Halloween: a fictional grandmother in a cardigan and reading glasses sprinting down the walkway hugging a deflating white inflatable ghost bigger than she is, its power cord trailing behind her, jack-o-lanterns glowing, palm tree in the yard, a minivan waiting at the curb with its door open, fisheye security-camera look with a greenish night tint, comedic, invented fictional people only, no children visible, no logos, no readable text",
        "quick": "Polk County deputies say a 53-year-old Lakeland woman unplugged a $15 inflatable ghost from a stranger's porch on Oct. 17 while driving her three grandchildren around to look at Halloween decorations. She told deputies the grandkids wanted it. She returned the ghost and faces four charges, including contributing to the delinquency of a child.",
        "body": [
            "Some grandmas bake cookies. Some knit sweaters. And one Lakeland grandma, deputies say, went full Grinch on a porch decoration two weeks before Halloween.",
            "The target: an inflatable ghost. The value, according to its owner: about $15. The getaway vehicle: a car full of grandchildren.",
            "## The heist",
            "On Oct. 17, a home security camera in Lakeland caught a woman walking up to a front porch, unplugging an inflatable ghost and walking off with it, according to the Polk County Sheriff's Office. Sheriff Grady Judd later shared the video.",
            "No ski mask. No crowbar. Just a woman, a ghost and a very determined stride.",
            "## The explanation",
            "When deputies caught up with her, the 53-year-old told them she had been driving three of her grandchildren, two 8-year-olds and a 9-year-old, around to look at Halloween decorations. The kids wanted the ghost, she said. So she got them the ghost.",
            "It's the kind of logic that works great at a toy store. It works less great on a stranger's porch.",
            "Judd was not impressed. He wondered aloud what kind of example that sets for the grandchildren, which is, to be fair, the exact question every one of those kids' parents is probably also asking.",
            "## The charges",
            "She was charged with burglary, petit theft, criminal mischief and contributing to the delinquency of a child, according to reports. The ghost was returned, and the sheriff's office later posted that she had bonded out, with a seasonal warning to keep an eye on your inflatable Santa.",
            "That's four charges for a $15 decoration, which works out to about $3.75 per charge. Not a great exchange rate.",
            "## The lesson for the grandkids",
            "Florida's lawn-decoration season runs from roughly September to New Year's, and the inflatables only get bigger from here. Reindeer. Snow globes. A 12-foot Grinch, which honestly would have been more on brand.",
            "She is presumed innocent unless proven guilty in court. The ghost is home, reinflated and, we assume, still a little shaken.",
        ],
        "sources": [
            ("WKRC Local 12 (via FOX 10)", "https://local12.com/news/nation-world/woman-charged-stealing-halloween-decoration-told-deputies-grandkids-asked-for-it-tonya-mannion-lakeland-polk-county-florida-sheriff-grady-judd-burglary-petit-theft-deliquency-child-inflatable-ghost-crime-news"),
            ("FOX 9", "https://www.fox9.com/news/florida-grandmother-accused-stealing-inflatable-halloween-ghost-while-babysitting"),
        ],
    },
    {
        "slug": "florida-woman-retired-drug-dealer-shirt-citrus-county",
        "title": "Florida Woman Wears 'Retired Drug Dealer' Shirt. Deputies Say the Retirement Didn't Take.",
        "dek": "A traffic stop in Citrus County turned up a backpack, a scale, 150 tiny baggies and a ledger. The shirt was not helping.",
        "category": "Florida Woman",
        "location": "Citrus County",
        "date": "2026-11-20",
        "emoji": "👕",
        "color": "#7c3aed",
        "image_prompt": "Photorealistic, over-the-top roadside news-photo scene at dusk on a rural Florida highway lined with live oaks and Spanish moss: a sheriff's deputy in a plain tan uniform with no patches stands beside a pickup truck, holding a flashlight and doing a slow, exaggerated double take at a fictional middle-aged woman in the back seat wearing a bright blank T-shirt with a big cartoonish badge-shaped graphic and no readable words, an open backpack on the seat spilling a digital kitchen scale and a cascade of tiny empty plastic baggies, red and blue lights washing over everything, cinematic phone-snapshot look, invented fictional people only, no logos, no readable text",
        "quick": "Citrus County deputies say a 54-year-old woman riding in the back of a pulled-over vehicle was wearing a T-shirt that read \"Retired Drug Dealer.\" They say her backpack held crack cocaine, a digital scale, about 150 empty baggies and a ledger of names and dollar amounts. She was arrested Nov. 20 on drug, contraband and warrant charges.",
        "body": [
            "Some outfits say \"business casual.\" Some say \"beach day.\" And some, deputies say, say far too much.",
            "On Friday, Nov. 20, a Citrus County deputy pulled over a vehicle for failing to stay in its lane. In the back seat sat a 54-year-old woman wearing a T-shirt that announced, in plain letters, \"Retired Drug Dealer.\" According to the Citrus County Sheriff's Office, it would turn out to be the least accurate retirement announcement since Tom Brady's first one.",
            "## The stop",
            "The driver agreed to let deputies search the vehicle, the sheriff's office said. As the woman stepped out of the back seat, the deputy spotted a cut straw on the spot where she had been sitting.",
            "When he went to grab it, deputies say she placed herself between the open door and the seat, as if blocking his view, and then asked if she could reach back in for a jacket. A classic move. Also a move that makes every deputy alive want to look even harder.",
            "## The backpack",
            "Next to where she'd been sitting was a backpack, which she confirmed was hers, according to the sheriff's office. Inside, deputies say they found crack cocaine, a digital scale, about 150 unused plastic baggies and a handwritten ledger with names and dollar amounts that investigators said looked like a record of drug sales.",
            "Most retirees keep a ledger, too. It's usually for the HOA golf league.",
            "## The jail surprise",
            "It didn't end at the roadside. At the Citrus County Detention Facility, deputies say, jail staff found more cut straws hidden in her undergarments, and those straws later tested positive for fentanyl. Officials also said she was already on probation and had two active warrants out for her arrest.",
            "The sheriff's office, never one to pass up a teachable moment, summed it up this way: \"Sometimes, your T-shirt picks the wrong day to make a statement.\"",
            "## The charges",
            "She was charged with possession of cocaine with intent to sell, possession of drug paraphernalia and introduction of contraband into a detention facility, plus charges tied to the warrants and alleged probation violations. Under Florida law, possession of cocaine with intent to sell is a second-degree felony, and bringing contraband into a jail is a third-degree felony. No bond amount or court date had been reported.",
            "## The moral",
            "Florida has a long tradition of shirts that say too much: \"I'd Rather Be Fishing\" on someone skipping work, \"World's Best Driver\" on someone very much not. But wearing your alleged résumé to a traffic stop is a new level of honesty.",
            "She is presumed innocent unless proven guilty in court. The shirt, however, has been placed on indefinite leave.",
        ],
        "sources": [
            ("FOX 13 Tampa Bay", "https://www.fox13news.com/news/florida-woman-retired-drug-dealer-shirt-arrested-deputies-cocaine-fentanyl"),
            ("WAFB / Gray News", "https://www.wafb.com/2026/11/24/florida-woman-with-retired-drug-dealer-shirt-accused-intending-distribute-crack-cocaine/"),
            ("CBS12 via KFOX", "https://kfoxtv.com/news/nation-world/retired-drug-dealer-shirt-backfires-as-florida-woman-busted-with-crack-cocaine-deputies-florida-news-local-news-florida-crime-local-crime"),
        ],
    },
    {
        "slug": "cape-coral-man-hoses-neighbor-over-dog-poop",
        "title": "Florida Man Allegedly Hoses Down His Neighbor Over Dog Poop on His Lawn",
        "dek": "Four dogs, one lawn, one high-pressure nozzle and a phone that will never turn on again.",
        "category": "Florida Man",
        "location": "Cape Coral, Lee County",
        "date": "2026-11-24",
        "emoji": "💦",
        "color": "#0ea5e9",
        "image_prompt": "Photorealistic, over-the-top suburban Cape Coral street scene on a bright Sunday afternoon, shot like a neighbor's phone snapshot: a fictional older man in a floppy sun hat, white socks and sandals stands on his immaculate green lawn blasting a garden hose with a dramatic high-pressure spray like a firefighter, a huge rainbow forming in the mist, while a fictional woman across the sidewalk holds up her phone to record, drenched hair flying, four small dogs on leashes scattering in four directions, palm trees, stucco houses, a canal glinting in the background, cinematic lighting, invented fictional people only, no logos, no readable text",
        "quick": "A 67-year-old Cape Coral man was arrested after police say he sprayed a neighbor with a high-pressure garden hose because her four dogs had left waste on his lawn. She told police it went on for about three minutes and wrecked her $250 phone. He faces misdemeanor battery and criminal mischief charges.",
        "body": [
            "Every Florida neighborhood has a cold war. Usually it's fought with HOA complaints, passive-aggressive yard signs and the occasional pointed stare over a hedge. In one Cape Coral neighborhood, police say, it was fought with a garden hose.",
            "According to an arrest report, it started on a Sunday when a woman was walking her four dogs past a 67-year-old man's house. He was not a fan of what the dogs had been leaving on his lawn.",
            "## The spray",
            "Police say the man turned his garden hose, fitted with a high-pressure nozzle, on the woman. When officers asked why, the report says he told them he did it to let her know how it feels. Which is a bold philosophy of justice and, for the record, not one recognized by Florida courts.",
            "The woman told police he sprayed her for about three minutes, mostly in the face, while she tried to film the whole thing on her phone. Three minutes is a long time. That's a full Publix checkout line on a Sunday after church.",
            "## Two versions of events",
            "Not everyone saw it the same way. A witness told police the woman just got a little wet when the man sprayed the dogs off his property. So depending on who you ask, this was either a three-minute face-blast or a light misting with some collateral damage.",
            "Either way, the phone lost. The woman told police her phone, worth about $250, now has water under the screen and won't turn on. Somewhere, the cloud backup is the real hero of this story.",
            "## The charges",
            "He was charged with misdemeanor battery and misdemeanor criminal mischief, according to Gulf Coast News. Records show he was booked into the Lee County Jail, released on a $1,500 bond, and has a court date set for Dec. 15.",
            "## A word to both sides of the hedge",
            "Florida has plenty of ways to settle a lawn dispute: talk to your neighbor, call code enforcement, put up a polite little sign that says \"Please pick up after your pet.\" A pressure nozzle aimed at a human face is not on the list. Neither, for the dog walkers, is leaving the evidence behind. Bring the bags.",
            "He is presumed innocent unless proven guilty in court. The lawn, we're told, is very well watered.",
        ],
        "sources": [
            ("Gulf Coast News (WBBH)", "https://www.gulfcoastnewsnow.com/article/florida-man-arrest-dog-waste-argument-hose-lee/74523979"),
        ],
    },
    {
        "slug": "cape-coral-suv-mailbox-spree-trash-bin-stuck-underneath",
        "title": "Florida Man's Alleged Mailbox Rampage Ends at a Hotel, With a City Trash Bin Still Stuck Under the SUV",
        "dek": "Cape Coral police didn't need a detective. They needed to follow the bumper.",
        "category": "Florida Man",
        "location": "Cape Coral, Lee County",
        "date": "2026-11-23",
        "emoji": "📬",
        "color": "#1d4ed8",
        "image_prompt": "Photorealistic, over-the-top late-night news-photo scene in a generic hotel parking lot in Cape Coral, Florida: a battered black full-size SUV with no license plate is backed neatly into a parking space under orange sodium lights, its passenger side crumpled, a bent residential mailbox and a crushed blue curbside trash bin wedged underneath the front, a trail of debris and a yellow arrow road sign lying in the background, two police officers with flashlights staring at it in disbelief, palm trees, humid haze, cinematic movie-still lighting, invented fictional people only, no logos, no hotel signage, no readable text",
        "quick": "Cape Coral police say a driver in a black SUV with no license plate plowed through mailboxes, trash cans and a road sign on Country Club Boulevard on Nov. 23, then backed into a space at a nearby hotel. Officers found the SUV with part of a mailbox and a city trash bin still wedged underneath. He faces four counts of hit and run, plus drug and no-license charges.",
        "body": [
            "If you're going to leave the scene of a crash, here's a tip: check under the car first. You may be bringing the scene with you.",
            "That's the lesson from Cape Coral on Monday night, Nov. 23, when police say a black SUV went on a late-night tour of destruction along Country Club Boulevard and then tried to blend in at a hotel.",
            "## The rampage",
            "Just before 11 p.m., dispatchers got reports of a black SUV hitting mailboxes, signs and trash cans in the 4200 block of Country Club Boulevard, according to WINK News. When officers checked the street, they found two homes with damaged mailboxes and trash cans, a yellow arrow sign that had been flattened, and, as a parting gift, the SUV's own front bumper lying at the scene.",
            "Leaving your bumper behind is the hit-and-run version of leaving your driver's license at the bank you just robbed.",
            "## The hiding spot",
            "Before officers even reached the damage, police say, they found a black Chevrolet Suburban with no license plate backed into a parking spot at the Hampton Inn on SE 47th Terrace. Its passenger side and front end were badly damaged. Wedged underneath: part of a mailbox and part of a City of Cape Coral trash bin.",
            "Nothing says \"I'm just a regular hotel guest\" like checking in with municipal property stuck to your undercarriage.",
            "A witness told officers they had watched the driver come speeding into the lot and back the SUV into the space. Backing in is a power move in any Florida parking lot. It works less well when the evidence is hanging off the front.",
            "## The charges",
            "Police say a search of the man and the SUV turned up narcotics and drug paraphernalia. He was taken to the Lee County Jail and charged with four counts of hit and run involving property damage, two counts of possession of a controlled substance, one count of possession of drug paraphernalia and one count of driving without a license. No bond information had been reported.",
            "## The silver lining",
            "Nobody was reported hurt, which is the only part of this story that went right. The mailboxes were not so lucky. Neither was the trash bin, which, technically, was the only one in that SUV with a city job.",
            "He is presumed innocent unless proven guilty in court. The bumper is presumed guilty and is cooperating fully.",
        ],
        "sources": [
            ("WINK News", "https://www.winknews.com/news/lee/cape-coral-man-accused-of-late-night-hit-and-run-spree/article_0d73db77-0ddc-4125-8ad5-9ba85bbff36a.html"),
        ],
    },
    {
        "slug": "florida-weirdest-dui-lawn-mower-golf-cart-horse",
        "title": "Lawn Mowers, Golf Carts and a Horse: Florida's Weirdest Ways to Get a DUI",
        "dek": "In the Sunshine State, the vehicle is optional. The arrest is not.",
        "category": "Florida Man",
        "location": "Statewide",
        "date": "2026-11-24",
        "emoji": "🍺",
        "color": "#d97706",
        "image_prompt": "Photorealistic over-the-top scene: a sunburned man in flip-flops and a fishing shirt riding a red riding lawn mower down the shoulder of a busy multi-lane Florida highway at morning, cars swerving around, a highway patrol cruiser with flashing lights pulling up behind, palm trees, heat haze, cinematic movie still, fictional person, no logos or readable text",
        "quick": "In Florida you can get a DUI on almost anything with an engine, and deputies have tried it on a horse. A roundup of the state's strangest impaired-driving arrests: a lawn mower on a toll road, a golf cart in The Villages area, 34 open hard seltzers and a mower carrying a bag of suspected meth.",
        "body": [
            "Most people think of a DUI as something that happens in a car. Florida thinks of that as a starting point.",
            "In the Sunshine State, deputies and troopers have arrested people for driving impaired on riding mowers, golf carts and, at least once, a horse. Here are some of the strangest real cases, and the one serious lesson hiding inside all of them.",
            "## The lawn mower on the toll road",
            "On a Friday morning in July 2025, drivers on the Suncoast Parkway started calling in something you don't see every day: a man on a riding lawn mower, weaving southbound on a highway built for 70 mph. Traffic cameras tracked the mower as it rolled from Citrus County into Hernando County, and Florida Highway Patrol troopers stopped it just south of the U.S. 98 exit.",
            "Troopers said the 38-year-old rider showed signs of impairment, refused field sobriety exercises and was arrested for DUI. He was out on $500 bond that afternoon. The lawn, presumably, still needs mowing.",
            "## The mower with a side of meth",
            "In August 2026, a Dixie County narcotics deputy pulled over a man riding a red lawn mower down a county road in Old Town. The reason for the stop was simple: a standard lawn mower isn't street legal. Then the deputy said he smelled marijuana coming from the man, the mower or both, and found a bag between the rider's feet with suspected methamphetamine, marijuana and pills inside.",
            "Pro tip from absolutely everyone: if you're going to break one law, don't do it while visibly breaking a second one.",
            "## The golf cart that drifted",
            "Golf carts are the official vehicle of Central Florida retirement, and yes, they count. One December night in Lady Lake, a Sumter County deputy watched a golf cart roll through a flashing red light and drift over the double yellow line, more than once. The 71-year-old driver admitted to a couple of drinks, then told the deputy, \"You have to admit, I'm not that drunk.\"",
            "The deputy did not admit that. The man was charged with DUI and released from jail in under 12 hours.",
            "## 34 White Claws, one passenger seat",
            "In June 2026, a Florida Highway Patrol trooper on I-75 stopped a 33-year-old driver after he blew past at well over the speed limit. Troopers reported slurred speech and bloodshot eyes, and they counted 34 open cans of hard seltzer on the passenger seat, partly hidden under a T-shirt. His breath tests came back at .177 and .166, more than double Florida's .08 limit. He has pleaded not guilty.",
            "## The horse named Bo Duke",
            "And then there's the classic. Back in 2017, Polk County deputies found a 53-year-old woman riding her horse down a busy Lakeland road, apparently confused. She was charged with DUI and animal neglect, and the horse, named Bo Duke, was taken to the sheriff's livestock facility. Sheriff Grady Judd famously said that in Polk County you can get a DUI in a car, a truck or on a horse. Defense lawyers have pointed out the law is written for vehicles. Bo Duke has declined to comment.",
            "## The part that isn't a joke",
            "Here's the serious bit. Florida's DUI law covers anyone impaired by alcohol or drugs while driving or in actual control of a vehicle, and that includes golf carts, mopeds and riding mowers on a public road. The legal limit is .08. A first conviction can bring fines, a license suspension and up to six months in jail, and much more if someone gets hurt.",
            "None of these stories ended in a crash. Plenty of others do. If you've been drinking, hand off the keys, call a ride or stay put. If you see a driver who looks impaired, pull over safely and call 911 or *FHP (*347).",
            "Everyone mentioned here is presumed innocent unless proven guilty in court. The lawn mowers are all innocent, full stop.",
        ],
        "sources": [
            ("FOX 13 (Suncoast Parkway mower)", "https://www.fox13news.com/news/florida-man-arrested-dui-lawn-mower-along-toll-road-fhp"),
            ("FOX 35 (Dixie County mower)", "https://www.fox35orlando.com/news/florida-man-pulled-over-lawn-mower-busted-meth-weed"),
            ("The National Desk (Lady Lake golf cart)", "https://fox17.com/news/nation-world/just-take-me-away-dui-stop-florida-driving-under-influence-david-roach-golf-cart-lady-lake-arrest-sumter-county-emergency-lights-sheriff-office-deputy"),
            ("Washington Times (I-75 White Claw stop)", "https://www.washingtontimes.com/news/2026/jun/18/florida-man-arrested-34-open-cans-white-claw-alcohol-passenger-seat/"),
            ("FOX 13 (Polk County horse)", "https://www.fox13news.com/news/florida-woman-arrested-for-dui-while-riding-a-horse"),
        ],
    },
    {
        "slug": "florida-man-steals-school-bus-drives-it-all-day",
        "title": "Florida Man Steals a School Bus, Drives It All Day Because He Figured He Could",
        "dek": "No kids. No route. No plan. Just a big yellow dream and the open roads of Miami-Dade.",
        "category": "Florida Man",
        "location": "Miami-Dade County",
        "date": "2026-11-06",
        "emoji": "🚌",
        "color": "#f2b705",
        "quick": "Deputies say a 23-year-old Miami Gardens man took a 2001 school bus from a private bus company's lot, kept it for about 24 hours, then led them on a slow-motion chase that ended at a dead end. His explanation, per the arrest report: he thought he could get away with it.",
        "body": [
            "Some men buy a sports car when they need a little freedom. Others take up golf. One 23-year-old from Miami Gardens skipped both and, deputies say, went straight for a school bus.",
            "Not a minivan. Not a golf cart. A full-size, 2001 International 3000 school bus. The vehicle you can spot from space, the one that comes with its own flashing stop sign.",
            "## The heist",
            "On a Wednesday in early November, someone slipped into the gated yard of Little Angels Bus Service in the unincorporated Gladeview area of Miami-Dade and drove off in one of its buses. When the company pulled the security video, the owner didn't need a sketch artist. He told deputies he recognized the driver, and that the same man had taken a bus from that same lot before.",
            "At some point you stop being a thief and start being a regular.",
            "## The chase (please read at 25 mph)",
            "Around 6:45 the next morning, a Miami-Dade Sheriff's Office detective in an unmarked car spotted the bus rolling north through northwest Miami-Dade. A marked deputy tried to pull it over. The bus kept going. Deputies turned off their sirens and followed at a safe distance, tried a second stop, and the bus kept going again.",
            "Then Florida's street grid did what the sirens could not. The bus turned onto Northwest 73rd Terrace, hit a dead end, and that was the end of the field trip. He was the only one aboard.",
            "## The explanation(s)",
            "At the station, deputies say he first told them another man had threatened his family and forced him to steal the bus for parts. Detectives then asked a fair follow-up: why drive it around for roughly 24 hours? According to the arrest report, he said he took it \"because he thought he could get away with it.\"",
            "Bold strategy, for a getaway vehicle painted the brightest color known to science and built to be noticed by every driver on the road.",
            "## What happens next",
            "Deputies also say his driver's license had been suspended since August 2024. He faces felony charges of grand theft of a vehicle, burglary of an unoccupied structure and fleeing and eluding police, plus misdemeanor reckless driving and driving with a suspended license. A judge set bond at $5,500 and ordered him to stay away from the bus company.",
            "He is presumed innocent unless proven guilty in court. The bus, we assume, is just glad to be home, and the bus company may want to look into a bigger lock.",
        ],
        "sources": [
            ("CBS News Miami", "https://www.cbsnews.com/miami/news/miami-gardens-man-arrested-stolen-school-bus-chase-northwest-miami-dade/"),
            ("Local 10 News", "https://www.local10.com/news/local/2026/11/06/south-florida-man-stole-school-bus-drove-it-around-for-a-day-deputies-say/"),
        ],
    },
    {
        "slug": "florida-man-sword-over-roommates-coffee-sugar",
        "title": "Florida Man Allegedly Pulls a Sword on His Roommate. The Issue? Sugar.",
        "dek": "Lee County deputies say a coffee-sweetener dispute in North Fort Myers went from 'hey, that's mine' to medieval.",
        "category": "Florida Man",
        "location": "North Fort Myers",
        "date": "2026-11-15",
        "emoji": "☕",
        "color": "#8c5a3c",
        "quick": "Lee County deputies say a North Fort Myers man grabbed a katana and held the blade inches from his roommate's face after the roommate complained about him using his sugar. Nobody was hurt; he's charged with aggravated assault with a deadly weapon.",
        "body": [
            "Every roommate relationship has a breaking point. Dirty dishes. The thermostat. The guy who keeps borrowing your shampoo and swears he didn't.",
            "In one North Fort Myers home, deputies say the breaking point was sugar. And the tiebreaker was a sword.",
            "## The morning brew",
            "It happened on a Sunday in mid-November at a home off Harmony Avenue. According to the Lee County Sheriff's Office, one roommate had just finished making his coffee when he brought up a sore subject: the other roommate had been using his sugar without asking.",
            "This is a reasonable thing to bring up. It is also, historically, how wars start.",
            "## Enter the katana",
            "An argument followed. Deputies say the roommate accused of sugar theft then grabbed a katana, the long, curved Japanese sword you've seen in every samurai movie, walked up to the coffee drinker and held the blade just inches from his face while telling him, in so many words, to back off.",
            "Nobody was hurt. The coffee's condition was not reported.",
            "Let's pause on the equipment here. Most roommate disputes are settled with a passive-aggressive sticky note. Maybe a label maker. Florida, as always, chose violence, or at least deputies say one Floridian did.",
            "## Why a sword makes it a felony",
            "Here's the part that's not a joke. In Florida, threatening someone with a deadly weapon counts as aggravated assault even if nobody gets touched. It's a third-degree felony, which can carry up to five years in prison. Waving a sword at your roommate over a packet of Domino is a very expensive way to win an argument.",
            "## What happens next",
            "Deputies booked the man into the Lee County Jail on a charge of aggravated assault with a deadly weapon. The case is in its early stages and he is presumed innocent unless proven guilty in court.",
            "Our advice for everyone else: buy your own sugar. Label it. And keep the cutlery that's longer than your arm in the closet.",
        ],
        "sources": [
            ("Tampa Free Press", "https://www.tampafp.com/sword-pulled-over-stolen-coffee-sugar-lands-florida-man-in-jail/"),
        ],
    },
    {
        "slug": "8-foot-alligator-moves-into-manatee-county-driveway",
        "title": "Welcome to Florida: New Arrivals Find an 8-Foot Gator Parked in Their Driveway",
        "dek": "The couple just moved to Manatee County. The gator was here first, and he'd like you to know it.",
        "category": "Wild Florida",
        "location": "Palmetto, Manatee County",
        "date": "2026-08-23",
        "emoji": "🐊",
        "color": "#3a7d44",
        "quick": "A couple who moved from Pennsylvania to Palmetto found an 8-foot, 2-inch alligator under their carport next to the truck and golf cart. A pool noodle did not work. An FWC-contracted trapper did.",
        "body": [
            "Moving to Florida comes with a to-do list. Get a Florida driver's license. Learn what a Pub Sub is. Find out what your HOA thinks about your mailbox.",
            "For Allan and Sandy Hofmann, who moved to Palmetto from Pennsylvania in March, the list got a surprise new item in late August: evict the dinosaur.",
            "## The morning routine",
            "Allan already knew the neighborhood had gators. He'd seen them before, so he'd built a habit: every morning, before walking the dog, he checked under the truck and the golf cart. Smart. Very Florida. Highly recommended.",
            "On Sunday, Aug. 23, he did the check, walked the dog and came home to find that the gator had simply waited until he left. It was stretched out on the concrete under the carport, right between the truck and the golf cart, like it had a reserved spot.",
            "## The pool noodle plan",
            "Allan told reporters he climbed up on the golf cart and tapped the gator on the head with a pink pool noodle, hoping it would take the hint. The gator took no hint. It hissed. It stayed.",
            "Sandy put it at 300 to 350 pounds. It measured 8 feet, 2 inches, and it left claw marks in the driveway as a souvenir.",
            "## The professionals",
            "The couple called 911, and a trapper working with the Florida Fish and Wildlife Conservation Commission came out and captured the gator alive. The timing tracks: late August into early September is when Florida gator eggs hatch, and gators are on the move all summer.",
            "## If a gator shows up at your house",
            "Don't poke it, noodle it or feed it. Keep kids and pets back and call FWC's free Nuisance Alligator Hotline at 866-392-4286 (866-FWC-GATOR). The state sends a contracted trapper, and it doesn't cost the homeowner anything.",
            "The Hofmanns say they hope newcomers learn from their story. Welcome to Florida, neighbors. Check under the car twice.",
        ],
        "sources": [
            ("FOX 13 / FOX 35", "https://www.fox35orlando.com/news/8-foot-alligator-found-parked-manatee-county-driveway"),
            ("ABC7 Sarasota (WWSB)", "https://www.mysuncoast.com/2026/08/26/palmetto-resident-finds-8-foot-alligator-carport/"),
        ],
    },
    {
        "slug": "florida-woman-calls-911-over-jello-shot",
        "title": "Florida Woman Calls 911 Three Times Because a Bar Won't Serve Her a Jell-O Shot",
        "dek": "Fire, flood, Jell-O shot denial. Only one of those is not an emergency, Marion County deputies would like you to know.",
        "category": "Florida Woman",
        "location": "Ocala",
        "date": "2026-05-28",
        "emoji": "🍸",
        "color": "#e63946",
        "quick": "Marion County deputies say a 68-year-old woman called 911 three times asking for help getting a Jell-O shot from an Ocala bar, then called a fourth time while a deputy was on the way. She's charged with misuse of 911, trespassing and marijuana possession.",
        "body": [
            "There are real emergencies. Car crashes. House fires. A gator in the pool.",
            "And then there's the moment a bar in Ocala tells you no Jell-O shot for you, and you reach for the phone like it's a five-alarm fire.",
            "## The calls",
            "According to a Marion County Sheriff's Office arrest affidavit, a 68-year-old woman called 911 in late May because the No Where Bar on Southwest 27th Avenue wouldn't give her a Jell-O shot. She called three times, deputies say, each time asking for a deputy to come help her get alcohol from the bar.",
            "Dispatchers tried calling her back. No luck. So a deputy headed to the bar, and while that deputy was on the way, deputies say she called 911 again. Persistence is a virtue. Just not this kind.",
            "## The arrival",
            "When the deputy pulled up, the woman was sitting at a dining table out front. The deputy did not arrive with a Jell-O shot.",
            "Instead she was arrested and taken to the Marion County Jail, charged with misuse of 911 services, trespassing and possession of under 20 grams of marijuana.",
            "## Why this one's actually a crime",
            "Florida law says 911 is for emergencies only. Knowingly using it for anything else is a first-degree misdemeanor, which can mean up to a year in jail. Repeat offenders can face more. Every non-emergency call ties up a dispatcher who could be handling a real one.",
            "## The lesson",
            "If a bar cuts you off, that's not a crime scene. That's a bartender doing their job. Call a friend, call a ride, or call it a night.",
            "She is presumed innocent unless proven guilty in court. The Jell-O shot, for its part, remains at large.",
        ],
        "sources": [
            ("WFTV 9", "https://www.wftv.com/news/local/68-year-old-woman-arrested-calling-911-over-jell-o-shot-denial-ocala-bar/FZUN2EKMXJEL7MQT57OSSC6B7M/"),
            ("352today", "https://352today.com/?p=82138"),
            ("Florida Senate: 911 misuse law", "https://flsenate.gov/Committees/BillSummaries/2025/html/279"),
        ],
    },
    {
        "slug": "florida-woman-loofah-price-tag-target",
        "title": "Florida Woman Allegedly Rings Up Her Target Haul at Loofah Prices",
        "dek": "Bedding, bath products and groceries, all priced like a $2.99 bath sponge. Target staff were not fooled.",
        "category": "Florida Woman",
        "location": "Florida",
        "date": "2026-05-15",
        "emoji": "🧽",
        "color": "#cc0000",
        "quick": "A Florida woman is accused of using the barcode from a $2.99 loofah to ring up much pricier items at a Target self-checkout. A store employee watched the whole thing; she left with about $181 in unpaid goods and was stopped.",
        "body": [
            "Nobody walks out of Target spending only what they planned. It's the law of the red bullseye. You go in for toothpaste and come out with a throw pillow, a candle called Coastal Breeze and a decorative bowl you will never use.",
            "One Florida woman, according to reports, found a workaround. It involved a loofah.",
            "## The plan",
            "Reports say she loaded up a cart with bedding, bath products and groceries. Then, at self-checkout, she allegedly skipped the real barcodes and scanned a loofah UPC tag priced at $2.99 instead. Fancy sheets? Loofah price. Shampoo? Loofah price. Groceries? You see where this is going.",
            "As a business concept, it's ambitious. If everything in the store costs the same as a loofah, Target becomes the Dollar Tree with better lighting.",
            "## The flaw",
            "The flaw in the plan was the people. A Target employee had already spotted her and kept watch as she shopped, according to reports. She also allegedly put some items straight into bags without scanning them at all.",
            "When she walked out with about $181.58 worth of unpaid merchandise, she was brought back to the store's loss-prevention office. Retail workers have seen it all, and they have absolutely seen the loofah trick.",
            "## Not the first time",
            "Florida Targets have become a regular stop on the Florida Man circuit. In recent years, deputies around the state have reported shoppers swapping clothing tags for cheaper ones, sticking a pencil-box price on a Lego set and carrying in their own pocketful of barcode stickers. Stores are watching self-checkout more closely than ever.",
            "## What happens next",
            "She is presumed innocent unless proven guilty. The loofah, for its part, never asked to be involved,, and would like to go back to its quiet life in the bath aisle.",
        ],
        "sources": [
            ("PJ Media", "https://pjmedia.com/vodkapundit/2026/05/15/florida-man-friday-n4952902"),
            ("FOX 35 (earlier Palm Coast case)", "https://www.fox35orlando.com/news/florida-woman-arrested-after-swapping-price-tags-target-shoplifting-scheme-deputies"),
        ],
    },
    {
        "slug": "sanibel-man-stolen-suv-porta-potty-pants",
        "title": "Florida Man's Getaway Ends in a Porta-Potty, Minus His Pants, Police Say",
        "dek": "A beach stroll, a stolen SUV, a smashed gate and the worst hiding spot on Sanibel Island.",
        "category": "Florida Man",
        "location": "Sanibel",
        "date": "2025-10-27",
        "emoji": "🚽",
        "color": "#2a9d8f",
        "quick": "Sanibel police say a 43-year-old man wandered off the beach, took a construction worker's SUV, nearly hit the worker, crashed through a gate and then hid in a porta-potty. He came out without his pants and was stopped with a Taser.",
        "body": [
            "Sanibel Island is famous for seashells, sunsets and the Sanibel stoop, the bent-over shuffle of serious shell hunters.",
            "On Oct. 27, 2025, police say one visitor added a new local attraction: the porta-potty standoff.",
            "## Act one: the beach",
            "According to the arrest affidavit, a 43-year-old man walked up from the beach wearing only sweatpants and wandered onto a private property where construction work was going on. A worker told him to leave. He did not leave.",
            "Instead, police say, he tried to break into a nearby shed and failed. Then he found the worker's Nissan SUV, unlocked, with the keys inside. Florida, please lock your cars.",
            "## Act two: the getaway",
            "He allegedly drove off in the SUV and sped toward the worker, who had to jump out of the way. The worker wasn't hurt. The man then allegedly rammed through a gate, causing about $4,000 in damage, and parked the SUV on a different property.",
            "His next move was, let's say, unconventional. He ran into a portable toilet and shut the door.",
            "## Act three: the porta-potty",
            "When officers arrived, he came out of the porta-potty without his pants, carrying two wooden stakes, according to Gulf Coast News. As he headed toward another vehicle, an officer stopped him with a Taser.",
            "Of all the hiding spots on a gorgeous barrier island, he chose the one place nobody wants to stay longer than necessary.",
            "## What happens next",
            "He was charged with grand theft of a motor vehicle, aggravated assault with a deadly weapon and criminal mischief. He was released on Nov. 4, 2025, on a $7,500 bond, with an arraignment set for Dec. 8, 2025. As always, he is presumed innocent unless proven guilty in court.",
            "The porta-potty has asked for privacy during this difficult time.",
        ],
        "sources": [
            ("Tampa Free Press via AOL", "https://www.aol.com/news/pants-optional-porta-potty-pursuit-201945746.html"),
        ],
    },
]

# Back-compat: older code reads source_name / source_url
for _s in STORIES:
    _s.setdefault("source_name", _s["sources"][0][0])
    _s.setdefault("source_url", _s["sources"][0][1])
