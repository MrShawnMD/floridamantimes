"""Tonight's Weirdest Arrests — quick-hit arrest blurbs.

Newest first. Rules (see STYLE.md "Weirdest Arrests"): no names, no mugshots, no photos of
real people; one or two punchy sentences in the house voice; every fact from the source.
Any off-the-wall arrest qualifies whatever the charge; never identify sex-crime victims or minors. Optional "story" = slug of a full story on the site (its image is reused).
Images: images/arrests/<date>-<place-slug>.jpg (illustration, invented people only). "emoji" is the fallback.
"""

ARRESTS = [
{'date': '2026-12-30',
 'place': 'Winter Haven',
 'county': 'Polk',
 'emoji': '🚑',
 'headline': 'The ambulance was taking him to the hospital. Deputies say he unbuckled, raided the shelves and threw his phone through the '
             'back window.',
 'blurb': "The Polk County Sheriff's Office says the 44-year-old Auburndale man was found on the ground complaining of chest and back "
          'pain, then got combative with the crew during the ride. After he was released from the hospital, deputies booked him. He is '
          'presumed innocent.',
 'charge': 'Felony criminal mischief; failure to register a change of address',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/florida-man-throws-cellphone-through-ambulance-window-on-way-to-hospital-polk-county-deputies-say/',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a Central Florida road lined with palms: a speeding ambulance with red '
                 'lights glowing, its rear window bursting outward in a spray of glass as a smartphone flies out into the night air, '
                 'bandage rolls and gauze packs fluttering out behind it, a patrol car following, cinematic news-photo look, no people '
                 'visible, no logos, no readable text'},
{'date': '2026-12-30',
 'place': 'Marathon',
 'county': 'Monroe',
 'emoji': '🌿',
 'headline': 'He told deputies he was not carrying any pot. Deputies say the three bags in his Subaru weighed about three pounds.',
 'blurb': "The Monroe County Sheriff's Office says deputies stopped the speeding Subaru on U.S. 1 in Marathon and smelled marijuana. The "
          '35-year-old Ramrod Key driver said he had no medical marijuana card and no pot. He is presumed innocent.',
 'charge': 'Drug possession',
 'source_name': 'NBC 6 South Florida',
 'source_url': 'https://www.nbcmiami.com/news/local/speeding-subaru-leads-to-discovery-of-3-pounds-of-pot-in-florida-keys-sheriff-says/3905988/',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on the Overseas Highway in the Florida Keys: a small hatchback car pulled '
                 'over under a streetlight with a fictional deputy shining a flashlight into the open hatch, where three bulging bags of '
                 'green leafy plant material sit next to a beach towel and snorkel gear, a fictional driver in a Hawaiian shirt shrugging '
                 'with both palms up, palm trees and dark water, cinematic news-photo look, invented fictional people only, no logos, no '
                 'readable text'},
{'date': '2026-12-27',
 'place': 'Cape Coral',
 'county': 'Lee',
 'emoji': '☎️',
 'headline': 'She called 911 to report someone knocking on her door. Police say the someone was them.',
 'blurb': 'Cape Coral police say officers were still outside after a disturbance call when the 57-year-old woman dialed 911 just after '
          'midnight. They say she later opened the door and yelled threats at someone. She is presumed innocent.',
 'charge': 'Misuse of 911; breach of the peace',
 'source_name': 'Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/florida-woman-arrest-911-misuse-cape-coral/74827499',
 'image_prompt': 'Photorealistic, over-the-top late-night scene at a Cape Coral canal-front ranch house: two fictional police officers '
                 'stand at the front door mid-knock, glancing at each other in disbelief as one of their own radios lights up, while '
                 'inside a glowing window a fictional woman in a bathrobe holds a phone to her ear, palm trees, porch light, cinematic '
                 'news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-23',
 'place': 'Doral',
 'county': 'Miami-Dade',
 'emoji': '🍔',
 'headline': 'Police say he fired a shot over a lane change, went home, then drove right back past the scene. He still wanted a sushi '
             'burger.',
 'blurb': 'Doral police say the 44-year-old told detectives the revolver went off by accident. No one was hurt. He faces five felonies, '
          'including attempted felony murder, and is presumed innocent.',
 'charge': 'Attempted felony murder, discharging a firearm from a vehicle, aggravated assault with a deadly weapon and more',
 'source_name': 'WPLG Local 10',
 'source_url': 'https://www.local10.com/news/local/2026/12/24/benz-driver-on-sushi-burger-mission-fires-at-man-in-doral-road-rage-incident-cops-say/',
 'story': 'doral-mercedes-driver-road-rage-shot-then-went-back-for-sushi-burger'},

{'date': '2026-12-26',
 'place': 'Pensacola',
 'county': 'Escambia',
 'emoji': '📱',
 'headline': 'He texted 911 about shots and screaming in Illinois. Dispatchers say his phone was in Pensacola, and so was the shotgun.',
 'blurb': "The Escambia County Sheriff's Office says the 48-year-old's text mapped to his own address. When a deputy knocked, he allegedly "
          'opened the door pointing a shotgun, and SWAT was called in. He was released on $15,000 bond and is presumed innocent.',
 'charge': 'Aggravated assault with a deadly weapon on a law enforcement officer',
 'source_name': 'NorthEscambia.com',
 'source_url': 'http://www.northescambia.com/2026/12/suspect-charged-after-allegedly-pointing-shotgun-at-deputy-during-welfare-check',
 'image_prompt': 'Photorealistic, moody late-night scene on a quiet suburban Florida Panhandle street lined with pines: a fictional '
                 'sheriff deputy crouched behind a patrol car with blue lights glowing, looking at a glowing phone screen with a giant map '
                 'pin hovering over a modest ranch house right in front of him, a huge comic-scale arrow in the sky pointing north toward '
                 'a distant faraway horizon, rusty shotgun shells scattered on the driveway, cinematic news-photo look, invented fictional '
                 'people only, no logos, no readable text'},
{'date': '2026-12-23',
 'place': 'Immokalee',
 'county': 'Collier',
 'emoji': '🪙',
 'headline': 'Deputies say he climbed in a window with a knife for an armed burglary. The haul: 22 quarters.',
 'blurb': "The Collier County Sheriff's Office says the 45-year-old ran from deputies, was stopped with a Taser and still had the knife in "
          'his hand. A search turned up $5.50 in quarters. He is presumed innocent.',
 'charge': 'Armed burglary, larceny, resisting without violence',
 'source_name': 'Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-armed-burglary-home-immokalee/74826953',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene in a small rural Southwest Florida town: a fictional man in a hoodie '
                 'sprinting down a sandy street under a flickering streetlight while a dramatic shower of silver quarters sprays out of '
                 'his pockets and bounces across the pavement, a patrol car with flashing lights closing in behind him, palm trees and '
                 'tomato-field farmland in the background, cinematic news-photo look, invented fictional people only, no logos, no '
                 'readable text'},
{'date': '2026-12-27',
 'place': 'Orange City',
 'county': 'Volusia',
 'emoji': '🚙',
 'headline': "They argued at a Denny's. Police say she drove off with five kids inside while her boyfriend clung to the roof.",
 'blurb': 'Orange City police say the 31-year-old New Jersey woman, who met the man online and flew down for the holidays, drove more than '
          'a mile at over 45 mph with him holding onto the SUV roof. The kids were not hurt. She is presumed innocent.',
 'charge': 'Grand theft, child neglect, reckless driving, interference with custody (eight charges total)',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2027/01/01/police-woman-drove-off-with-5-kids-as-man-clung-to-suv-roof-in-orange-city/',
 'story': 'orange-city-woman-drove-off-five-kids-man-clung-suv-roof-dennys'},
{'date': '2026-12-30',
 'place': 'Pompano Beach',
 'county': 'Broward',
 'emoji': '☕',
 'headline': 'Deputies say he hit a pedestrian at a gas station, then went inside to make coffee and buy cigarettes before driving off.',
 'blurb': "The Broward Sheriff's Office says surveillance video showed the 72-year-old driver park his pickup at a Pompano Beach RaceTrac "
          'around 3 a.m. with the injured man pinned underneath, look back, and walk in to shop. An employee found the victim, who was '
          'hospitalized in critical condition. The driver is presumed innocent.',
 'charge': 'Leaving the scene of a crash involving serious bodily injury',
 'source_name': 'CBS News Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/florida-man-hits-pedestrian-stops-for-coffee-cigarettes-pompano-beach/',
 'image_prompt': 'Photorealistic, moody pre-dawn scene inside a bright, generic Florida gas station convenience store with no logos: a '
                 'fictional older man in a flannel shirt calmly pouring himself a cup of coffee at the self-serve counter, a pack of '
                 'cigarettes in his other hand, seen from a high surveillance-camera angle, while through the front windows red and blue '
                 'police lights are just starting to glow in the dark parking lot, harsh fluorescent light, cinematic news-photo look, '
                 'invented fictional people only, no logos, no readable text'},
{'date': '2026-12-31',
 'place': 'Largo',
 'county': 'Pinellas',
 'emoji': '💣',
 'headline': 'A bomb threat at a Largo bank brought out a bomb squad and a bomb dog. Police say there was no bomb, just an arrest.',
 'blurb': "Largo police say a call at 12:49 p.m. Thursday reported a bomb at a Wells Fargo on Walsingham Road, drawing Tampa police's bomb "
          "squad and a Pinellas sheriff's bomb dog. No threat was found, and a man was taken into custody. He is presumed innocent.",
 'charge': 'False report of a bomb; battery on a law enforcement officer',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/one-person-custody-following-bomb-threat-largo-wells-fargo-bank-police-say',
 'image_prompt': 'Photorealistic, over-the-top scene outside a generic suburban Florida bank branch with palm trees on a sunny afternoon: '
                 'a fictional bomb-squad officer in a huge padded suit waddles toward the door beside an eager, tail-wagging bomb-sniffing '
                 'dog, while a line of fictional customers waits across the parking lot behind yellow tape holding deposit slips, police '
                 'cars with lights flashing, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-30',
 'place': 'Fort Lauderdale',
 'county': 'Broward',
 'emoji': '🐕',
 'headline': "He kept asking for a stranger's Chihuahua. The owner kept saying no. Police say he took the dog anyway.",
 'blurb': 'Fort Lauderdale police say the 31-year-old took Fresca the Chihuahua out of a shopping cart in a Home Depot parking lot. The '
          'owner, who has a prosthetic leg, followed him by car until officers found him carrying the dog. He is presumed innocent.',
 'charge': 'Larceny (under $10,000) from a person 65 or older',
 'source_name': 'WPLG Local 10',
 'source_url': 'https://www.local10.com/news/local/2026/12/31/fort-lauderdale-man-accused-of-stealing-chihuahua-from-owner-at-home-depot-parking-lot/',
 'story': 'fort-lauderdale-man-stole-chihuahua-fresca-home-depot-cart'},
{'date': '2026-12-29',
 'place': 'Orlando',
 'county': 'Orange',
 'emoji': '🫏',
 'headline': "She 'donkey-kicked' a steel door until it gave, police say. Then she told officers she was stuck inside.",
 'blurb': 'Orlando police say the 36-year-old Titusville woman kicked her way into Electro Chromium Co. on North Orange Blossom Trail, '
          'turned a camera away and tipped over a filing cabinet. She told a detective she was taking cover from a shooting she thought '
          'was about to start. She is presumed innocent.',
 'charge': 'Burglary of a structure with damage; criminal mischief ($1,000+); destruction of an electronic device',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/30/woman-donkey-kicks-her-way-into-orlando-business-and-becomes-stuck-inside-police-say/',
 'story': 'orlando-woman-donkey-kicks-steel-door-business-says-she-was-stuck'},
{'date': '2026-12-29',
 'place': 'St. Petersburg',
 'county': 'Pinellas',
 'emoji': '🦿',
 'headline': 'Jailers checked his prosthetic leg. Again. Records say it is at least the fourth time drugs turned up in it.',
 'blurb': 'Police say a 60-year-old man found during a roadside welfare check had a warrant, and Pinellas jailers found 8.4 grams of meth '
          'inside his prosthetic right leg, The Smoking Gun reported. Earlier arrests in 2020 and 2025 turned up drugs in the same leg. He '
          'is presumed innocent.',
 'charge': 'Drug possession; introducing a controlled substance into a jail',
 'source_name': 'The Smoking Gun',
 'source_url': 'https://www.thesmokinggun.com/documents/bizarre/prosthetic-smuggle-185932',
 'story': 'st-petersburg-man-meth-prosthetic-leg-again-pinellas-jail'},
{'date': '2026-12-27',
 'place': 'Orlando',
 'county': 'Orange',
 'emoji': '🎮',
 'headline': 'The fight was over whose turn it was on the PS5. Police say it ended with his bedding on fire in a cooler.',
 'blurb': 'Orlando police say the 18-year-old broke stove glass and windows during the argument with his brother, set his bedding on fire, '
          "carried it to a cooler out back and damaged his grandmother's car, then ran off shoeless. No one was hurt. He is presumed "
          'innocent.',
 'charge': 'Arson of an occupied structure; resisting an officer without violence',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/29/ps5-argument-leads-to-arson-charges-for-orlando-teen/',
 'story': 'orlando-man-ps5-fight-brother-burning-bedding-cooler-arson'},
{'date': '2026-12-28',
 'place': 'Estero',
 'county': 'Lee',
 'emoji': '🏎️',
 'headline': 'A Corvette and a Porsche walked into a 45 mph zone. Deputies say radar caught the Corvette at 110.',
 'blurb': 'Lee County deputies say they watched a white Corvette Stingray and a white Porsche 911 race on Corkscrew Road near Miromar '
          'Outlets Monday morning. The 38-year-old Corvette driver was arrested and her car impounded; the Porsche driver has not been '
          'identified. She is presumed innocent.',
 'charge': 'Street racing, dangerous excessive speeding',
 'source_name': 'WINK News',
 'source_url': 'https://www.winknews.com/news/lee/corvette-driver-accused-of-racing-porsche-at-110-mph-on-corkscrew-road/article_987e79b9-3ab4-4994-a7f9-7dc66750b4f2.html',
 'image_prompt': 'Photorealistic, over-the-top scene on a wide sunny Southwest Florida road lined with palms and an outlet mall in the '
                 'background: a white mid-engine sports car and a white rear-engine sports coupe side by side in a blur of speed, heat '
                 'shimmer and smoke behind them, while a fictional deputy on the roadside lowers a radar gun with his jaw dropped and '
                 'sunglasses sliding down his nose, cinematic action-movie news-photo look, vivid Florida colors, invented fictional '
                 'people only, no logos, no readable text'},
{'date': '2026-12-29',
 'place': 'Bradenton',
 'county': 'Manatee',
 'emoji': '🚗',
 'headline': 'The ride home from the hair salon should have cost about $18. Police say the Uber driver charged her $26,522.50.',
 'blurb': 'Bradenton police say the 41-year-old told the 90-year-old rider her card was declined, took her credit card and ran $25,000 '
          'through Square, then admitted he targeted her because she lived in a retirement home. He is presumed innocent.',
 'charge': 'Exploitation of an elderly person or disabled adult',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/bradenton-uber-driver-accused-charging-90-year-old-26k-ride-police',
 'story': 'bradenton-uber-driver-charged-90-year-old-26k-ride-home-hair-salon'},
{'date': '2026-12-28',
 'place': 'Dania Beach',
 'county': 'Broward',
 'emoji': '🃏',
 'headline': 'His co-workers were hunting for missing headphones. The deputies say the cameras turned up $9,400 in missing trading cards.',
 'blurb': "The Broward Sheriff's Office says the 48-year-old warehouse worker took cases of baseball and Marvel cards from the Dania Beach "
          'card-breaking business where he worked and sold them. He is presumed innocent.',
 'charge': 'Grand theft ($5,000 to $10,000)',
 'source_name': 'Local 10 News',
 'source_url': 'https://www.local10.com/news/local/2026/12/29/delray-beach-man-accused-of-stealing-over-9k-in-trading-cards-from-dania-beach-business/',
 'image_prompt': 'Photorealistic, over-the-top scene inside a cluttered South Florida trading card warehouse lit by ring lights and '
                 'livestream cameras: towering shelves of sealed card boxes with a glaring empty gap, fictional employees on hands and '
                 'knees searching under desks for a pair of headphones, while on a security monitor a fictional man tiptoes away hugging a '
                 'stack of sealed card cases, cinematic comedic news-photo look, invented fictional people only, no logos, no readable '
                 'text'},
{'date': '2026-12-28',
 'place': 'Naples',
 'county': 'Collier',
 'emoji': '🔧',
 'headline': 'He supervised Naples stormwater, police say. The $405,776.40 in city purchases somehow became auto shop tools.',
 'blurb': 'Naples police say the 37-year-old former supervisor split purchase orders to dodge bidding rules and used coworkers\' city '
          'cards, and the high-end mechanic tools ended up at his own repair business. He is presumed innocent.',
 'charge': 'Communications fraud, grand theft, criminal use of personal identification information (2 counts)',
 'source_name': 'WBBH Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-fraud-auto-tool-work-naples/74805930',
 'story': 'naples-stormwater-supervisor-405k-city-money-auto-shop-tools'},
{'date': '2026-12-28',
 'place': 'Daytona Beach',
 'county': 'Volusia',
 'emoji': '🛍️',
 'headline': 'The argument was about how his liquor got bagged. Police say it ended with a gun, a traffic stop and a nap on the patrol '
             'car.',
 'blurb': 'Daytona Beach police say surveillance video shows the 50-year-old pointing a handgun at two clerks, and an officer later '
          'spotted his car driving past the same store. Police say he rested his head on the cruiser and snored. He is presumed innocent.',
 'charge': 'DUI, refusal to submit to testing, possession of a firearm by a convicted felon, aggravated assault (2 counts)',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/28/new-video-florida-driver-arrested-after-liquor-disagreement-escalates/',
 'story': 'daytona-beach-man-liquor-bagging-dispute-gun-snored-on-patrol-car'},
{'date': '2026-12-26',
 'place': 'Cape Coral',
 'county': 'Lee',
 'emoji': '🥊',
 'headline': 'He nearly hit several mailboxes, police say. Then he blew .308 and shadowboxed the air in the holding cell.',
 'blurb': 'Cape Coral police say a tipster flashed headlights at an officer to report the swerving car, and officers found an empty '
          'tequila bottle under the passenger seat. Breath tests came back .308 and .320, about four times the limit. He is presumed '
          'innocent.',
 'charge': 'DUI with a BAC of .15 or higher',
 'source_name': 'Cape Coral Police Department',
 'source_url': 'https://capecops.com/2026/12/28/man-arrested-for-dui-after-bac-is-four-times-the-legal-limit/',
 'image_prompt': 'Photorealistic, over-the-top scene inside a plain Florida police holding cell under fluorescent light: a fictional man '
                 'in a rumpled button-down shirt throwing wild punches at the empty air like a boxer, staggering off-balance, while a '
                 'fictional police officer watches through the cell window with a deadpan expression, an empty glass bottle visible on a '
                 'desk outside, cinematic comedic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-25',
 'place': 'Wesley Chapel',
 'county': 'Pasco',
 'emoji': '🏍️',
 'headline': 'He revved his motorcycle twice at a passing trooper. FHP says four minutes later he was on the hood of an SUV.',
 'blurb': "Troopers say the 19-year-old's bike had no plate, his license was suspended, he had no motorcycle endorsement and the "
          'registration expired in 2023. He ran two red lights before the crash, FHP says. He is presumed innocent.',
 'charge': 'Felony fleeing or eluding, reckless driving with damage, driving with suspended license, no motorcycle endorsement, failure to '
           'register',
 'source_name': 'WTSP',
 'source_url': 'https://www.yahoo.com/news/articles/video-19-old-revs-motorcycle-223246265.html',
 'story': 'wesley-chapel-motorcyclist-revved-past-trooper-crashed-onto-suv-hood'},
{'date': '2026-12-25',
 'place': 'I-4 near Bartow',
 'county': 'Polk',
 'emoji': '🥄',
 'headline': 'Clocked at 110 mph on Christmas morning, she stopped in the middle of I-4 and told deputies a spoon fell out of her '
             'glovebox.',
 'blurb': 'Polk deputies say the 44-year-old Riverview woman was tailgating and forcing drivers to swerve, then kept asking if she was '
          'going to jail while handcuffed in the patrol car. She is presumed innocent.',
 'charge': 'DUI, reckless driving, dangerous excessive speed',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/riverview-woman-clocked-at-110-mph-on-i-4-spends-christmas-in-polk-county-jail-sheriff-says/',
 'story': 'riverview-woman-110-mph-i-4-christmas-spoon-glovebox-dui'},
{'date': '2026-12-23',
 'place': 'Palm Springs',
 'county': 'Palm Beach',
 'emoji': '🩴',
 'headline': 'He ran from a three-car crash, police say. Witnesses say he left a slipper behind and his shorts were falling down.',
 'blurb': 'Palm Springs police say the 20-year-old jumped a median in a BMW, hit two cars and fled on foot as boxes of vape products fell '
          'from his backpack. Officers say they found THC vapes and gummies when they caught him. He is presumed innocent.',
 'charge': 'Possession of a controlled substance; leaving the scene of a crash with property damage; driving with a suspended license; '
           'driving without a valid license; resisting an officer without violence',
 'source_name': 'CBS12',
 'source_url': 'https://cbs12.com/newsletter-daily/west-palm-beach-man-arrested-hit-and-run-three-car-crash-abandoned-slipper-falling-shorts-thc-vape-products-pablo-xavier-flores-palm-springs-police-florida-crime-news-december-28-2026',
 'story': 'palm-springs-man-fled-crash-lost-slipper-shorts-falling-thc-vapes'},
{'date': '2026-12-18',
 'place': 'Boynton Beach',
 'county': 'Palm Beach',
 'emoji': '⛳',
 'headline': 'Golf cart DUI stop: police say he blew .121, was "carefree, humming," and asked if that meant "half a drink."',
 'blurb': 'Boynton Beach police say the 73-year-old was swerving between the lane, fog line and bike lane on Federal Highway after two '
          'beers at dinner. Asked if he had been operating a motor vehicle, his handwritten answer appears to be "golf cart." He is '
          'presumed innocent.',
 'charge': 'DUI',
 'source_name': 'BocaNewsNow',
 'source_url': 'https://bocanewsnow.com/2026/12/26/delray-beach-man-charged-with-dui-on-golf-cart-in-boynton-beach/',
 'image_prompt': 'Photorealistic, over-the-top night scene on a palm-lined South Florida highway: a fictional cheerful retiree in a '
                 'Hawaiian shirt behind the wheel of a white golf cart drifting across a bike lane, blue police lights glowing behind him, '
                 'an officer standing by holding a breath-test device with a patient expression while the man smiles and hums with eyes '
                 'half closed, string lights from a waterfront restaurant in the background, cinematic news-photo look, invented fictional '
                 'people only, no logos, no readable text'},
{'date': '2026-12-27',
 'place': 'Mulberry',
 'county': 'Polk',
 'emoji': '🛒',
 'headline': 'Same Walmart, 12 times in two months. Deputies say the video review found him again and again.',
 'blurb': 'Polk County deputies say a single theft at the Mulberry Walmart led detectives to video of the 48-year-old Lakeland man on 11 '
          'other dates, for $524.08 in merchandise total. He is presumed innocent.',
 'charge': 'Defrauding to obtain property (12 counts)',
 'source_name': 'West Orlando News',
 'source_url': 'https://westorlandonews.com/central-florida-man-arrested-for-12-retail-thefts-from-same-store/',
 'image_prompt': 'Photorealistic, over-the-top scene of a security office at a big-box store in rural Polk County, Florida: a wall of a '
                 'dozen surveillance monitors all showing the same fictional man in the same ball cap pushing a shopping cart on different '
                 "days, a fictional sheriff's detective leaning in with a cup of coffee and raised eyebrows, cinematic news-photo "
                 'lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-24',
 'place': 'Coral Springs',
 'county': 'Broward',
 'emoji': '🚙',
 'headline': 'He reported his rental Jeep stolen. Police say it was parked out front and his dad had the keys because he was drunk.',
 'blurb': 'Coral Springs police say the 31-year-old kept calling 911 with officers already on scene, set off the Jeep alarm, then damaged '
          'a light and flooded the holding cells with urine. He is presumed innocent.',
 'charge': 'Charges not listed in the published report',
 'source_name': 'Coral Springs Talk',
 'source_url': 'https://coralspringstalk.com/coral-springs-man-911-urine-police-christmas-eve-arrest-64002',
 'story': 'coral-springs-man-reported-jeep-stolen-dad-had-keys-911-holding-cell'},
{'date': '2026-12-05',
 'place': 'Tampa',
 'county': 'Hillsborough',
 'emoji': '🏎️',
 'headline': '117 mph in a 35 on Bayshore Boulevard in a McLaren. Tampa police say the driver was mostly worried about his watch.',
 'blurb': 'Records show a 35-year-old Maryland man was clocked by radar at 2:49 a.m. and later blew .176 and .179, according to the '
          'report; Tampa police shared the bodycam before Christmas. He is presumed innocent.',
 'charge': 'Dangerous excessive speeding, DUI',
 'source_name': 'Yahoo News (Guessing Headlights)',
 'source_url': 'https://www.yahoo.com/news/articles/florida-supercar-driver-caught-going-221101790.html',
 'image_prompt': 'Photorealistic, over-the-top night scene on a palm-lined Tampa waterfront boulevard: a gleaming white exotic supercar '
                 'with no badges pulled over under streetlights, police lights flashing blue and red across the bay, a fictional man in a '
                 'flashy shirt holding up his wrist and staring anxiously at a huge sparkling wristwatch while a patient officer holds a '
                 'clipboard, long balustrade along the bay, cinematic news-photo look, invented fictional people only, no logos, no '
                 'readable text'},
{'date': '2026-12-27',
 'place': 'Miami (Dadeland Mall)',
 'county': 'Miami-Dade',
 'emoji': '🛍️',
 'headline': "A detective went holiday shopping on his day off. The sheriff's office says he recognized a wanted man in the mall.",
 'blurb': 'Miami-Dade says the off-duty detective spotted a man wanted in an armed robbery and armed burglary at Dadeland and called in '
          'the "Operation Grinch Busters" team; a loaded handgun and suspected cocaine were recovered. He is presumed innocent.',
 'charge': 'Wanted in connection with armed robbery and armed burglary (new charges not yet announced)',
 'source_name': 'CBS12',
 'source_url': 'https://cbs12.com/news/off-duty-miami-dade-detective-wanted-felon-arrest-dadeland-mall-shopping-trip-estuardo-gonzalez-operation-grinch-busters-armed-robbery-burglary-south-florida-crime-news-december-27-2026',
 'image_prompt': 'Photorealistic, over-the-top scene inside a bright South Florida shopping mall decorated for the holidays: a fictional '
                 'off-duty detective in a casual polo shirt holding shopping bags and a giant pretzel, eyes narrowing as he recognizes '
                 'someone across the crowded concourse, a fictional man in a hoodie freezing mid-step, uniformed officers quietly closing '
                 'in from both sides past a giant Christmas tree, cinematic news-photo look, invented fictional people only, no logos, no '
                 'readable text'},
{'date': '2026-12-15',
 'place': 'Palm Coast',
 'county': 'Flagler',
 'emoji': '📦',
 'headline': 'She took the package and left an empty box in its place. Deputies say the empty box was stolen too, and her probation officer '
             'recognized her.',
 'blurb': 'Flagler County deputies say a 46-year-old Port Orange woman on felony probation swapped a Banton Lane porch package for an empty box '
          'lifted from a nearby home; her probation officer confirmed it was her on video. She is presumed innocent.',
 'charge': 'Felony petit theft (two counts)',
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/port-orange-woman-charged-with-felony-petit-theft-after-porch-heist/75W3URCH4NBKXETGSVYOJYUUTY/',
 'story': 'palm-coast-porch-pirate-empty-box-swap-probation-officer-identifies'},
{'date': '2026-12-23',
 'place': 'Lee County',
 'county': 'Lee',
 'emoji': '🦜',
 'headline': 'The 36-year-old cockatoo bit him. Deputies say he answered with glass cleaner and fire, then blamed a burning rope.',
 'blurb': "Lee County deputies say a 21-year-old overnight guest sprayed a family friend's cockatoo, Twin, with soap and glass cleaner and burned "
          'the inside of its cage. Twin is expected to fully recover. He is presumed innocent.',
 'charge': 'Aggravated animal cruelty',
 'source_name': 'FOX (KTVU)',
 'source_url': 'https://www.ktvu.com/news/florida-man-arrested-accused-setting-fire-friends-cockatoo-after-being-bitten',
 'story': 'lee-county-man-cockatoo-bit-him-glass-cleaner-burned-cage-twin'},
{'date': '2026-12-24',
 'place': 'Lake Worth Beach',
 'county': 'Palm Beach',
 'emoji': '🚪',
 'headline': "Deputies say he pried open the same woman's door twice in three days. The second time he left a bloodstained shirt on her bed.",
 'blurb': 'Palm Beach County deputies say a Miramar man first broke in while she hid in the bathroom, then came back while she was away and took a '
          'makeup box and handbag; surveillance showed a white Lexus both times. He is presumed innocent.',
 'charge': 'Burglary of an occupied dwelling (two counts), criminal mischief, petit theft',
 'source_name': 'CBS12',
 'source_url': 'https://cbs12.com/news/local/miramar-man-arrested-accused-burglarizing-lake-worth-beach-woman-home-twice-three-days-upendra-ramlochan-bloodstained-shirt-palm-beach-county-florida-crime-news-december-25-2026',
 'image_prompt': 'Photorealistic, over-the-top night scene outside a small pastel Lake Worth Beach, Florida bungalow: a front door hanging slightly '
                 'pried open with splintered wood on the frame, a fictional man in dark clothes hurrying down the walkway hugging a sparkly makeup '
                 'box and a handbag, a white sedan waiting at the curb with its lights on, a porch light glowing, palm fronds overhead, '
                 'security-camera angle with cinematic lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-22',
 'place': 'Ocala',
 'county': 'Marion',
 'emoji': '🛹',
 'headline': "Found passed out in a Hummer at a Circle K, he told police Hulk Hogan's attorney was his attorney. The breath tests disagreed.",
 'blurb': "Ocala police say 'Jackass' star Bam Margera was found asleep in the driver's seat with the keys beside him, refused field sobriety "
          'exercises, then blew .184 and .172 at the jail. He is presumed innocent.',
 'charge': 'DUI, third or subsequent offense (felony)',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/bam-margera-arrested-ocala-police-charge-actor-felony-dui',
 'story': 'bam-margera-ocala-circle-k-felony-dui-hulk-hogan-attorney'},
{'date': '2026-12-15',
 'place': 'Miami-Dade',
 'county': 'Miami-Dade',
 'emoji': '🎧',
 'headline': 'She finished the driver license exam in 17 minutes. The manager noticed the earpiece, the cord and the strange shirt button.',
 'blurb': 'Miami-Dade deputies say a 32-year-old woman taking the written test at a state driver license office had an earpiece and a recording '
          'device; the office manager flagged her before she could celebrate. She is presumed innocent.',
 'charge': 'Cheating; unlawful use of a communications device',
 'source_name': 'NBC 6 Miami',
 'source_url': 'https://www.nbcmiami.com/news/local/miami-dade-woman-arrested-after-allegedly-cheating-on-drivers-license-exam/3901455/',
 'image_prompt': 'Photorealistic, over-the-top scene in a fluorescent-lit Florida DMV testing room: a fictional woman at a computer kiosk wearing an '
                 'oversized blazer with one comically large glowing button camera, a thin black wire running from her ear down her neck, a fictional '
                 'office manager peering over a cubicle wall with narrowed eyes and a magnifying glass, rows of bored test takers behind them, '
                 'cinematic movie-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-11',
 'place': 'Daytona Beach',
 'county': 'Volusia',
 'emoji': '📦',
 'headline': 'Out delivering Amazon packages at 1:30 a.m., she was reported swerving and running red lights. Police say the packages had to be '
             'redelivered.',
 'blurb': 'Daytona Beach police say a 47-year-old delivery driver failed field sobriety tests and officers found a blue straw with white residue; '
          'packages meant for Geneva and Mims went back to Amazon. She is presumed innocent.',
 'charge': 'DUI; possession of cocaine; possession of drug paraphernalia',
 'source_name': 'FOX 35 Orlando',
 'source_url': 'https://www.fox35orlando.com/news/amazon-delivery-driver-arrested-dui-cocaine-charges-daytona-beach',
 'image_prompt': 'Photorealistic, over-the-top late-night traffic stop on a palm-lined Daytona Beach street: a small hatchback stuffed to the '
                 'ceiling with brown cardboard delivery boxes, a few tumbling out the open hatch onto the road, a fictional woman in a reflective '
                 'vest standing beside it doing a wobbly heel-to-toe walk, a fictional officer watching with a flashlight, red and blue lights '
                 'washing over everything, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-24',
 'place': 'Fort Pierce',
 'county': 'St. Lucie',
 'emoji': '⛽',
 'headline': 'An off-duty deputy driving on Christmas Eve recognized a stolen fuel trailer rolling by. From a report.',
 'blurb': 'St. Lucie County deputies say an off-duty deputy on Midway Road spotted a vehicle towing a fuel trailer he recognized from a '
          'stolen-property report; two men accused of hauling it across St. Lucie and Okeechobee counties trying to sell the fuel and trailer were '
          'arrested near Citrus Avenue. Both are presumed innocent.',
 'charge': 'Dealing in stolen property (both); one also faces tampering with evidence and cocaine possession',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/off-duty-st-lucie-county-sheriffs-office-deputy-christmas-eve-stolen-fuel-trailer-two-men-arrested-james-brewer-christopher-chambley-okeechobee-county-florida-news-december-25-2026',
 'image_prompt': 'Photorealistic, over-the-top Christmas Eve scene on a two-lane Florida road lined with palm trees and citrus groves: a dusty '
                 'pickup truck towing a big shiny fuel tank trailer covered in a giant red bow, a fictional off-duty deputy in a Hawaiian shirt and '
                 'Santa hat in the car behind it doing a dramatic double take and pointing, patrol cars with flashing lights closing in ahead, '
                 'golden late-afternoon light, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-23',
 'place': 'Kissimmee',
 'county': 'Osceola',
 'emoji': '🟢',
 'headline': "A green laser met a sheriff's aircraft overhead. The aircraft had a better view of him than he had of it.",
 'blurb': "Kissimmee police say a sheriff's aviation crew helping officers with an investigation reported a green laser aimed at the pilot, then "
          'guided officers to the spot; police say the man confessed. He is presumed innocent.',
 'charge': 'Pointing a laser at a driver or pilot (felony)',
 'source_name': 'News 6 WKMG',
 'source_url': 'https://www.clickorlando.com/news/weird-news/2026/12/24/man-arrested-after-pointing-laser-at-osceola-county-sheriffs-pilot/',
 'image_prompt': 'Photorealistic, over-the-top night scene in a Kissimmee, Florida, apartment parking lot: a fictional man in shorts and flip-flops '
                 "pointing a tiny green laser beam up at a small sheriff's aircraft overhead, while a huge white spotlight from the aircraft lands "
                 'squarely on him like a stage spotlight, his face frozen in surprise, patrol cars pulling in, palm trees silhouetted, cinematic '
                 'movie-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-20',
 'place': 'Davenport',
 'county': 'Polk',
 'emoji': '🚪',
 'headline': 'Deputies say the marijuana was tucked in the car door handle. The driver works at a juvenile detention center.',
 'blurb': 'Polk County deputies say a 20-year-old Department of Juvenile Justice employee driving a car whose owner had a suspended license admitted '
          'his own license was suspended too, and cannabis turned up in the passenger door handle. Sheriff Grady Judd called it a shame and a '
          'disappointment. He is presumed innocent.',
 'charge': 'Possession of cannabis; possession of drug paraphernalia; driving with a suspended license',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/florida-juvenile-justice-officer-arrested-after-polk-county-deputies-spot-marijuana-in-car-door-handle/',
 'image_prompt': 'Photorealistic, over-the-top Sunday-morning traffic stop on a sunny Polk County, Florida, road: a gray sedan pulled over, a '
                 'fictional deputy crouching and peering into the passenger door handle with a flashlight like an archaeologist, a comically large '
                 'green leafy bundle poking out of the door pocket, a fictional young driver gripping the wheel with an awkward smile, palm trees '
                 'and a bright blue sky, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-21',
 'place': 'St. Cloud',
 'county': 'Osceola',
 'emoji': '📦',
 'headline': 'About 80 packages swiped since November. Police say a FedEx driver noticed he was being followed.',
 'blurb': 'St. Cloud police say a 44-year-old man hit porches at 11 locations; a witness photographed his plate moments after a FedEx drop-off, and '
          'officers arrested him leaving a bank Monday. The chief says he will spend Christmas in jail. He is presumed innocent.',
 'charge': 'Burglary of a dwelling (9 counts); petit theft (8 counts); grand theft; violation of probation',
 'source_name': 'WESH 2',
 'source_url': 'https://www.wesh.com/article/st-cloud-porch-pirate-arrested-stolen-gifts/74774070',
 'story': 'st-cloud-porch-pirate-80-packages-11-locations-arrested-at-bank'},
{'date': '2026-12-21',
 'place': 'Boynton Beach',
 'county': 'Palm Beach',
 'emoji': '🔨',
 'headline': 'Police say she hit a man with a hammer on a canal walk. Her reason, per the affidavit: he smiled at her.',
 'blurb': 'Boynton Beach police say a woman struck a 56-year-old man in the back of the head near the Lake Ida Canal, then threatened an officer '
          'with the hammer and was tased. The man was treated for a deep cut. She is presumed innocent.',
 'charge': 'Aggravated battery with a deadly weapon; aggravated assault on a law enforcement officer; battery on an officer; resisting without '
           'violence',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/boynton-beach-woman-accused-of-hitting-man-with-hammer-after-he-smiled-at-her-florida-news-local-news-florida-crime-local-crime',
 'story': 'boynton-beach-woman-hammer-man-smiled-at-her-lake-ida-canal'},
{'date': '2026-12-22',
 'place': 'Bradenton',
 'county': 'Manatee',
 'emoji': '🏚️',
 'headline': 'Pulled over for window tint. Deputies say he drove off, hit a parked vehicle, and left a house visibly leaning.',
 'blurb': 'Manatee County deputies say a 44-year-old man stopped on Fifth Street West for dark tint drove away when told to get out, crashed into a '
          'parked vehicle near a home and ran; he was caught a short time later. No other injuries were reported. He is presumed innocent.',
 'charge': 'Failure to obey an order to stop; obstruction without violence; drug charge',
 'source_name': 'WWSB ABC7 Sarasota',
 'source_url': 'https://www.mysuncoast.com/2026/12/22/two-trucks-crash-into-bradenton-home/',
 'image_prompt': 'Photorealistic, over-the-top afternoon scene on a Bradenton, Florida, residential street: a pickup truck with very dark tinted '
                 'windows crumpled against a parked car that has been shoved into the front wall of a small stucco house, the house leaning '
                 'comically to one side, a fictional deputy standing by a patrol car holding a small window-tint meter and staring at the wreck, '
                 'palm trees and Christmas lights on the roofline, cinematic news-photo look, invented fictional people only, no logos, no readable '
                 'text'},
{'date': '2026-12-23',
 'place': 'Miami (PortMiami)',
 'county': 'Miami-Dade',
 'emoji': '⌚',
 'headline': "Cruise passenger, 73, accused of pocketing a $23,000 Rolex from the ship's jewelry store. He said it was to show his wife.",
 'blurb': 'Deputies say surveillance showed the Ontario man reach into an unsecured case aboard the Norwegian Jewel and walk out; security found the '
          'watch in his cabin suitcase, and he was arrested when the ship docked at PortMiami. He is presumed innocent.',
 'charge': 'Grand theft (second degree)',
 'source_name': 'CBS News Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/norwegian-cruise-line-passenger-arrested-in-miami-accused-of-stealing-23000-rolex/',
 'image_prompt': 'Photorealistic, over-the-top scene inside a glittering cruise ship jewelry boutique at night: a fictional older man in a Hawaiian '
                 'shirt and boat shoes casually sliding a gleaming gold wristwatch into his shorts pocket next to an open glass display case, a '
                 'ceiling security camera aimed right at him, the ocean visible through a porthole window, a fictional ship security officer peeking '
                 'around a pillar, cinematic security-camera-meets-movie-still look, invented fictional people only, no logos, no brand names, no '
                 'readable text'},
{'date': '2026-12-22',
 'place': 'Doral',
 'county': 'Miami-Dade',
 'emoji': '🍣',
 'headline': 'Police say he fired at another driver in a road rage dispute, then came back because he still wanted his sushi burger.',
 'blurb': 'Police say a 44-year-old Mercedes driver shot into another car on Northwest 97th Avenue Tuesday afternoon and kept telling investigators '
          'about his mission to pick up a sushi burger from a nearby restaurant. He is presumed innocent.',
 'charge': 'Attempted murder',
 'source_name': 'Local 10 News (WPLG)',
 'source_url': 'https://www.local10.com/news/local/2026/12/24/benz-driver-on-sushi-burger-mission-fires-at-man-in-doral-road-rage-incident-cops-say/',
 'image_prompt': 'Photorealistic, over-the-top Doral, Florida, afternoon scene on a wide palm-lined commercial road: a fictional man in sunglasses '
                 'sitting in a sleek silver luxury sedan staring longingly across the street at a glowing sushi restaurant, a giant surreal sushi '
                 'burger with rice buns floating like a mirage above the storefront, police cars with lights on boxing in his car, a fictional '
                 'officer holding a notepad and looking exasperated, cinematic movie-still look, no weapons shown, invented fictional people only, '
                 'no logos, no readable text'},
{'date': '2026-12-24',
 'place': 'Fort Pierce',
 'county': 'St. Lucie',
 'emoji': '🪙',
 'headline': 'A Christmas Eve hunt for loose change at 2 a.m. Deputies say the victim wrote down his license plate.',
 'blurb': 'St. Lucie County deputies say a 42-year-old man went through two vehicles parked in a driveway on Winter Garden Parkway around 2 a.m. Christmas '
          "Eve, taking loose change, then drove off in a white SUV. The victim got the plate, deputies went to the owner's address and made the arrest. He is "
          'presumed innocent.',
 'charge': 'Burglary (2 counts); theft',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/christmas-eve-coin-theft-land-fort-pierce-man-behind-bars',
 'image_prompt': 'Photorealistic, over-the-top 2 a.m. scene in a quiet Florida driveway lit by porch light and Christmas lights: a fictional man in a hoodie '
                 'leaning deep into an open car door, pockets bulging and coins spilling onto the pavement, a white SUV idling at the curb, and in the '
                 'foreground a fictional homeowner in a robe and slippers squinting through a window and writing on a notepad, inflatable snowman glowing on '
                 'the lawn, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-23',
 'place': 'Fort Pierce',
 'county': 'St. Lucie',
 'emoji': '🐕',
 'headline': 'He had been reported missing. Deputies say they found him trying to steal a motorcycle, then dunking K-9 Mak in a pond.',
 'blurb': "St. Lucie County deputies say a 31-year-old man fought a resident over a motorcycle on Dunn Road, ran into a pasture pond and held K-9 Mak's head "
          "underwater several times. Mak wasn't seriously hurt, and the man was officially recovered as a missing person. He is presumed innocent.",
 'charge': 'Battery causing bodily harm; resisting an officer without violence; criminal attempt; interference with a police animal',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/missing-man-arrested-after-submerging-sheriffs-k-9-in-pond-during-burglary-pursuit-slcso',
 'story': 'fort-pierce-missing-man-found-motorcycle-theft-k9-mak-pond'},
{'date': '2026-12-21',
 'place': 'Lehigh Acres',
 'county': 'Lee',
 'emoji': '🐕',
 'headline': 'Deputies say he tried to break into the wrong house. The two Dobermans who lived there chased him down the street.',
 'blurb': "Lee County deputies say the man tried to break into a home on Sixth Street West and damaged the property; a neighbor's video "
          "shows the family's two Dobermans chasing him before he ran out of the backyard and shut the fence. He is presumed innocent.",
 'charge': 'Burglary; animal cruelty',
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/video-dog-chase-arrest-burglary-cruelty-florida/74775266',
 'image_prompt': 'Photorealistic, over-the-top suburban Lehigh Acres street scene in harsh midday sun: a fictional man in a hoodie '
                 'sprinting down the middle of a sandy residential road with two sleek black-and-tan Dobermans in full gallop right behind '
                 'him, ears up, a chain-link fence gate swinging open, a neighbor filming from a driveway with a phone, palm trees and '
                 'ranch houses, motion blur, cinematic phone-snapshot look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-22',
 'place': 'Hollywood',
 'county': 'Broward',
 'emoji': '⛳',
 'headline': 'He was mad about stray golf balls flying over the road. Police say his Facebook comment about city leaders got him arrested.',
 'blurb': 'Police say the 67-year-old, upset that golf balls were hitting people walking on North 17th Avenue, posted a comment '
          "threatening Hollywood's mayor and commissioners in a thread about the city's flood response. He was held on $5,000 bond and is "
          'presumed innocent.',
 'charge': 'Arrested over a threatening Facebook post (specific charge not listed in reports)',
 'source_name': 'Local 10 News (WPLG)',
 'source_url': 'https://www.local10.com/news/local/2026/12/23/we-need-to-kill-them-man-upset-about-stray-golf-balls-threatens-hollywood-officials-cops-say/',
 'image_prompt': 'Photorealistic, over-the-top scene on a sunny South Florida residential street beside a golf course: dozens of white '
                 'golf balls raining down over a chain-link fence onto the sidewalk like hail, a fictional older man in a visor and polo '
                 'shirt glaring at his phone and typing furiously in all caps, palm trees and a city hall dome in the far distance, nobody '
                 'hurt, cinematic phone-snapshot look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-22',
 'place': 'Miami Beach',
 'county': 'Miami-Dade',
 'emoji': '🧾',
 'headline': 'Stopped in a crosswalk on Collins Avenue. Police say the trunk held 736 fake checks and a notebook of signature practice.',
 'blurb': 'Miami Beach police say the 12:50 a.m. stop turned up about $996,787 in suspected fake checks, 23 suspect credit cards, six fake '
          'passport cards and two handguns; police say the driver was asked for her license seven times. Both women are presumed innocent.',
 'charge': 'Driver: large-scale fraud, check forgery, using another person’s ID, resisting without violence and more; passenger: gun '
           'possession by a convicted felon',
 'source_name': 'CBS Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/miami-beach-traffic-stop-two-arrested-fake-checks-guns-fake-ids/',
 'image_prompt': 'Photorealistic, over-the-top late-night scene on a neon-lit Miami Beach street: the open trunk of a gray sedan with '
                 'dark-tinted windows overflowing with hundreds of blank paper checks spilling onto the asphalt and fluttering in the '
                 'ocean breeze, a spiral notebook on top filled with looping practice scribbles that are not readable, police lights '
                 'washing everything pink and blue, art deco hotels glowing behind, cinematic news-photo look, invented fictional people '
                 'only, no logos, no readable text'},
{'date': '2026-12-20',
 'place': 'Jupiter',
 'county': 'Palm Beach',
 'emoji': '🥯',
 'headline': 'Four men, one golf cart, no headlights and $133 worth of bagels. Police say the bagel guy followed them right to the traffic '
             'stop.',
 'blurb': 'Jupiter police say one man was holding a bagel and another had two big bags when officers stopped the cart on a sidewalk before '
          'dawn; a Bagel Boyz employee said the bags came from his delivery van. All four, ages 20 and 21, are presumed innocent.',
 'charge': 'Burglary of an unoccupied conveyance (felony)',
 'source_name': 'CBS12 News (WPEC)',
 'source_url': 'https://cbs12.com/news/local/bagel-bandits-four-arrested-in-jupiter-after-alleged-bagel-heist-golf-cart-getaway',
 'story': 'jupiter-bagel-heist-golf-cart-getaway-four-arrested'},
{'date': '2026-12-22',
 'place': 'Cape Coral',
 'county': 'Lee',
 'emoji': '🕺',
 'headline': 'Police say a palm tree stopped her car. Then, during the walk-and-turn test, she started to moonwalk.',
 'blurb': 'Cape Coral police say the 25-year-old hit a palm tree on Cape Coral Parkway, had a mixed drink in a Stanley bottle, and blew '
          '0.162 and 0.167. She is presumed innocent.',
 'charge': 'DUI (0.15 or higher); DUI with property damage',
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/cape-coral-pkwy-dui-palm-tree-crash-moonwalk/74772087',
 'story': 'cape-coral-woman-moonwalks-during-dui-sobriety-test-palm-tree'},
{'date': '2026-12-20',
 'place': 'Pinellas Park',
 'county': 'Pinellas',
 'emoji': '📺',
 'headline': "TV night got awkward when her boyfriend brought up the time she called him by her ex's name. Police say the doors paid for "
             'it.',
 'blurb': 'Pinellas Park police say the 23-year-old attacked her boyfriend and broke ceramic decorations, a soap dispenser and two '
          'interior doors, more than $1,400 in damage. She was released on $7,500 bond and is presumed innocent.',
 'charge': 'Domestic battery; criminal mischief',
 'source_name': 'WTSP 10 Tampa Bay via Yahoo News',
 'source_url': 'https://www.yahoo.com/news/us/articles/florida-woman-accused-attacking-boyfriend-154051460.html',
 'image_prompt': 'Photorealistic, over-the-top living room scene in a small Florida home at night lit by the blue glow of a big TV: a '
                 'couch with a scattered bowl of popcorn, shattered ceramic seashell decorations and a broken soap dispenser on the floor, '
                 'an interior door hanging crooked off one hinge, a TV remote frozen mid-air in a dramatic spotlight, palm frond shadows '
                 'on the wall, nobody injured shown, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-19',
 'place': 'Cape Coral',
 'county': 'Lee',
 'emoji': '🅿️',
 'headline': "Two men, one parking space at Hobby Lobby. Police say one ended up hanging from the other's SUV door handle.",
 'blurb': 'Cape Coral police say the pedestrian grabbed the SUV door handle after the argument and fell when it sped off; the 45-year-old '
          'driver, who says he was scared, left and later came back. He is presumed innocent.',
 'charge': 'Leaving the scene of a crash involving injury',
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/cape-coral-hobby-lobby-pedestrian-crash/74771658',
 'image_prompt': 'Photorealistic, over-the-top sunny afternoon in a Florida craft-store shopping plaza parking lot: one single empty '
                 'parking space glowing under a heavenly spotlight beam like a holy relic, a white SUV and a fictional man in shorts and '
                 'flip-flops facing off on either side of it with exaggerated glares, shopping carts full of plastic flowers and holiday '
                 'garlands, palm trees and puffy clouds, cinematic news-photo look, no one hurt shown, invented fictional people only, no '
                 'logos, no readable text'},
{'date': '2026-11-03',
 'place': 'Leesburg',
 'county': 'Lake',
 'emoji': '📜',
 'headline': 'Investigators say the dying man signed his house away from the ICU. The notary on the deed was in prison at the time.',
 'blurb': "Lake County investigators say a forged transfer-on-death deed gave the 50-year-old a 64-year-old man's home, notarized with a "
          "jailed notary's stamp. A judge voided it; she pleaded not guilty and is presumed innocent.",
 'charge': 'Exploitation of an elderly person',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/21/woman-accused-of-fraudulently-taking-dying-mans-lake-county-home-investigators-say/',
 'story': 'leesburg-dying-mans-home-deed-jailed-notary-stamp'},
 {'date': '2026-12-21',
 'place': 'Fort Lauderdale',
 'county': 'Broward',
 'emoji': '🔮',
 'headline': 'Police say the "spirits" only took cash, 43 payments and about $88,800 of it. The psychic\'s assistant was the psychic.',
 'blurb': 'Fort Lauderdale police say a TikTok "spiritual cleansing" that began at $635 turned into 10 months of payments, and that '
          '"Christine" never existed. The 36-year-old surrendered Monday and is presumed innocent.',
 'charge': 'Organized fraud, $50,000 or more',
 'source_name': 'CBS Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/fort-lauderdale-tiktok-psychic-scam-negative-spirits-fraud/',
 'story': 'fort-lauderdale-tiktok-psychic-negative-spirits-88800-scam'},
 {'date': '2026-12-20',
 'place': 'Winter Haven',
 'county': 'Polk',
 'emoji': '🪨',
 'headline': 'The neighbors argued over a rock in the shared yard. Police say the rock went through a window, then the guns came out.',
 'blurb': 'Winter Haven police say a 24-year-old woman viewed the shared green space on Lake Silver Drive as "her yard," threw a rock at '
          "the neighbors' window, and then she and a 24-year-old man threatened them with guns Sunday morning. Both are presumed innocent.",
 'charge': 'Aggravated assault with a deadly weapon (each); the man also faces criminal mischief',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/winter-haven-couple-charged-with-assault-after-allegedly-threatening-over-rock',
 'image_prompt': 'Photorealistic, over-the-top sunny Sunday morning outside a small multi-unit Florida home with a shared patch of lawn: '
                 'one ordinary gray landscaping rock sitting alone in the grass under a dramatic spotlight beam of sunlight, two groups of '
                 'fictional neighbors glaring at each other from their doorways on either side of it, a cracked window in the background, '
                 'a palm tree and a lake glinting behind the building, cinematic news-photo look, no weapons shown, invented fictional '
                 'people only, no logos, no readable text'},
 {'date': '2026-12-20',
 'place': 'Bunnell',
 'county': 'Flagler',
 'emoji': '🪳',
 'headline': 'Deputies opened the camper door to check on a fight. Deputies say they were greeted by a flying can of bug spray.',
 'blurb': 'Flagler County deputies say the 59-year-old yelled at them to leave, threw an insecticide can at them, then screamed and pulled '
          'away while being handcuffed. Sheriff Rick Staly promised anyone who tries it "a trip to the Green Roof Inn." She is presumed '
          'innocent.',
 'charge': 'Battery on a person 65 or older; aggravated assault on a law enforcement officer; resisting an officer with violence',
 'source_name': 'WFTV 9 Orlando',
 'source_url': 'https://www.wftv.com/news/local/bunnell-woman-arrested-after-allegedly-throwing-insecticide-deputies-during-camper-disturbance/TZVT2XXCWRHXVN7BP7NV75J4NM/',
 'image_prompt': 'Photorealistic, over-the-top night scene at an old camper trailer parked among pine trees on a rural North Florida road: '
                 'a generic unlabeled can of bug spray tumbling through the air in slow motion out of the camper door, two fictional '
                 'deputies ducking with exaggerated wide eyes, flashlight beams crossing, moths swirling in the porch light, cinematic '
                 'news-photo look, invented fictional people only, no logos, no readable text'},
 {'date': '2026-12-11',
 'place': 'Daytona Beach',
 'county': 'Volusia',
 'emoji': '📦',
 'headline': 'Police say a 911 caller spotted a car swerving and running red lights at 1:30 a.m. It was out delivering Christmas packages.',
 'blurb': 'Daytona Beach police say the 47-year-old Amazon delivery driver failed a field sobriety test and had a straw with white residue '
          'in the vehicle. Officers rescued the packages bound for Geneva and Mims and sent them back to Amazon. She is presumed innocent.',
 'charge': 'DUI; possession of cocaine; possession of drug paraphernalia',
 'source_name': 'FOX 35 Orlando',
 'source_url': 'https://www.fox35orlando.com/news/amazon-delivery-driver-arrested-dui-cocaine-charges-daytona-beach',
 'image_prompt': 'Photorealistic, over-the-top late-night Daytona Beach traffic stop under neon motel lights: a plain unmarked delivery '
                 'car stuffed to the roof with cardboard boxes wearing holiday bows, a few boxes spilling onto the road, fictional police '
                 'officers carefully carrying stacks of packages to safety like rescued puppies, a red traffic light glowing overhead and '
                 'palm trees swaying, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
 {'date': '2026-12-20',
  'place': 'Tampa',
  'county': 'Hillsborough',
  'emoji': '🛒',
  'headline': 'He said he fell asleep in the grocery aisle and got locked in. Deputies say the nap was followed by a drink.',
  'blurb': 'Deputies with a K-9 found the 36-year-old inside a closed store on East Fowler Avenue around 12:36 a.m. They say he later '
           'admitted he stayed until closing, then had a drink. He is presumed innocent.',
  'charge': 'Burglary of an unoccupied structure; possession of a controlled substance',
  'source_name': 'Patch (South Tampa)',
  'source_url': 'https://patch.com/florida/southtampa/man-arrested-after-claiming-he-fell-asleep-inside-tampa-grocery-store-sheriff',
  'story': 'tampa-man-fell-asleep-grocery-aisle-after-closing-had-a-drink'},
 {'date': '2026-12-20',
  'place': 'Port Charlotte',
  'county': 'Charlotte',
  'emoji': '🏁',
  'headline': 'Clocked at up to 126 mph in a 50, two drivers were asked why. Both reached for the same word: "stupid."',
  'blurb': 'A Charlotte County deputy says a black Camaro and an orange Challenger were racing side by side down a busy Tamiami Trail just '
           'after 8:30 p.m. Sunday. The drivers, a woman of 29 and a man of 39, are presumed innocent.',
  'charge': 'Racing on a highway; driving 100 mph or more in a way that threatens people or property ("super speeder" law), for each driver',
  'source_name': "Charlotte County Sheriff's Office",
  'source_url': 'https://ccsoblog.org/2026/12/21/two-super-speeders-arrested-after-street-race/',
  'image_prompt': 'Photorealistic, over-the-top night scene on a palm-lined Florida highway: one black and one orange unbranded muscle car '
                  'stopped nose to nose on the shoulder with smoke curling off the tires, a fictional woman and a fictional man standing '
                  'beside them with matching sheepish shrugs and hands on their foreheads, a fictional deputy between them holding a '
                  "smoking radar gun at arm's length, holiday lights wrapped around the palms and a long line of slow snowbird traffic "
                  'crawling past, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
 {'date': '2026-12-20',
  'place': 'Davenport',
  'county': 'Polk',
  'emoji': '🚗',
  'headline': "The deputies wanted the car's owner, whose license was suspended. The driver wasn't the owner. His license was suspended "
              'too.',
  'blurb': 'The 20-year-old works at a state juvenile detention center in Clearwater, the Polk sheriff says. Deputies say marijuana was '
           'sitting in the passenger door handle and that he admitted knowing about his license. He is presumed innocent.',
  'charge': 'Possession of cannabis; possession of drug paraphernalia; driving with a suspended license',
  'source_name': 'Tampa Free Press',
  'source_url': 'https://www.tampafp.com/florida-juvenile-justice-officer-arrested-after-polk-county-deputies-spot-marijuana-in-car-door-handle/',
  'image_prompt': 'Photorealistic, over-the-top bright Florida morning traffic stop beside a palm-lined suburban road: a fictional young '
                  'man in a plain polo shirt slumped behind the wheel of an unbranded gray sedan with a hand over his eyes, a fictional '
                  'deputy leaning in and pointing with exaggerated amazement at the passenger door handle glowing in a beam of sunlight, a '
                  'second fictional deputy scratching his head over two blank license cards, one in each hand, an unimpressed sandhill '
                  'crane watching from the grass, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-19',
  'place': 'Largo',
  'county': 'Pinellas',
  'emoji': '🍜',
  'headline': "She broke down the front door, deputies say. They found her on the couch with the homeowner's ramen.",
  'blurb': 'An arrest affidavit says the 28-year-old kicked in the door around 6:30 a.m. while the homeowner was inside yelling at her to '
           'leave, then raided the fridge, WTSP reported. She is presumed innocent.',
  'charge': 'Burglary of an occupied dwelling',
  'source_name': 'WTSP 10 Tampa Bay via Yahoo News',
  'source_url': 'https://www.yahoo.com/news/articles/woman-breaks-largo-house-eats-210012744.html',
  'story': 'largo-woman-breaks-in-front-door-eats-ramen-on-couch'},
 {'date': '2026-12-18',
  'place': 'DeLand',
  'county': 'Volusia',
  'emoji': '🏃',
  'headline': 'Arrested, handcuffed, standing next to the patrol car. Then she ran, and it took a helicopter and about two hours to finish '
              'the arrest.',
  'blurb': 'DeLand police say the 23-year-old, wanted on warrants, bolted along U.S. 92 near Kepler Road on Friday night with the cuffs '
           "still on. Officers and the Volusia Sheriff's Air One found her inside the search area. She is presumed innocent.",
  'charge': 'Battery on a person 65 or older; two counts of failure to appear',
  'source_name': 'WFTV Channel 9',
  'source_url': 'https://www.wftv.com/news/local/deland-woman-recaptured-after-fleeing-handcuffed-police-during-search/C6B6DVV44ZDOLE5IEQM7XWYCP4/',
  'image_prompt': 'Photorealistic, over-the-top night scene beside a Florida highway: a fictional woman with her hands cuffed behind her '
                  'back sprinting full speed through tall roadside grass, a police helicopter overhead throwing a blinding spotlight beam '
                  'across the palms, fictional officers with flashlights jogging far behind, one hat flying off, patrol car lights glowing '
                  'red and blue in the mist, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
 {'date': '2026-12-17',
  'place': 'St. Petersburg',
  'county': 'Pinellas',
  'emoji': '🏹',
  'headline': "The store didn't have what he wanted. Deputies say he ended up threatening one of them with a crossbow, from the back seat "
              'of a patrol car.',
  'blurb': 'An affidavit says the 37-year-old yelled at a food store manager, followed her into the parking lot and claimed he had a gun, '
           "then told a deputy he would shoot him with a crossbow, WTSP reported. The report doesn't mention an actual crossbow being "
           'found. He is presumed innocent.',
  'charge': 'Disorderly conduct at a licensed establishment; threatening a public servant',
  'source_name': 'WTSP 10 Tampa Bay via Yahoo News',
  'source_url': 'https://www.yahoo.com/news/articles/arrest-affidavit-man-threatened-pinellas-201813083.html',
  'image_prompt': 'Photorealistic, over-the-top scene outside a small Florida corner store at dusk: a fictional red-faced man in the back '
                  'seat of a patrol car shouting through the window and miming aiming an invisible medieval crossbow with both hands, a '
                  'fictional deputy in the front seat staring straight ahead with total calm and a coffee, a fictional store manager '
                  'peeking out from behind an empty shelf display, neon glow on wet pavement, cinematic news-photo look, invented '
                  'fictional people only, no logos, no readable text'},
 {'date': '2026-12-14',
  'place': 'Orlando',
  'county': 'Orange',
  'emoji': '🛒',
  'headline': "'Tell the police I said hi,' she allegedly told the Target worker she'd pinned with a store scooter. She has now said it "
              'herself.',
  'blurb': 'Court records say the 44-year-old left with $419.98 in unpaid goods in June and later fled a traffic stop in a Mercedes with '
           'no rear bumper. After missing a December court date, she turned herself in. She has pleaded not guilty and is presumed '
           'innocent.',
  'charge': 'Felony fleeing and eluding; petit theft; resisting recovery of merchandise (robbery charge dropped)',
  'source_name': 'Guessing Headlights via NewsBreak',
  'source_url': 'https://www.newsbreak.com/guessing-headlights-373736147/5078800227190-florida-woman-accused-of-ramming-target-employee-with-mobility-scooter-then-fleeing-deputies-in-mercedes-suv',
  'story': 'orlando-target-mobility-scooter-tell-the-police-i-said-hi'},
 {'date': '2026-11-22',
  'place': 'Titusville',
  'county': 'Brevard',
  'emoji': '🎣',
  'headline': 'Jet ski gets too close to his fishing lines. Police say he answered with a 9mm.',
  'blurb': 'The 37-year-old told Titusville police the watercraft came at the dock at about 20 mph near the A. Max Brewer Bridge and he '
           'feared it would come closer. The rider and his mother say he aimed the gun at the rider. He is presumed innocent.',
  'charge': 'Aggravated assault with a deadly weapon',
  'source_name': 'Talk of Titusville',
  'source_url': 'https://talkoftitusville.com/2026/11/24/cape-canaveral-man-arrested-for-allegedly-pointing-gun-at-jet-skier-near-a-max-brewer-bridge/',
  'image_prompt': 'Photorealistic, over-the-top sunny scene on a Florida causeway fishing dock: a fictional angler in a bucket hat tangled '
                  'head to toe in his own fishing line, rods bent and flying, waving his arms furiously as a jet ski throws up an enormous '
                  'wall of spray right beside the dock, pelicans scattering, a tall bridge arching over sparkling blue water behind, no '
                  'weapons shown, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-18',
 'place': 'Polk County (U.S. 27)',
 'county': 'Polk',
 'emoji': '🚓',
 'headline': 'The 7-Eleven clerk said he had had enough to drink. Deputies say the night ended with him urinating on one of them.',
 'blurb': 'Sheriff Grady Judd says the 36-year-old Hialeah man threw beer cans at a clerk who refused to sell him more, fought deputies, '
          'then urinated toward a deputy from the back of a patrol car. He is presumed innocent.',
 'charge': 'Battery on a law enforcement officer (full charge list not yet released)',
 'source_name': 'LiveNOW from FOX',
 'source_url': 'https://www.livenowfox.com/news/if-you-urinate-deputy-its-felony-florida-man-arrested-after-patrol-car-incident',
 'story': 'polk-hialeah-man-urinates-on-deputy-patrol-car-7-eleven-beer'},
{'date': '2026-12-16',
 'place': 'Hudson',
 'county': 'Pasco',
 'emoji': '🎰',
 'headline': 'State agents named it Operation Christmas Cash Out. Twelve arrests, 232 slot machines and $159,000 later, the name fits.',
 'blurb': 'The Florida Gaming Control Commission says raids at nine spots, including arcades in Hudson and Holiday and four Jacksonville '
          'Beach bars, ended in 12 arrests, FOX 13 reported. Those arrested are presumed innocent.',
 'charge': 'Illegal gambling-related charges (specific charges not released)',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/operation-christmas-cash-out-12-arrested-232-illegal-slot-machines-seized-florida',
 'image_prompt': 'Photorealistic, over-the-top scene inside a dim Florida strip-mall arcade: fictional state agents in navy windbreakers '
                 'wheeling out rows of flashing slot machines on hand trucks, one agent holding a giant duffel bag overflowing with cash, '
                 'tinsel and a sad little Christmas tree blinking in the corner, a fictional customer still clutching his stool in shock, '
                 'neon reflections everywhere, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-18',
 'place': 'Holly Hill',
 'county': 'Volusia',
 'emoji': '🎸',
 'headline': 'Police say he rented the storage unit near his victim, then helped himself to $200,000 in music memorabilia over a month.',
 'blurb': 'Port Orange and Holly Hill police say the 37-year-old sold items to secondhand dealers near Jacksonville and tried to barricade '
          'himself at home when they came with a warrant; most of the collection was recovered, WFTV reported. He is presumed innocent.',
 'charge': 'Theft (specific charges not listed in the report)',
 'source_name': 'WFTV Channel 9',
 'source_url': 'https://www.wftv.com/news/local/holly-hill-man-arrested-theft-200k-music-memorabilia-port-orange/7VKQO2HCK5A2HCO5WQOI766VFI/',
 'image_prompt': 'Photorealistic, over-the-top scene at a Florida self-storage facility at dusk: a fictional man in a hoodie sneaking out '
                 'of an open roll-up storage unit with his arms full of electric guitars, framed gold records and vintage concert posters '
                 'with no readable text, a second open unit next door crammed with even more music treasures, orange sunset sky and palm '
                 'trees behind the metal doors, cinematic movie-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-18',
 'place': 'Pompano Beach',
 'county': 'Broward',
 'emoji': '⛽',
 'headline': 'Investigators say he robbed a gas station for $343, then posted that it was "so easy." Now it is a federal case.',
 'blurb': 'Federal prosecutors say the 21-year-old pointed a gun at a Chevron clerk on Dec. 5 and later bragged on Instagram; surveillance video and '
          'his posts helped link him to the robbery, CBS12 reported. He is presumed innocent.',
 'charge': 'Hobbs Act robbery; brandishing a firearm during a crime of violence',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/florida-man-allegedly-brags-about-343-gas-station-robbery-instagram-federal-charges-tavares-anthony-jones-pompano-beach-chevron-hobbs-act-robbery-fbi-broward-county-florida-news-december-18-2026',
 'story': 'pompano-beach-man-brags-instagram-343-gas-station-robbery-federal-charges'},
{'date': '2026-12-17',
 'place': 'Hialeah',
 'county': 'Miami-Dade',
 'emoji': '📮',
 'headline': 'He asked what paperwork his legal documents needed. Police say the postal clerk answered by raising a tape dispenser.',
 'blurb': 'Hialeah police say the USPS clerk refused service, threatened to throw a tape dispenser, then snatched his envelope of legal documents, '
          'tossed it over the counter and shoved him with her shoulder, all caught on his phone video. She turned herself in Thursday and is '
          'presumed innocent.',
 'charge': 'Battery; robbery by sudden snatching',
 'source_name': 'Local 10 News',
 'source_url': 'https://www.local10.com/news/local/2026/12/18/are-you-a-dumba-hialeah-postal-worker-accused-of-snatching-customers-legal-documents-threatening-to-throw-tape-dispenser-at-him/',
 'image_prompt': 'Photorealistic, over-the-top scene inside a busy South Florida post office: a fictional postal clerk behind the counter holding a '
                 'heavy tape dispenser high over her head like a trophy, a fat manila envelope flying through the air over the counter, a fictional '
                 'customer in a guayabera filming on his phone with wide eyes, a line of stunned customers holding packages, wanted-poster style '
                 'bulletin board with no readable text, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-16',
 'place': 'Titusville',
 'county': 'Brevard',
 'emoji': '🪓',
 'headline': 'A neighbor tried to photograph his speeding SUV for the HOA. Deputies say he answered with his fists, then an axe to the golf cart.',
 'blurb': 'Deputies say the 21-year-old punched a 67-year-old man and his 65-year-old neighbor, then hacked about $4,000 of damage into a golf cart '
          'before fleeing to Miami, WESH reported. He was arrested on I-95 in Cocoa and is presumed innocent.',
 'charge': 'Battery on a person 65 or older; criminal mischief; burglary with assault or battery',
 'source_name': 'WESH 2 News',
 'source_url': 'https://www.wesh.com/article/titusville-man-punching-neighbors-attacking-golf-cart-ax/74736490',
 'story': 'titusville-man-axe-golf-cart-punched-neighbors-photo-for-hoa'},
{'date': '2026-12-16',
 'place': 'Westlake',
 'county': 'Palm Beach',
 'emoji': '🚗',
 'headline': "He said his SUV was stolen from a Bonefish Grill. Deputies say the video shows his wife's new Explorer following it out of the lot.",
 'blurb': 'The red Hyundai ended up in a Westlake canal and the claim paid $27,000, CBS12 reported; Palm Beach County deputies say surveillance '
          'video showed the 50-year-old retrieved it hours before reporting it stolen. He is presumed innocent.',
 'charge': 'Insurance fraud; giving false information to law enforcement',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/man-accused-making-false-report-27000-insurance-fraud-car-found-in-canal-red-2024-hyundai-santa-fe-reported-vehicle-stolen-filed-insurance-claim-different-accounts-investigation-bonefish-grill-palm-beach-county-sheriffs-office-crime-florida-news',
 'story': 'westlake-canal-hyundai-stolen-claim-bonefish-grill-video-insurance-fraud'},
{'date': '2026-12-17',
 'place': 'Miami',
 'county': 'Miami-Dade',
 'emoji': '🚙',
 'headline': "Half of a viral TikTok rap duo got arrested at a Miami crash. Police say he had never been issued a driver's license. Ever.",
 'blurb': 'City of Miami police say the 25-year-old Island Boys rapper failed to yield in a 2019 Land Rover with a temporary tag near SW Sixth '
          'Street and 15th Avenue, WSVN reported; it was his second arrest in three days. He is presumed innocent.',
 'charge': "Operating a motor vehicle without a valid driver's license",
 'source_name': 'WSVN 7News',
 'source_url': 'https://wsvn.com/entertainment/island-boys-rapper-arrested-crash/',
 'story': 'island-boys-rapper-arrested-twice-three-days-never-had-drivers-license'},
{'date': '2026-12-16',
 'place': 'Ocala',
 'county': 'Marion',
 'emoji': '🔨',
 'headline': 'A father and son let their dog pee on his mailbox. Deputies say he answered with a hammer from the garage.',
 'blurb': "Marion County deputies say a 61-year-old Ocala man grabbed a hammer and threatened the neighbor's family after their dog urinated on his "
          "mailbox, and knocked a phone out of one person's hand, WCJB reported. He bonded out and is presumed innocent.",
 'charge': 'Aggravated assault; simple battery',
 'source_name': 'WCJB',
 'source_url': 'https://www.wcjb.com/2026/12/17/ocala-man-accused-threatening-neighbors-after-dog-urinates-mailbox/',
 'image_prompt': 'Photorealistic, over-the-top suburban Ocala street scene at dusk: a small fluffy dog happily lifting its leg on a mailbox at the '
                 'curb, a fictional older man in a tank top and cargo shorts storming out of his garage holding a hammer high with an outraged face, '
                 'a fictional father and teenage son holding the leash and backing away wide-eyed, horse fences and oak trees with Spanish moss in '
                 'the background, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-16',
 'place': 'Punta Gorda',
 'county': 'Charlotte',
 'emoji': '🛢️',
 'headline': 'Surveillance video shows buckets of engine oil poured into a construction pit. His explanation: it fell out when his truck got stuck '
             'in mud.',
 'blurb': 'Police say a pickup driver dumped 10 to 20 gallons of engine oil into the cement washout pit at a Punta Gorda development in 2025; the '
          'cleanup could cost $30,000 to $50,000, WBBH reported. He was arrested Wednesday and is presumed innocent.',
 'charge': 'Pollution to harm humans, animals or plants',
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/punta-gorda-engine-oil-dumping-construction-site/74731517',
 'image_prompt': 'Photorealistic, over-the-top scene at a sunny Southwest Florida construction site: a fictional man in a ball cap standing in the '
                 'bed of a white pickup truck tipping a bucket of thick black oil into a muddy concrete washout pit, more buckets lined up behind '
                 'him, a security camera on a pole pointing right at him, the truck tires spotless and not muddy at all, palm trees and half-built '
                 'condos in the background, cinematic news-photo look, invented fictional person only, no logos, no readable text'},
{'date': '2026-12-15',
 'place': 'Palm Coast',
 'county': 'Flagler',
 'emoji': '📦',
 'headline': 'Deputies say she swiped a package off a Palm Coast porch and left an empty, opened box in its place, like a receipt.',
 'blurb': "Flagler County deputies say a doorbell camera caught a 46-year-old Port Orange woman taking an unopened package on Dec. 13; the sheriff's "
          'Real Time Crime Center tracked her Camry with a missing hubcap. She is presumed innocent.',
 'charge': 'Two counts of felony petit theft',
 'source_name': "Flagler County Sheriff's Office",
 'source_url': 'https://flaglersheriff.com/news/porch-pirate-arrested-after-being-caught-on-camera-and-identified-by-fcsos-real-time-crime-center',
 'image_prompt': 'Photorealistic, over-the-top doorbell-camera-style scene on a Palm Coast front porch: a fictional woman in sunglasses and a hoodie '
                 'tiptoeing away clutching a cardboard delivery box while carefully setting down an empty torn-open box on the welcome mat like a '
                 'trade, a light blue sedan with one missing hubcap idling at the curb, Christmas wreath on the door, grainy fisheye security-camera '
                 'look, invented fictional person only, no logos, no readable text'},
{'date': '2026-12-15',
 'place': 'Lakeland',
 'county': 'Polk',
 'emoji': '💍',
 'headline': 'About $10,475 in jewelry went missing. Deputies say each half of a Lakeland couple swore the other one took it. Then both admitted '
             'pawning some.',
 'blurb': 'Polk County deputies say a 33-year-old woman and a 26-year-old man took seven pieces of jewelry from a home they had permission to enter '
          'and pawned several pieces in early December. Each blamed the other, deputies say; both are presumed innocent.',
 'charge': 'Dealing in stolen property; false information on a pawn transaction; grand theft (plus meth and paraphernalia possession for her)',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/lakeland-couple-blames-each-other-after-10475-in-jewelry-goes-missing-deputies-say/',
 'image_prompt': 'Photorealistic, over-the-top scene in a sunny Lakeland, Florida pawn shop: a fictional young couple standing side by side at the '
                 'glass counter each pointing dramatically at the other with outraged expressions, a pile of sparkling rings and necklaces between '
                 "them on the counter, a fictional pawn shop clerk with reading glasses calmly writing on a clipboard, a fictional sheriff's deputy "
                 'in a green uniform standing in the doorway with arms crossed, guitars and power tools hanging on the walls, cinematic news-photo '
                 'lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-05',
 'place': 'Boca Raton',
 'county': 'Palm Beach',
 'emoji': '🚗',
 'headline': 'Pulled over for 52 in a 40, she handed police an ID card instead of a license. Records showed nine prior cases.',
 'blurb': "Boca Raton police say a 44-year-old woman stopped on South Dixie Highway said she didn't know if her license had been reinstated after a "
          'past DUI suspension; a records check turned up nine earlier cases, BocaNewsNow reported. She is presumed innocent.',
 'charge': 'Driving with a suspended, canceled or revoked license (third or subsequent offense)',
 'source_name': 'BocaNewsNow',
 'source_url': 'https://bocanewsnow.com/2026/12/16/boca-raton-woman-with-nine-suspended-license-convictions-arrested-again-police-say',
 'image_prompt': 'Photorealistic, over-the-top dusk traffic stop on a palm-lined South Florida avenue: a small gray SUV pulled over, a fictional '
                 'police officer reading an absurdly long paper printout that unrolls down the street like a scroll, a fictional woman in the driver '
                 'seat holding up a plastic ID card with a hopeful smile, a lidar speed gun resting on the patrol car hood, pink and orange sky, '
                 'cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-15',
 'place': 'Northwest Miami-Dade',
 'county': 'Miami-Dade',
 'emoji': '🎧',
 'headline': "She finished the driver's license test in 17 minutes. Deputies say the earpiece, hidden recorder and mobile router helped.",
 'blurb': "Miami-Dade deputies say a 32-year-old woman used an earpiece and a recording device to cheat on her license exam at the Tax Collector's "
          'office on NW 27th Avenue; the manager spotted a black cord and an unusual shirt button, WSVN reported. She is presumed innocent.',
 'charge': 'Cheating; unlawful use of a communications device (third-degree felonies)',
 'source_name': 'WSVN 7News',
 'source_url': 'https://wsvn.com/news/local/florida-woman-cheats-drivers-exam/',
 'story': 'miami-dade-woman-earpiece-cheat-drivers-license-exam-arrested'},
{'date': '2026-12-11',
 'place': 'Collier County',
 'county': 'Collier',
 'emoji': '😎',
 'headline': 'Deputies say he was doing 111 mph in the wrong lane of SR-29. His explanation: "I was just chilling and vibing."',
 'blurb': 'Collier County deputies say a 32-year-old driving a black sedan north in the southbound lane of SR-29 around 10:10 p.m. barely missed '
          'oncoming drivers, then told them his cruise control was set at 65, WBBH reported. He was arrested and is presumed innocent.',
 'charge': 'Super speeding; careless driving',
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/florida-man-chilling-and-vibing-speeding-arrest/74711122',
 'image_prompt': 'Photorealistic, over-the-top night scene on a dark two-lane Southwest Florida highway lined with cypress swamp: a black sedan '
                 'blasting down the wrong side of the road leaving glowing motion-blur streaks, oncoming headlights swerving, a fictional driver '
                 'inside visible through the window wearing sunglasses at night and bobbing his head with one hand casually out the window, a '
                 'fictional deputy on the shoulder with a radar gun and a stunned expression, a heron watching from a ditch, cinematic movie-still '
                 'lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-13',
 'place': 'Lee County',
 'county': 'Lee',
 'emoji': '🦈',
 'headline': 'The boat had no registration. The cooler had a shark tail sticking out. FWC says the gillnet was in plain view.',
 'blurb': 'FWC officers say they stopped an unregistered commercial-style boat near Jugg Creek and found a shark, ladyfish, black drum and pompano '
          'in a cooler, all showing signs of gillnet capture, WBBH reported. A 34-year-old Charlotte County man was arrested on an outstanding '
          'warrant plus new charges and is presumed innocent.',
 'charge': 'Gillnet on a vessel under 25 feet; improperly stowed and unmarked net; no hull ID; no registration; outstanding warrant',
 'source_name': 'WBBH / Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/lee-county-shark-in-cooler-illegal-gillnet-arrest/74706086',
 'image_prompt': 'Photorealistic, over-the-top daytime scene in a mangrove-lined Southwest Florida creek: a scruffy unmarked fishing boat piled with '
                 'a tangled heap of glinting monofilament net, a white cooler with its lid propped open by a huge shark tail sticking straight up '
                 'out of it, two fictional wildlife officers in a patrol boat pulling alongside with raised eyebrows, pelicans perched on the bow '
                 'looking guilty, bright Gulf sunlight, phone-snapshot news look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-14',
 'place': 'Marathon',
 'county': 'Monroe',
 'emoji': '🎣',
 'headline': 'An undercover detective offered a $1,500 fishing rod with no ID. Deputies say the pawn shop offered $40 and had no pawn license.',
 'blurb': 'Monroe County deputies say a search of the unlicensed Marathon pawn shop turned up cocaine, marijuana, mushrooms, edibles, oxycodone, a '
          'rifle and about 20 items believed to be illegally pawned. A 68-year-old man and a 62-year-old employee were arrested and are presumed '
          'innocent.',
 'charge': 'Cocaine trafficking; drug possession; pawnbroking without a license; felon in possession of a firearm (68-year-old). Warrants for '
           'earlier drug sales; possession (62-year-old)',
 'source_name': 'CBS12 / WPEC',
 'source_url': 'https://cbs12.com/news/crime/marathon-florida-keys-pawn-shop-drug-trafficking-arrests-cocaine-marijuana-gun-jimmy-macs-pawn-shop-monroe-county-sheriff-investigation-2026',
 'story': 'marathon-keys-unlicensed-pawn-shop-fishing-rod-sting-cocaine'},
{'date': '2026-12-15',
 'place': 'Osceola County',
 'county': 'Osceola',
 'emoji': '🏎️',
 'headline': 'The speed limit was 40. Deputies say the Corvette was doing 155.',
 'blurb': 'Osceola County deputies say they clocked a 22-year-old driving a Chevrolet Corvette at 155 mph in a posted 40 mph zone, 115 mph over the '
          'limit, News 6 reported. He was arrested and is presumed innocent.',
 'charge': 'Dangerous excessive speeding; reckless driving',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/15/super-speeder-caught-driving-155-mph-in-40-mph-zone-osceola-sheriff-says/',
 'image_prompt': 'Photorealistic, over-the-top dusk scene on a palm-lined Central Florida suburban road: a low-slung sports car rocketing past a '
                 'plain speed limit sign so fast it leaves motion-blur streaks and swirling leaves behind, a fictional deputy beside a parked patrol '
                 'car holding a radar gun with his jaw dropped and hat blowing off, a fictional retiree in a golf cart in the bike lane gripping the '
                 'wheel in shock, neon sunset sky, cinematic movie-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-14',
 'place': 'Stock Island',
 'county': 'Monroe',
 'emoji': '🚤',
 'headline': 'Deputies say a scuffle at a Keys boat ramp ended with him trying to climb into a patrol car on his own.',
 'blurb': 'Monroe County deputies say a 36-year-old Key West man tried to fight people at the Key Haven boat ramp, then ran at a patrol vehicle, '
          'tried to get in, went limp and kicked while being put in a car; he was hit with a Taser and later threatened a sergeant at the hospital, '
          'the Key West Citizen reported. He is presumed innocent.',
 'charge': 'Resisting arrest; threatening a law enforcement officer; burglary',
 'source_name': 'Key West Citizen',
 'source_url': 'https://www.keysnews.com/news/crime/man-arrested-after-disturbance-on-boat-ramp/article_b492ed53-0255-4851-9ed7-c371985e452b.html',
 'image_prompt': 'Photorealistic, over-the-top night scene at a small Florida Keys boat ramp lit by flashing blue and red police lights reflecting '
                 'on calm water: a fictional shirtless man in board shorts halfway through the open back door of a patrol SUV as if trying to climb '
                 'in by himself, two fictional deputies looking at each other in confusion, boat trailers and a bait cooler in the background, '
                 'mangroves and a full moon, cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-06',
 'place': 'Yulee',
 'county': 'Nassau',
 'emoji': '🐆',
 'headline': 'Deputies say the meth was riding inside a stuffed bobcat. The stop was for headlights.',
 'blurb': 'Nassau County deputies say a pickup pulled over on State Road 200 for driving without headlights had a bag of meth hidden inside a '
          'taxidermy bobcat and a handgun behind the back seat. A 37-year-old Yulee passenger with a prior conviction was arrested and is presumed '
          'innocent.',
 'charge': 'Possession of a controlled substance; possession of a weapon by a convicted felon',
 'source_name': 'WFTV / Cox Media Group',
 'source_url': 'https://www.wftv.com/news/trending/wild-discovery-deputies-discover-meth-hidden-stuffed-bobcat-during-traffic-stop/ABZOM6MGTBCKTF7DOWJ2D2EOYI/',
 'story': 'yulee-meth-hidden-inside-taxidermy-bobcat-nassau-traffic-stop'},
{'date': '2026-12-12',
 'place': 'Marathon',
 'county': 'Monroe',
 'emoji': '🏍️',
 'headline': 'Deputies say two men asked bikers to buy them beer. The bikers said no. Then a motorcycle got knocked over.',
 'blurb': 'Monroe County deputies say a 36-year-old and a 40-year-old Marathon man asked a group of motorcyclists outside a Circle K to buy beer for '
          'them; after the riders refused, one allegedly threatened and spat on a biker and pushed his motorcycle into another one, and a fight '
          'followed, Tampa Free Press reported. No serious injuries. Both are presumed innocent.',
 'charge': 'Battery and disorderly conduct (one also charged with assault)',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/florida-men-arrested-after-motorcyclists-refuse-to-buy-them-beer-at-circle-k/',
 'image_prompt': 'Photorealistic, over-the-top late-afternoon scene outside a Florida Keys convenience store with palm trees and turquoise sky: a '
                 'row of gleaming parked motorcycles toppling like dominoes, a group of fictional leather-vested bikers turning around in disbelief, '
                 'and two fictional sunburned men in tank tops and flip-flops holding out crumpled cash, cinematic news-photo look, invented '
                 'fictional people only, no logos, no readable text'},
{'date': '2026-12-08',
 'place': 'Boca Raton',
 'county': 'Palm Beach',
 'emoji': '🔓',
 'headline': 'Police say she got out of her handcuffs in the back of the patrol car. They double-locked the second set.',
 'blurb': 'Boca Raton police say a 37-year-old North Miami woman made an illegal U-turn at the I-95 exit ramps, refused roadside and breath tests, '
          'and was later found to have removed her handcuffs in the patrol car, BocaNewsNow reported. She posted bond and is presumed innocent.',
 'charge': 'DUI; refusing a test after a prior suspension; resisting an officer without violence',
 'source_name': 'BocaNewsNow',
 'source_url': 'https://bocanewsnow.com/2026/12/15/boca-raton-dui-arrest-woman-removed-handcuffs-in-patrol-car-police-say/',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a South Florida highway exit ramp under orange streetlights and flashing police '
                 'lights: a fictional police officer peering through the rear window of a patrol car in shock as a fictional well-dressed woman in '
                 'the back seat calmly holds up an empty pair of open handcuffs like a magician finishing a trick, a white SUV parked behind, '
                 'cinematic movie-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-12',
 'place': 'Clearwater',
 'county': 'Pinellas',
 'emoji': '☕',
 'headline': 'Deputies say she rolled past two checkouts with 99 items. Her explanation: she was going to pay after Starbucks.',
 'blurb': 'A 51-year-old woman is accused of loading $942.42 worth of groceries, beauty products, office supplies and detergent into her own bag and '
          'a store duffel at a Clearwater Target, WTSP reported. Stopped outside by loss prevention, she said she meant to pay but wanted to visit '
          'the Starbucks inside first. She has no prior record and is presumed innocent.',
 'charge': 'Felony retail theft',
 'source_name': 'WTSP 10 Tampa Bay (via Yahoo News)',
 'source_url': 'https://www.yahoo.com/news/us/articles/woman-charged-stealing-942-target-131415046.html',
 'image_prompt': 'Photorealistic, over-the-top daytime scene outside the bright red-and-white entrance of a big-box store in Clearwater, Florida, '
                 'palm trees in the parking lot: a fictional well-dressed woman in sunglasses calmly holding a giant iced coffee while dragging a '
                 'comically overstuffed duffel bag bursting with shampoo bottles, cereal boxes, sticky notes and laundry detergent, as a fictional '
                 'loss prevention officer in a polo shirt holds up a hand to stop her, cinematic news-photo look, invented fictional people only, no '
                 'logos, no readable text'},
{'date': '2026-12-13',
 'place': 'Davie',
 'county': 'Broward',
 'emoji': '🅿️',
 'headline': 'Police say the fight over a Costco parking space ended with a 79-year-old man in handcuffs.',
 'blurb': 'Davie police say a 79-year-old Plantation man punched a woman twice in the arm during a dispute over a parking space at a Costco on '
          'Sunday, Local 10 reported. He was arrested and is presumed innocent.',
 'charge': 'Battery',
 'source_name': 'WPLG Local 10',
 'source_url': 'https://www.local10.com/news/local/2026/12/14/79-year-old-man-accused-of-punching-woman-over-parking-space-at-davie-costco/',
 'image_prompt': 'Photorealistic, over-the-top sunny scene in a packed South Florida warehouse-club parking lot: two cars nosed toward the same '
                 'single empty parking space from opposite directions like a standoff in a Western, a fictional silver-haired retiree in a visor and '
                 'golf shirt standing in the space with arms out, shoppers pushing enormous carts piled with giant packs of paper towels stopping to '
                 'stare, heat shimmer off the asphalt, a police cruiser pulling up, cinematic movie-still look, invented fictional people only, no '
                 'logos, no readable text'},
{'date': '2026-12-14',
 'place': 'North Lauderdale',
 'county': 'Broward',
 'emoji': '🧾',
 'headline': 'Deputies say an argument over a receipt ended with a store clerk pepper-sprayed. Tips and a social media comment cracked the case.',
 'blurb': 'Broward deputies made an arrest in an October pepper-spray attack on a North Lauderdale food store clerk during a dispute over a receipt, '
          'helped by several tips and a social media comment, according to court documents reported by Local 10. She is presumed innocent.',
 'charge': 'Charges not detailed in the initial report',
 'source_name': 'WPLG Local 10',
 'source_url': 'https://www.local10.com/news/local/2026/12/14/woman-jailed-for-pepper-spraying-north-lauderdale-food-store-clerk-over-receipt-deputies-say/',
 'image_prompt': 'Photorealistic, over-the-top scene at the checkout counter of a small Florida neighborhood food store with shelves of snacks and a '
                 'humming drink cooler: a long curling paper receipt unspooling dramatically across the counter and onto the floor like a streamer, '
                 'a fictional store clerk ducking behind the register shielding her face with a clipboard, a faint orange mist hanging in the air, '
                 'cinematic news-photo lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-13',
 'place': 'Auburndale',
 'county': 'Polk',
 'emoji': '🏠',
 'headline': 'Police say he crashed into a house, then ran from officers wearing absolutely nothing.',
 'blurb': 'Auburndale police say a 20-year-old Tampa man fled naked from the scene of a crash into a house late Sunday night and was arrested, WFLA '
          'reported. He is presumed innocent.',
 'charge': 'Charges not detailed in the initial report',
 'source_name': 'WFLA',
 'source_url': 'https://www.wfla.com/news/polk-county/naked-man-flees-officers-after-crashing-into-house-auburndale-pd/',
 'image_prompt': 'Photorealistic, over-the-top night scene on a quiet Central Florida street: a small sedan crunched into the front corner of a '
                 'stucco house with a bent mailbox and toppled potted palm, police lights flashing blue and red, two fictional officers with '
                 'flashlights pointing toward a distant hedge where only a pair of abandoned flip-flops and a trail of footprints in the dewy grass '
                 'remain, neighbors in pajamas on porches, cinematic movie-still lighting, invented fictional people only, no nudity shown, no '
                 'logos, no readable text'},
{'date': '2026-12-08',
 'place': 'Century',
 'county': 'Escambia',
 'emoji': '⛄',
 'headline': 'Deputies say she took a baseball bat to the town park Christmas display, snowman included.',
 'blurb': 'Escambia deputies say a 45-year-old Century woman damaged a snowman and other Christmas decorations in the town park, more than $1,000 '
          'worth, and was found holding a bat and a green extension cord; she told them she had been angry. Town workers fixed it before the parade, '
          'and the mayor says the display stays up. She is presumed innocent.',
 'charge': 'Theft, criminal mischief',
 'source_name': 'WEAR-TV',
 'source_url': 'https://weartv.com/news/local/deputies-arrest-45-year-old-woman-for-damaged-century-park-christmas-display',
 'image_prompt': 'Photorealistic, over-the-top dusk scene in a small-town Florida Panhandle park decorated for Christmas: a giant light-up snowman '
                 'lying on its side with a dent in its head, tangled strings of lights and a knocked-over plastic candy cane, a lone baseball bat '
                 'and a green extension cord abandoned in the grass, a fictional sheriff deputy in a tan uniform shaking his head, town Christmas '
                 'tree glowing behind, cinematic news-photo look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-06',
 'place': 'Pinellas Park',
 'county': 'Pinellas',
 'emoji': '🎮',
 'headline': 'Police say he broke into a pickup to reenact Grand Theft Auto VI, then thought the officers chasing him were part of the game.',
 'blurb': 'Pinellas Park police say a 29-year-old man elbowed a truck owner who caught him, ran, and was Tasered; at the hospital he said he was '
          '"tired of being poor" and asked, "Am I having a bad dream?" He is presumed innocent.',
 'charge': 'Burglary of a conveyance, battery, resisting an officer without violence',
 'source_name': 'IONTB',
 'source_url': 'https://iontb.com/pinellas-park-man-accused-of-vehicle-burglary-told-police-he-thought-he-was-playing-grand-theft-auto/',
 'story': 'pinellas-park-man-gta-vi-truck-burglary-tired-of-being-poor'},
{'date': '2026-12-13',
 'place': 'Marathon',
 'county': 'Monroe',
 'emoji': '🥩',
 'headline': 'Deputies say he tried to sell Publix shoppers a piece of meat he had just bought at that same Publix.',
 'blurb': 'Monroe County deputies say a manager at a Florida Keys Publix reported a 29-year-old man approaching customers around 5:45 p.m. Sunday, '
          "trying to sell them meat from the store's own shelves. Asked to leave, he got loud and looked ready to fight an employee, deputies say; "
          'they found him walking nearby, appearing intoxicated and refusing to identify himself. He is presumed innocent.',
 'charge': 'Disorderly intoxication, resisting arrest',
 'source_name': 'CBS News Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/publix-meat-florida-keys-lozano-flores/',
 'image_prompt': 'Photorealistic, over-the-top early-evening scene inside a bright, clean Florida grocery store aisle near the meat case: a '
                 'fictional sunburned man in a tank top and flip-flops holding up a shrink-wrapped steak like a game-show prize, trying to pitch it '
                 'to a baffled fictional shopper pushing a cart, while a store manager in a green apron with arms crossed watches from the end of '
                 'the aisle, other shoppers staring, a sheriff deputy visible through the front windows, vivid Florida color, news-photo look, '
                 'invented fictional people only, no logos, no readable text'},
{'date': '2026-12-11',
 'place': 'Polk County',
 'county': 'Polk',
 'emoji': '🛰️',
 'headline': 'Accused in June of billing for security shifts a GPS tracker says she skipped, the ex-FHP captain has been booked again, this time in '
             'Polk.',
 'blurb': 'Polk County jail records show the 64-year-old was booked Dec. 11 and released on a $21,000 bond, WKMG News 6 reported. She is presumed '
          'innocent.',
 'charge': 'Grand theft, scheme to defraud, uttering a false instrument, falsifying official records',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/14/ex-fhp-captain-arrested-in-central-florida-again/',
 'story': 'former-fhp-captain-gps-tracker-off-duty-billing-arrested-again-polk'},
{'date': '2026-12-09',
 'place': 'Cocoa',
 'county': 'Brevard',
 'emoji': '🚐',
 'headline': 'Troopers say she hit a motorcyclist on I-95 and left. They found her minivan later, being towed away behind a pickup.',
 'blurb': 'A license plate reader flagged the damaged Honda, and a trooper spotted it on the tow and pulled it over, according to an affidavit '
          'reported by Guessing Headlights. The rider got road rash. She told the trooper a crying child distracted her.',
 'charge': 'Leaving the scene with injury, leaving the scene with damage, drug possession, driving on a suspended license',
 'source_name': 'Guessing Headlights via NewsBreak',
 'source_url': 'https://www.newsbreak.com/guessing-headlights-373736147/5067709230195-florida-woman-accused-of-hitting-motorcyclist-on-i-95-caught-while-having-her-damaged-minivan-towed-away-troopers-say',
 'image_prompt': 'Photorealistic, over-the-top night scene on a Florida interstate shoulder lit by construction lights: a dented silver minivan '
                 'being hauled behind a big pickup truck on a tow strap, a fictional state trooper in a campaign hat stepping out of a patrol car '
                 'with lights flashing and holding up one hand to stop them, orange traffic barrels lining the road, cinematic movie-still lighting, '
                 'invented fictional people only, no logos, no readable text'},
{'date': '2026-12-09',
 'place': 'Ocala',
 'county': 'Marion',
 'emoji': '🍺',
 'headline': 'Deputies say he jumped a Circle K counter for cigarettes, came back for the beer, then punched a deputy and drove into others.',
 'blurb': "Marion deputies boxed him in on South Pine Avenue and used Tasers after he refused to get out, WKMG reported. The sheriff's office summed "
          'it up as a night of bad decisions that started with drinking and driving.',
 'charge': 'Battery on a law enforcement officer, fleeing, burglary, retail theft, DUI, resisting, two counts of hit-and-run',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/14/brazen-circle-k-theft-leads-to-chase-in-marion-county-dashcam-shows/',
 'image_prompt': 'Photorealistic, over-the-top night scene at a brightly lit Florida gas station convenience store: a fictional man vaulting over '
                 'the checkout counter with a stack of cigarette cartons tucked under one arm and a case of beer in the other, the clerk ducking, '
                 'patrol car lights already flashing through the glass doors, cinematic movie-still lighting, invented fictional people only, no '
                 'logos, no readable text'},
{'date': '2026-12-05',
 'place': 'Cocoa',
 'county': 'Brevard',
 'emoji': '📯',
 'headline': 'Police say she honked at drivers for stopping at stop signs, ran two herself, then fled to her own driveway.',
 'blurb': 'Officers say they found an open Modelo within reach and that she knew her license was suspended, according to an affidavit reported by '
          'Guessing Headlights. She also got a ticket for improper horn use.',
 'charge': 'Fleeing or eluding, driving on a suspended license, open container',
 'source_name': 'Guessing Headlights via NewsBreak',
 'source_url': 'https://www.newsbreak.com/guessing-headlights-373736147/5067497993222-florida-woman-honks-at-drivers-stopping-at-stop-signs-winds-up-in-jail-herself-police-say',
 'story': 'cocoa-woman-honks-at-drivers-stopping-at-stop-signs-arrested'},
{'date': '2026-12-12',
 'place': 'Davenport area',
 'county': 'Polk',
 'emoji': '✈️',
 'headline': 'The Canadian pilot who dropped pro-democracy leaflets over Havana, belly-landed in the Keys and vanished into the Everglades has now been booked '
             'in Polk County.',
 'blurb': "Polk County Sheriff's Office jail records show the 37-year-old was booked Saturday, Dec. 12, after an alleged altercation with deputies near I-4 "
          'and U.S. 27, the Daily Ridge reported. How he got from the Everglades to Polk, and what started it, is still unclear. He is presumed innocent.',
 'charge': 'Battery on a law enforcement officer, resisting an officer with and without violence',
 'source_name': 'Daily Ridge',
 'source_url': 'https://dailyridge.com/2026/12/13/canadian-pilot-who-flew-over-cuba-dropping-pro-democracy-leaflets-arrested-in-polk-county-on-battery-and-resisting-charges/',
 'story': 'havana-leaflet-pilot-arrested-walking-dog-i-4-off-ramp-polk',
 'image_prompt': 'Photorealistic, over-the-top late-afternoon scene at a busy Central Florida highway interchange lined with orange groves and billboards with '
                 'no text: a small single-engine seaplane parked absurdly on the grassy shoulder, a few loose paper leaflets blowing across the asphalt, a '
                 "calm scruffy dog sitting beside the plane's float, and two fictional sheriff's deputies in green uniforms walking toward the scene "
                 'scratching their heads, traffic slowing to stare, cinematic movie-still lighting, vivid Florida color, invented fictional people only, no '
                 'logos, no readable text'},
{'date': '2026-12-10',
 'place': 'Winter Haven',
 'county': 'Polk',
 'emoji': '🐕',
 'headline': 'Found passed out in a closed church parking lot at 2 a.m., he yelled "Don\'t kill my dog!" at deputies, who say nobody was trying to.',
 'blurb': 'Polk deputies say the 39-year-old threatened to kill them, had brass knuckles and blew a .142. Asked why he was parked at the church, he said he '
          "did not know. The dog stayed calm and went home with the car's owner, the Tampa Free Press reported.",
 'charge': 'Threatening a public servant, DUI, loitering or prowling',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/dont-kill-my-dog-florida-man-accused-of-dui-threatening-polk-county-deputies-in-church-parking-lot/',
 'story': 'polk-dui-church-parking-lot-dont-kill-my-dog-threatened-deputies'},
{'date': '2026-12-09',
 'place': 'Orlando',
 'county': 'Orange',
 'emoji': '📯',
 'headline': "Deputies say she drove her Kia onto a romantic rival's lawn, leaned on the horn, then reversed toward her.",
 'blurb': 'According to an Orange County arrest affidavit reported by Guessing Headlights, the 30-year-old Vero Beach woman drove to Orlando after a '
          'relationship dispute. Deputies followed tire marks on the lawn and found her reclined in her Kia at a nearby apartment complex. She denied trying '
          'to hit anyone.',
 'charge': 'Aggravated assault with a deadly weapon (the Kia)',
 'source_name': 'Guessing Headlights via NewsBreak',
 'source_url': 'https://www.newsbreak.com/guessing-headlights-373736147/5060837582007-florida-woman-accused-of-driving-kia-onto-romantic-rival-s-lawn-blasting-horn-and-attempting-to-run-her-over-deputies-say',
 'image_prompt': 'Photorealistic, over-the-top night scene in an Orlando suburb: a small black compact sedan parked diagonally across a front lawn right up to '
                 'a front porch, deep tire ruts carved through the grass and a flattened flower bed, headlights blazing, a fictional woman on the porch with '
                 "hands over her ears, porch light and inflatable holiday decorations knocked sideways, deputies' lights arriving at the curb, cinematic "
                 'movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-10-23',
 'place': 'Mount Dora',
 'county': 'Lake',
 'emoji': '🚽',
 'headline': 'Deputies say she handed over her license at a traffic stop, then drove off without it. Her explanation: "I just had to pee."',
 'blurb': 'Lake County deputies say the 33-year-old ran a red light, then left the stop and led them on a slow, lane-drifting 4.5-mile pursuit to a roadblock '
          "in Tavares. At the hospital she declined a urine sample, according to Guessing Headlights, which reported the case after the sheriff's office "
          'released video.',
 'charge': 'Fleeing or eluding with lights and sirens, DUI, refusing DUI testing',
 'source_name': 'Guessing Headlights via AOL',
 'source_url': 'https://www.aol.com/articles/florida-woman-hands-deputy-her-153043000.html',
 'image_prompt': 'Photorealistic, over-the-top night scene on a Central Florida highway lined with palm trees and gas-station lights: a small sedan creeping '
                 'along slowly while a parade of police cruisers with flashing lights follows behind at walking pace, a fictional deputy standing at the '
                 'roadside holding a driver license and staring after the car in disbelief, a glowing restroom sign on a distant closed gas station, cinematic '
                 'movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-11-18',
 'place': 'Kissimmee',
 'county': 'Osceola',
 'emoji': '👹',
 'headline': "Accused of a barefoot carjacking, a crash into a semi and a getaway into the woods, she reportedly told investigators she was fleeing 'demons.'",
 'blurb': "According to court records reported by Men's Journal and Guessing Headlights, the 32-year-old said she was headed to Miami but took a detour to "
          'escape the demons. The hospital interview ended when she reported a "spiritual attack."',
 'charge': 'Burglary of an unoccupied vehicle, petit theft; more charges tied to the carjacking and crash',
 'source_name': "Men's Journal",
 'source_url': 'https://mensjournal.com/news/florida-woman-accused-of-carjacking-claims-she-was-fleeing-demons',
 'image_prompt': 'Photorealistic, over-the-top dusk scene on a rural Osceola County road with cattle pastures and pine woods: a dented compact car nosed '
                 'against the side of a big rig, a pair of discarded headphones on the asphalt, a barefoot fictional woman glancing over her shoulder as she '
                 'dashes toward the trees, swirling dark storm clouds overhead with eerie purple light, deputies arriving with flashing lights, cinematic '
                 'movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-08',
 'place': 'Davie',
 'county': 'Broward',
 'emoji': '🚗',
 'headline': "Police say she jumped out of her Kia with no pants on and tried to get into a stranger's locked Lexus. Her breath tests: .280 and .285.",
 'blurb': 'Davie police say the 31-year-old Hollywood woman banged on the Lexus window and yanked the door handles in the Pine Island Plaza lot, then slipped her '
          'handcuffs after her DUI arrest.',
 'charge': 'Burglary of an occupied conveyance, DUI (BAC over .15), indecent public nudity, resisting without violence, cannabis possession',
 'source_name': 'Guessing Headlights via AOL',
 'source_url': 'https://www.aol.com/articles/florida-woman-tried-stranger-lexus-200155000.html',
 'story': 'davie-pantsless-woman-tries-to-get-into-strangers-lexus-dui-285'},
{'date': '2026-12-08',
 'place': 'Clearwater',
 'county': 'Pinellas',
 'emoji': '🎄',
 'headline': "After an argument on a neighbor's doorstep, police say she lit the neighbor's $50 artificial Christmas tree on fire, then refused to come out of her own "
             'house.',
 'blurb': 'Clearwater police say the 52-year-old threatened to set the house on fire, and within minutes the tree by the front door was burning. She admitted lighting '
          'it through her front door but would not come out, saying she could not afford bond, FOX 13 reported.',
 'charge': 'First-degree arson',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/clearwater-woman-arrested-after-setting-neighbors-christmas-tree-fire',
 'image_prompt': 'Photorealistic, over-the-top daytime scene on the front porch of a small Florida bungalow with a palm tree and a covered overhang: a cheap artificial '
                 'Christmas tree with tinsel and ornaments going up in dramatic orange flames by the front door, a fictional woman and her teenage daughter staring out '
                 'from behind a window in shock, a fictional neighbor across the street holding a garden hose with his jaw dropped, a police cruiser pulling up, '
                 'cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-04',
 'place': 'Frostproof',
 'county': 'Polk',
 'emoji': '🛻',
 'headline': 'Deputies say a burglar got his pickup stuck in the sand by the house. His ankle monitor did the rest.',
 'blurb': "Polk deputies say the victim's son spotted a social media post showing a white pickup stuck near the home after an iPhone and iPad were taken. The truck was "
          'registered to an 18-year-old Sebring man on probation, and his ankle monitor data placed him at the property.',
 'charge': 'Burglary, grand theft',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/stuck-truck-and-ankle-monitor-link-sebring-man-to-frostproof-burglary/',
 'image_prompt': 'Photorealistic, over-the-top daytime scene at a rural Central Florida home surrounded by orange groves and sandy dirt: a white pickup truck sunk to '
                 'its axles in soft sand, wheels spinning and kicking up a huge sandy spray, a fictional young man in a hoodie pushing on the tailgate with a chunky '
                 "electronic monitor glowing on his ankle, a fictional sheriff's deputy leaning on a patrol car in the background with a clipboard, cinematic "
                 'movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-09',
 'place': 'Cape Coral',
 'county': 'Lee',
 'emoji': '🕵️',
 'headline': 'She brought a "CIA" badge, fake warrants and a mobile printer to a scam victim\'s house. The real police were already inside.',
 'blurb': 'Cape Coral police say the 27-year-old woman showed up with more paperwork while officers were interviewing a resident who had lost more than $1.5 million in '
          'gold bars and crypto to fake federal agents, WBBH reported.',
 'charge': 'Impersonating a federal officer (felony)',
 'source_name': 'WBBH Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/cape-coral-cia-agent-scam-arrest/74666755',
 'story': 'cape-coral-fake-cia-agent-walks-into-police-interview-gold-bar-scam'},
{'date': '2026-12-11',
 'place': 'Pinellas Park',
 'county': 'Pinellas',
 'emoji': '🎮',
 'headline': 'Tased after a pickup truck break-in, he reportedly told officers at the hospital he had been playing Grand Theft Auto VI and wanted to do it in real life.',
 'blurb': "According to the arrest account reported by The Smoking Gun, the 29-year-old elbowed the truck's owner in the face and ran when officers arrived. Officers "
          'noted he was intoxicated and asked whether he was having a bad dream.',
 'charge': 'Burglary of an unoccupied conveyance, battery, resisting arrest',
 'source_name': 'The Smoking Gun',
 'source_url': 'http://www.thesmokinggun.com/documents/bizarre/gta-reenactment-bust-385290',
 'image_prompt': 'Photorealistic, over-the-top night scene in a Florida strip-mall parking lot under orange sodium lights: a battered old pickup truck with its door '
                 'ajar, a fictional young man in a hoodie frozen mid-stride with a dazed, video-game-glazed expression, glowing imaginary heads-up-display style shapes '
                 'floating around him with no readable text, a fictional police officer approaching with a stun device, palm trees silhouetted against neon-pink sky, '
                 'cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-11',
 'place': 'North Port',
 'county': 'Sarasota',
 'emoji': '🍊',
 'headline': 'Police say a pair tried to return stolen citrus trees to the store. Loss prevention noticed, and the trees never made it back to the car.',
 'blurb': 'North Port police say store loss prevention caught the 55-year-old man and 56-year-old woman during the attempted return, and officers arrested them in the '
          'parking lot as they loaded the trees. Police say they found drug paraphernalia in plain view and meth in the vehicle; the man was on probation for felony '
          'retail theft.',
 'charge': 'Not specified by police (retail theft investigation; methamphetamine found)',
 'source_name': 'WWSB ABC7 Sarasota',
 'source_url': 'https://www.mysuncoast.com/2026/12/11/2-arrested-after-trying-return-stolen-citrus-trees-north-port-police-say/',
 'image_prompt': 'Photorealistic, over-the-top daytime scene in a sunny Florida garden-center parking lot: a fictional middle-aged man and woman hurriedly stuffing '
                 'potted orange and lemon trees heavy with bright fruit into the back of a cramped hatchback, leaves sticking out the windows, a fictional store '
                 'loss-prevention worker in a vest and a fictional police officer walking up behind them with arms crossed, rows of potted citrus trees and blue sky, '
                 'cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-09',
 'place': 'Orange City',
 'county': 'Volusia',
 'emoji': '💵',
 'headline': 'He showed up to collect a $22,000 cash package. The Uber driver who was supposed to deliver it had called the deputies instead.',
 'blurb': "The Volusia County Sheriff's Office says the money came from a woman fooled by a fake antivirus refund scam. The driver got suspicious, called law "
          'enforcement, and deputies met the 40-year-old Titusville man at the Orange City drop-off, WKMG reported.',
 'charge': 'Organized scheme to defraud',
 'source_name': 'WKMG News 6',
 'source_url': 'https://www.clickorlando.com/news/local/2026/12/11/volusia-uber-driver-picks-up-over-22k-in-cash-thwarts-scam-deputies-say/',
 'story': 'uber-driver-22000-cash-scam-package-orange-city-arrest'},
{'date': '2026-12-09',
 'place': 'Palm Beach Gardens',
 'county': 'Palm Beach',
 'emoji': '💇',
 'headline': 'Police say he insisted the salon canceled his wedding-day appointment. The salon had no record of it. Then came the voicemails.',
 'blurb': 'According to a police report cited by CBS12, the man left angry voicemails for a Palm Beach Gardens hair salon saying he would come speak to the manager and '
          'threatening to blow the place up.',
 'charge': 'Threatening to bomb or discharge a destructive device',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/police-man-threatened-to-blow-up-salon-over-canceled-wedding-appointment-in-palm-beach-gardens-florida-crime-news',
 'image_prompt': 'Photorealistic, over-the-top scene inside a chic Florida hair salon with palm-frond wallpaper: a fictional stylist at the front desk holding an old '
                 'answering-machine style phone away from her ear as cartoonish waves of angry noise burst out of it, the open appointment book on the desk completely '
                 'blank, fictional clients in foil highlights and capes peeking over their magazines in alarm, cinematic movie-still lighting, invented fictional people '
                 'only, no logos, no readable text'},
{'date': '2026-12-09',
 'place': 'Boca Raton',
 'county': 'Palm Beach',
 'emoji': '📵',
 'headline': 'Her ex says she called him more than 4,000 times in about three months. After the court order, deputies say, she switched to blocked numbers.',
 'blurb': 'CBS12 reports the man documented 31 blocked calls, 20 voicemails and 8 texts after a no-contact injunction took effect in August. The 39-year-old Boca Raton '
          'woman was booked Dec. 9 and held without bond.',
 'charge': 'Aggravated stalking, violating a domestic violence injunction (8 counts)',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/boca-raton-woman-charged-with-stalking-after-repeatedly-contacting-ex-despite-injunction-31-blocked-calls-20-voicemails-8-text-messages-changed-numbers-florida-crime-news',
 'image_prompt': 'Photorealistic, over-the-top scene in a Florida apartment at night: a fictional man sitting on his couch buried up to his shoulders in a mountain of '
                 'ringing smartphones and old cordless phones, all screens glowing, more phones tumbling off the coffee table, his cat staring at him from the armrest, '
                 'palm tree silhouettes outside the window, cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-07',
 'place': 'Wimauma',
 'county': 'Hillsborough',
 'emoji': '🛁',
 'headline': "Deputies caught him mid-burglary, prying metal off the side of a house. Already in his haul: the homeowner's jacuzzi heater.",
 'blurb': 'Hillsborough deputies say the 46-year-old tried to run but was caught quickly on Noda Road. They say he had about $1,000 in property, including the heater he '
          'pulled off the jacuzzi, a rebuild kit, an AC cooler and a blower, CBS12 reported.',
 'charge': 'Burglary of an unoccupied dwelling, burglary of an unoccupied structure',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/florida/man-accused-of-taking-1000-in-items-including-jacuzzi-heater-from-side-of-a-home-florida-news-florida-crime',
 'image_prompt': 'Photorealistic, over-the-top morning scene behind a rural Florida home with live oaks and Spanish moss: a fictional man in work gloves frozen '
                 "mid-tiptoe, hugging a bulky jacuzzi heater unit with dangling wires, a leaf blower slung over his shoulder, while a fictional sheriff's deputy rounds "
                 'the corner of the house, a bubbling hot tub steaming in the background, cinematic movie-still lighting, invented fictional people only, no logos, no '
                 'readable text'},
{'date': '2026-12-04',
 'place': 'Cape Coral',
 'county': 'Lee',
 'emoji': '🎁',
 'headline': "Lowe's staff say he worked the gift card rack with a folder. Police say 79 of the cards had fake barcodes stuck on them.",
 'blurb': 'Cape Coral police say the man swapped tampered gift cards, fitted with barcode overlays that send the money to the scammer once activated, onto displays at '
          "two Lowe's stores. Officers stopped his SUV leaving the Southwest 25th Lane store and recovered 79 cards worth about $15,800, WBBH reported.",
 'charge': 'Fraud, grand theft, driving without a valid license',
 'source_name': 'WBBH Gulf Coast News',
 'source_url': 'https://www.gulfcoastnewsnow.com/article/cape-coral-gift-card-fraud-arrest/74654137',
 'image_prompt': 'Photorealistic, over-the-top scene in the bright aisle of a big home-improvement store at Christmastime: a fictional man in a polo shirt crouched '
                 'secretively at a spinning gift card display, a thick binder folder open in his arms bursting with dozens of blank colorful cards, while two fictional '
                 'store employees in aprons peek around the end of an aisle of paint cans with narrowed eyes, a Florida palm tree poinsettia display nearby, cinematic '
                 'movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-09',
 'place': 'Pinellas County',
 'county': 'Pinellas',
 'emoji': '📍',
 'headline': 'Investigators say an election activist mailed tracking chips to voters\' homes "to see where they ended." One ended up in an arrest affidavit.',
 'blurb': 'A 54-year-old Pinellas man admitted mailing several trackers to voter addresses, according to an FDLE affidavit cited by the Tampa Bay Times. One couple found out when '
          'a phone alert said a tracker nearby could see their location.',
 'charge': 'Installing or using a tracking device or application (felony)',
 'source_name': 'Tampa Bay Times',
 'source_url': 'https://www.yahoo.com/news/politics/articles/florida-election-activist-mailed-tracking-165141892.html',
 'story': 'pinellas-election-activist-mailed-tracking-devices-voters-arrested'},
{'date': '2026-12-05',
 'place': 'Fort Myers Shores',
 'county': 'Lee',
 'emoji': '🚙',
 'headline': 'Deputies say he followed a Jeep for nearly 10 miles and boxed it in at a RaceTrac. His reason: he thought the driver was having a medical episode.',
 'blurb': "The Lee County Sheriff's Office says the Moore Haven man in his 60s struck the Jeep several times near Parkview Drive, then blocked the driver into a parking spot, "
          'CBS12 reported. The sheriff\'s advice: "Do not take matters into your own hands."',
 'charge': 'False imprisonment, reckless driving',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/florida-man-arrested-after-alleged-road-rage-chase-and-parking-lot-blockade-florida-news-florida-crime',
 'image_prompt': 'Photorealistic, over-the-top scene at a bright Florida gas station at dusk: a fictional older man in a fishing shirt standing beside his pickup truck, which is '
                 'parked sideways blocking in a small boxy SUV, waving his arms like a crossing guard, a fictional deputy walking up with an eyebrow raised, palm trees, neon '
                 'canopy lights, cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-11-12',
 'place': 'Orlando',
 'county': 'Orange',
 'emoji': '🕓',
 'headline': 'Asked if she knew the time at the elementary school pickup line, deputies say she answered "time to pick up my kid," then added "Trump is still president."',
 'blurb': 'Orange County deputies responding to a report of an impaired driver at an Orlando elementary school say the 46-year-old had glassy eyes and slurred speech and refused '
          "a breath test, according to an arrest affidavit reviewed by Men's Journal.",
 'charge': 'DUI, refusal to submit to testing',
 'source_name': "Men's Journal",
 'source_url': 'https://www.mensjournal.com/news/florida-woman-arrested-on-dui-charge-at-school-pickup-says-trump-is-still-president',
 'image_prompt': 'Photorealistic, over-the-top afternoon scene in a Florida elementary school car pickup line: a long row of minivans under palm trees, a fictional deputy leaning '
                 'toward the window of a small gray hatchback holding up a giant wristwatch, the fictional driver inside gesturing confidently, a crossing guard with a stop '
                 'paddle staring in disbelief, golden light, cinematic movie-still lighting, invented fictional people only, no children visible, no logos, no readable text'},
{'date': '2026-11-17',
 'place': 'DeLand',
 'county': 'Volusia',
 'emoji': '🐻',
 'headline': "A wildlife officer found him trimming the paws off a dead bear on State Road 40. He said they were souvenirs.",
 'blurb': 'An FWC officer responding to a report of a dead bear west of Byrd Road says a 47-year-old Sanford man was "harvesting" its paws, with two freshly cut paws on a '
          'trash bag in his open trunk, the Daytona Beach News-Journal reported. He told the officer they were souvenirs; arraignment is set for Dec. 14.',
 'charge': 'Possession of black bear parts (misdemeanor)',
 'source_name': 'Daytona Beach News-Journal (via Yahoo News)',
 'source_url': 'https://www.yahoo.com/news/us/articles/sanford-man-arrested-found-cutting-162207869.html',
 'image_prompt': 'Photorealistic, over-the-top roadside scene on a rural two-lane Florida highway lined with pine woods: a fictional man frozen mid-step beside the open trunk of a '
                 'small silver sedan, guiltily hiding a black trash bag behind his back, while a fictional wildlife officer in a green uniform stands with hands on hips and one '
                 'eyebrow raised, a big black bear shape lying peacefully in the tall grass in soft focus, golden afternoon light, cinematic movie-still lighting, invented '
                 'fictional people only, no gore, no logos, no readable text'},
{'date': '2026-12-08',
 'place': 'Miami-Dade',
 'county': 'Miami-Dade',
 'emoji': '🛴',
 'headline': 'Already arrested for mail theft in October, deputies say he went back to stealing mail. The getaway e-scooter did not cooperate.',
 'blurb': 'The Miami-Dade Sheriff\'s Office says a 36-year-old man first arrested in a Homestead mail theft case was caught stealing mail in another South Florida '
          'neighborhood and fell off his electric scooter while fleeing deputies, Local 10 reported.',
 'charge': 'Dozens of new charges tied to mail theft, as reported',
 'source_name': 'Local 10 News',
 'source_url': 'https://www.local10.com/news/local/2026/12/08/mdso-miami-dade-mail-theft-suspect-arrested-again-after-falling-off-electric-scooter-while-fleeing-deputies/',
 'image_prompt': 'Photorealistic, over-the-top scene on a palm-lined South Florida suburban street at dusk: a fictional man in a hoodie tumbling sideways off a zooming electric '
                 'kick scooter, a huge cloud of envelopes and postcards exploding into the air around him like confetti, a row of open curbside mailboxes behind him, fictional '
                 'deputies jogging up in the background with flashlights, warm pink sunset sky, cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-02',
 'place': 'Tampa',
 'county': 'Hillsborough',
 'emoji': '🚤',
 'headline': "Asked his name by a wildlife officer, he allegedly said 'Oh, I don't know. Bye!' and sped off on a jet ski. He came back 45 minutes later.",
 'blurb': 'FWC says the 43-year-old was riding after dark with no life jacket at the Courtney Campbell Causeway Boat Ramp; a White Claw and a Yeti cup went overboard in the '
          'getaway. Officers waited by his truck, and he fell off the jet ski when he returned, according to the arrest report.',
 'charge': 'Boating under the influence, fleeing in a boat, resisting an FWC officer, resisting without violence, corruption by threat',
 'source_name': 'WFLA',
 'source_url': 'https://www.yahoo.com/news/articles/tampa-man-charged-boating-under-155609691.html',
 'story': 'tampa-jet-ski-bui-bye-fleeing-fwc-courtney-campbell'},
{'date': '2026-12-07',
 'place': 'Palm Beach',
 'county': 'Palm Beach',
 'emoji': '🚀',
 'headline': 'Behind on a lease, deputies say he sent his landlords a video threatening to launch missiles at them. He did not, investigators note, own any missiles.',
 'blurb': 'A 47-year-old Lake Worth man was arrested after allegedly occupying two Palm Beach apartment units without permission, CBS12 reported. Investigators say the missile '
          "video appeared to be recorded in 2024 about a different situation, and that he also emailed a death threat aimed at his estranged wife's coworker.",
 'charge': 'Burglary, two counts of written or electronic threats, unlawful use of a two-way communication device, trespassing',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/florida-man-accused-of-threatening-to-launch-missiles-at-landlords-over-rent-dispute-erick-marcell-tavarez-lake-worth-palm-beach-police-sheriffs-office-burglary-electronic-death-threats-south-florida-news-december-8-2026',
 'image_prompt': 'Photorealistic, over-the-top scene in a sunny Palm Beach apartment hallway: a fictional middle-aged landlord couple in matching polo shirts staring in horror at '
                 'a smartphone screen glowing with a cartoonish toy rocket emoji-style image, behind them a comically small plastic toy rocket lying harmlessly on the tile floor, '
                 'oceanfront windows with palm trees and turquoise water, fictional deputies in the background, cinematic movie-still lighting, invented fictional people only, no '
                 'logos, no readable text'},
{'date': '2026-12-05',
 'place': 'Edgewater',
 'county': 'Volusia',
 'emoji': '🍸',
 'headline': 'The New Smyrna Beach police chief worked the Christmas parade, then got hit on the drive home. Police say the other driver had two bottles of vodka.',
 'blurb': "Edgewater police say a 34-year-old driver pulled into the path of Chief Christopher Kirk's department vehicle near South Ridgewood Avenue and showed signs of "
          'impairment. The chief had scratches and bruises and is doing well, WFTV reported; she was released on bond the next day.',
 'charge': 'DUI',
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/new-smyrna-beach-police-chief-injured-crash-involving-dui-driver/7T53ICVMWZEZPN4IVKKMLUEO2M/',
 'image_prompt': 'Photorealistic, over-the-top nighttime scene on a small Florida coastal town street after a Christmas parade: a police SUV with a gently crumpled fender and a '
                 'sedan nose to nose under twinkling holiday lights strung between palm trees, parade confetti and a stray Santa hat in the road, two oversized glass bottles '
                 'glinting on the sedan passenger seat, fictional officers with flashlights, cinematic movie-still lighting, invented fictional people only, no logos, no readable '
                 'text, no badges'},
{'date': '2026-12-08',
 'place': 'Wildwood',
 'county': 'Sumter',
 'emoji': '👟',
 'headline': "He dodged the Wawa cameras while walking out with two cases of Modelo. Police say his 'Air Jordan' neck tattoo did not dodge anything.",
 'blurb': 'Wildwood police say a 42-year-old Ocala man left the Wawa at County Road 466 and U.S. 301 with $67.98 in beer and drove off in a silver Lexus. A detective traced the '
          'car to a later traffic stop, and bodycam stills showed the same jumping-man tattoo, Villages-News reported.',
 'charge': 'Retail petit theft',
 'source_name': 'Villages-News.com',
 'source_url': 'https://www.villages-news.com/2026/12/08/beer-thiefs-lexus-getaway-from-wawa-foiled-by-air-jordan-neck-tattoo/',
 'image_prompt': 'Photorealistic, over-the-top scene outside a bright Florida convenience store at night: a fictional man in a hoodie striding toward a silver sedan carrying two '
                 'huge cases of beer, his face turned away from a security camera, while a comically giant spotlight from the camera lands perfectly on a stylized '
                 'basketball-player silhouette tattoo on his neck, palm trees and gas pumps glowing, cinematic movie-still lighting, invented fictional people only, no logos, no '
                 'brand names, no readable text'},
{'date': '2026-12-08',
 'place': 'Indiantown',
 'county': 'Martin',
 'emoji': '🚿',
 'headline': 'A prison guard fired a shotgun at a suspected smuggler. Deputies found him later, rinsing off with a ranch hose.',
 'blurb': "Martin County deputies say a 41-year-old man was spotted outside Martin Correctional Institution before dawn with cellphones, AirPods, shoes, toiletries, cigarettes and a "
          "half-pound of marijuana. A guard fired a shotgun and missed; after a fog-bound K-9 and helicopter search, a ranch worker spotted the man trying to wash himself off with a hose.",
 'charge': 'Introducing contraband into a correctional facility, trespassing, possession of cannabis',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/crime/martin-correctional-institution-prison-guard-fires-shotgun-suspect-attempts-smuggle-contraband-into-prison-smuggled-cellphones-airpods-shoes-toiletries-marijuana-crime-florida-news',
 'image_prompt': 'Photorealistic, over-the-top foggy dawn scene on a rural Florida cattle ranch: a fictional man in muddy clothes hunched by a fence spraying himself with a green garden '
                 'hose, a backpack spilling out sneakers, shampoo bottles, earbuds and cellphones onto the wet grass, a curious cow staring at him, a fictional ranch hand in a cowboy hat '
                 'pointing from a pickup, a sheriff helicopter searchlight cutting through thick fog and a distant prison fence with razor wire, cinematic movie-still lighting, invented '
                 'fictional people only, no logos, no readable text'},
{'date': '2026-12-04',
 'place': 'Port Orange',
 'county': 'Volusia',
 'emoji': '🍺',
 'headline': "Already facing an October DUI, police say she sped out of a gas station, then told officers she just matched a shoplifter's description.",
 'blurb': 'Port Orange police say a Daytona Beach woman with a suspended license was stopped shortly after midnight with an open IPA and a cup of brown liquid in the console, plus a pack '
          'of cigarettes reportedly taken from the gas station. It is her second DUI arrest in about seven weeks, FOX 35 reported.',
 'charge': 'DUI, driving with a suspended license, refusing to submit to testing',
 'source_name': 'FOX 35 Orlando',
 'source_url': 'https://www.fox35orlando.com/news/florida-woman-arrested-dui-after-release-from-previous-dui-case',
 'image_prompt': 'Photorealistic, over-the-top late-night scene outside a closed neon-dark Florida beach-town bar: a fictional woman in a sparkly top gesturing dramatically at two '
                 'fictional police officers as if explaining a very complicated alibi, her car parked crooked behind her with an oversized beer can and a giant plastic cup glowing in '
                 'the center console, a fluorescent-lit gas station across the street, palm trees and orange construction barrels, cinematic movie-still lighting, invented fictional '
                 'people only, no logos, no readable text'},
{'date': '2026-11-19',
 'place': 'Ormond Beach',
 'county': 'Volusia',
 'emoji': '🛻',
 'headline': "Investigators say she flattened the tires on her ex's pickup and on his new girlfriend's orange 'General Lee' Ram.",
 'blurb': "A 24-year-old Ormond Beach woman paid her ex $2,000 over Zelle to settle the tire damage, according to an affidavit cited by Men's Journal. His new girlfriend says none of it "
          'covered her custom orange truck, so she pressed charges.',
 'charge': 'Felony criminal mischief ($1,000 or more)',
 'source_name': "Men's Journal",
 'source_url': 'https://www.mensjournal.com/news/florida-woman-accused-of-vandalizing-exs-new-girlfriends-general-lee',
 'story': 'ormond-beach-woman-general-lee-ram-tires-ex-new-girlfriend'},
{'date': '2026-12-04',
 'place': 'Windermere',
 'county': 'Orange',
 'emoji': '🍝',
 'headline': 'She skipped a $2,341 dinner for 14. Deputies say she then faked the community service she got for it.',
 'blurb': "Orange County deputies say a 55-year-old woman told a judge under oath she'd finished 30 hours of court-ordered community service, then turned in a form from a Haines City charity that "
          "says she never served there and that its director's signature was forged.",
 'charge': 'Perjury in an official proceeding, false official statements, forgery, uttering a forged instrument, tampering with evidence',
 'source_name': 'WFTV',
 'source_url': 'https://www.wftv.com/news/local/florida-woman-accused-perjury-forgery-over-unpaid-restaurant-bill/J6QMFVBCXZHZRCHOGMAU62DQAM/',
 'story': 'windermere-dine-and-dash-fake-community-service-perjury-forgery'},
{'date': '2026-12-06',
 'place': 'Clearwater',
 'county': 'Pinellas',
 'emoji': '🎖️',
 'headline': 'Clocked at 110 mph on U.S. 19, the 19-year-old Marine had an excuse: he was late for drill.',
 'blurb': 'Deputies say a 19-year-old Marine weaved a gray Infiniti through traffic in a 55 mph zone shortly after 6 a.m. Sunday, then told the deputy he knew he was speeding because he was late for '
          'drill at MacDill Air Force Base.',
 'charge': 'Dangerous excessive speeding (Florida\'s "super speeder" law)',
 'source_name': '10 Tampa Bay (WTSP)',
 'source_url': 'https://www.wtsp.com/article/news/local/pinellascounty/marine-he-was-late-for-drill-clocked-speed-110mph-clearwater/67-8a3c84a2-75bc-492b-8bf9-7b85a2f20be4',
 'image_prompt': 'Photorealistic, over-the-top early-morning highway scene on a wide Florida commercial boulevard at sunrise: a gray sedan streaking past slower cars with motion blur, a fictional '
                 'young man in a crisp military-style uniform shirt gripping the wheel with a panicked face and a wristwatch held up, a sheriff patrol car with flashing lights in hot pursuit, palm '
                 'trees and strip-mall silhouettes in pink dawn light, cinematic movie-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-04',
 'place': 'Lakeland',
 'county': 'Polk',
 'emoji': '🥤',
 'headline': 'The blue cup was in the console. Then the deputy came back and it was in her purse, next to a Twisted Tea.',
 'blurb': 'Polk County deputies say a 53-year-old Bradenton woman stopped on I-4 near Lakeland first said the cup held only tea, then said she hid it because it was alcoholic tea and would look bad. '
          'Deputies say her license was revoked in August over a prior DUI.',
 'charge': 'Tampering with evidence; DUI; driving while license revoked; possession of a revoked license',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/bradenton-woman-arrested-on-i-4-near-lakeland-after-blue-cup-vanishes-from-console/',
 'image_prompt': 'Photorealistic, over-the-top roadside traffic-stop scene on a sunny Florida interstate shoulder: an SUV with its driver door open, a giant oversized handbag on the passenger seat '
                 'with a bright blue plastic cup dramatically peeking out of it like a spy, a fictional sheriff deputy in sunglasses raising one eyebrow while leaning toward the window, semi trucks '
                 'rushing past in the background, cinematic movie-still lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-06',
 'place': 'Alturas',
 'county': 'Polk',
 'emoji': '🥤',
 'headline': 'Refused beer at 4 a.m., he allegedly threatened the Circle K clerk and walked out with a Polar Pop instead.',
 'blurb': 'Polk County deputies say a 36-year-old man threatened to kill the Alturas clerk who would not sell him beer, then left with an unpaid fountain drink. Deputies say he hit the responding '
          'deputy, was Tased and kept threatening deputies and their families in handcuffs.',
 'charge': '17 counts, including battery on a law enforcement officer and threatening public servants',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/man-arrested-accused-threatening-kill-circle-k-store-clerk-alturas-not-selling-him-beer-pcso',
 'story': 'alturas-circle-k-4am-beer-refused-threats-polar-pop-17-counts'},
{'date': '2026-12-06',
 'place': 'Tampa',
 'county': 'Hillsborough',
 'emoji': '↩️',
 'headline': 'Troopers say she drove the wrong way on I-4, killed her headlights and fled. Her explanation: she missed her exit.',
 'blurb': 'FHP says a 21-year-old Bradenton woman drove the wrong way on westbound I-4 near I-275 shortly before 1 a.m. Sunday, passed a trooper with his lights on and nearly hit several cars. The '
          'FHP helicopter tracked her until a trooper stopped her with a PIT maneuver; she told troopers she turned around because she missed her exit.',
 'charge': 'Reckless driving; fleeing and attempting to elude a law enforcement officer',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/bradenton-woman-driving-wrong-way-i-4-fhp-trooper',
 'image_prompt': 'Photorealistic, over-the-top late-night interstate scene in Tampa: a small silver sedan with its headlights switched off driving the wrong way down a wide, empty-ish highway under '
                 'orange sodium lights, oncoming cars swerving with headlights blazing, a highway patrol car with flashing blue lights giving chase, a police helicopter spotlight beaming down from '
                 'above, a big green exit sign overhead left blank, city skyline glowing in the distance, cinematic long-exposure light streaks, invented fictional people only, no logos, no readable '
                 'text'},
{'date': '2026-12-04',
 'place': 'Doral',
 'county': 'Miami-Dade',
 'emoji': '🏘️',
 'headline': "Voted out as HOA president, police say he then helped himself to $76,000 of the neighborhood's money.",
 'blurb': 'Doral police say their brand-new HOA task force made its first arrest: a former Doral Woods homeowners association president accused of repeatedly withdrawing $76,000 after he was voted '
          'out and trying to scam residents. Boca Raton police helped take him into custody.',
 'charge': 'Theft from the homeowners association (as reported)',
 'source_name': 'NBC 6 South Florida',
 'source_url': 'https://www.nbcmiami.com/news/local/former-doral-woods-hoa-president-accused-of-stealing-76k-from-community-police-say/3896542/',
 'image_prompt': 'Photorealistic, over-the-top South Florida suburban scene: a tidy gated-community clubhouse with a palm-lined entrance and a perfectly manicured lawn, a fictional man in a polo '
                 'shirt sprinting away from the clubhouse doors clutching an overstuffed bank bag with cash fluttering out behind him like confetti, a row of fictional neighbors in visors and '
                 'sunglasses glaring with arms crossed by the mailbox kiosk, a stack of meeting agendas blowing across the parking lot, bright midday sun, cinematic news-photo look, invented '
                 'fictional people only, no logos, no readable text'},
{'date': '2026-12-02',
 'place': 'Vero Beach',
 'county': 'Indian River',
 'emoji': '📸',
 'headline': 'Investigators say a Vero Beach officer ran about 360 license plate camera searches on his ex and a new girlfriend. Some were labeled "Test."',
 'blurb': 'A 30-year-old former Vero Beach police officer resigned and turned himself in Dec. 2, accused of searching four license plates in the Flock camera system about 360 times without case '
          'numbers, CBS12 reports. Investigators say many searches were made off duty and tagged "Test," "road rage" or "suspicious incident"; his trainees said he never taught them a "test" search.',
 'charge': 'Offense against computer users (third-degree felony)',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/former-vero-beach-officer-allegedly-used-flock-cameras-to-keep-tabs-on-women-he-dated',
 'image_prompt': 'Photorealistic, over-the-top late-night scene inside a dim Florida police substation office: a fictional uniformed officer hunched over a glowing computer monitor in the dark, his '
                 'face lit blue, surrounded by towering stacks of printed photos of car license plates taped to every wall like a detective conspiracy board, red string connecting them, a cold cup '
                 'of coffee and a half-eaten Cuban sandwich on the desk, palm trees outside the window under a streetlight, cinematic noir lighting, invented fictional people only, no logos, no '
                 'readable text, plates shown blank'},
{'date': '2026-12-01',
 'place': 'Lake Wales',
 'county': 'Polk',
 'emoji': '🚛',
 'headline': "Hired to haul away a demolition job, he dumped it in a county park instead, deputies say. A dead person's checks were in the pile.",
 'blurb': 'Polk County deputies say a 38-year-old St. Cloud contractor, who was not licensed, dumped construction debris and household trash at Sumica Park after a landfill turned him away. He and '
          'his 17-year-old son were arrested Dec. 1, and deputies re-arrested him at the jail two days later as he was bonding out.',
 'charge': 'Felony illegal dumping; grand theft; witness tampering; resisting without violence; falsely claiming to be a licensed contractor; and more',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/st-cloud-man-17-year-old-son-face-felony-charges-lake-wales-park-dumping',
 'story': 'lake-wales-sumica-park-illegal-dumping-dead-peoples-checks-father-son'},
{'date': '2026-12-01',
 'place': 'Mulberry',
 'county': 'Polk',
 'emoji': '💵',
 'headline': 'She paid a $96 ride-share fare with a $100 bill and said keep the change. Deputies say the bill was fake.',
 'blurb': 'Polk County deputies say a 47-year-old Mulberry woman paid for rides to Tampa and north Lakeland with a counterfeit $100 bill and told the driver to keep the $4. The driver learned the '
          'bill was fake when he tried to deposit it, and the woman turned herself in on Dec. 1.',
 'charge': 'Uttering a false bank note; petit theft',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/keep-the-change-polk-county-woman-turns-herself-in-after-paying-ride-share-driver-with-fake-100/',
 'image_prompt': 'Photorealistic, over-the-top night scene inside a ride-share car parked at a Central Florida curb: a fictional woman in the back seat grandly handing a crisp $100 bill over the '
                 'front seat with a dismissive wave, while the fictional driver squints at the bill under the dome light and it looks comically fake, slightly the wrong color with a cartoonish face, '
                 'a phone mount glowing on the dash, palm trees and gas station lights outside, cinematic lighting, invented fictional people only, no logos, no rideshare branding, no readable text'},
{'date': '2026-11-24',
 'place': 'Sarasota',
 'county': 'Sarasota',
 'emoji': '📱',
 'headline': "A city iPhone vanished from the IT director's desk. Police say Apple traced it to Colombia.",
 'blurb': "Sarasota police say the city's former IT director, 52, had an employee order an iPhone 17 Pro Max on someone else's upgrade, and the phone disappeared from his desk. Apple records tied it "
          'to a woman in Valledupar, Colombia, and he was arrested in Bradenton on Nov. 24.',
 'charge': 'Grand theft ($750 to $5,000)',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/former-sarasota-director-arrested-after-missing-city-iphone-traced-colombia',
 'story': 'sarasota-former-it-director-city-iphone-traced-colombia-grand-theft'},
{'date': '2026-11-23',
 'place': 'Winter Haven',
 'county': 'Polk',
 'emoji': '🛻',
 'headline': 'He found a stranger in his pickup, climbed into the bed to stop her, and rode through two towns screaming for help, deputies say.',
 'blurb': "Polk County deputies say a 26-year-old woman locked herself in a man's F-150 at a Winter Haven body shop and drove off with him in the truck bed, waving at drivers for help, until a "
          'deputy spotted them near Lakeland and she crashed into a ditch. The man was thrown into the cab and needed stitches; deputies say she claimed to be deaf and 15.',
 'charge': 'Attempted murder while engaged in kidnapping; kidnapping; carjacking; fleeing to elude causing serious injury; false ID to law enforcement; and more',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/woman-accused-trying-fling-truck-owner-his-death-during-polk-county-carjacking',
 'image_prompt': 'Photorealistic, over-the-top daytime scene on a Central Florida highway lined with palms and orange groves: a white full-size pickup truck speeding along a two-lane road with a '
                 'frantic fictional middle-aged man crouched in the truck bed, clinging to the side with one hand and waving wildly at passing cars with the other, mouth open in a shout, a shocked '
                 'fictional driver in the next lane holding a phone to her ear, a sheriff SUV with lights on appearing far behind, bright harsh sun, dashcam-still look, invented fictional people '
                 'only, no logos, no readable text'},
{'date': '2026-12-04',
 'place': 'Stuart',
 'county': 'Martin',
 'emoji': '🎅',
 'headline': 'Deputies say a suspected drunk driver fled toward a packed Christmas parade. Police PIT-maneuvered him moments before the floats.',
 'blurb': 'Martin County deputies say a detective heading to the Stuart Christmas Parade spotted the 65-year-old driving erratically a few miles away, and he refused to stop. Stuart police '
          'spun his vehicle out just before it reached East Ocean Boulevard, where thousands of spectators were lined up. No injuries were reported.',
 'charge': 'Driving under the influence; two counts of fleeing and eluding',
 'source_name': 'WPTV',
 'source_url': 'https://www.wptv.com/news/treasure-coast/region-martin-county/suspected-drunk-driver-stopped-just-before-reaching-crowded-stuart-christmas-parade-route-sheriff-says',
 'image_prompt': 'Photorealistic, over-the-top night scene on a palm-lined Florida downtown boulevard decorated for Christmas: a lit-up parade float shaped like a giant sleigh and crowds in '
                 'Santa hats in the background, while in the foreground a dented sedan sits spun sideways across the road after a police PIT maneuver, a police cruiser nosed against its rear '
                 'bumper, red and blue lights mixing with twinkling holiday lights, a fictional deputy jogging up with a flashlight, cinematic news-photo look, invented fictional people only, '
                 'no logos, no readable text'},
{'date': '2026-12-03',
 'place': 'Lake Wales',
 'county': 'Polk',
 'emoji': '📞',
 'headline': 'Woman gets a ticket for driving around a roadblock, follows the deputy and calls 911 to complain. It ends with a trafficking charge.',
 'blurb': 'Polk County deputies say the 48-year-old was cited after driving around a road closure for utility crews, then trailed the deputy and dialed 911 over the ticket. Deputies '
          'arrested her for misusing 911, found marijuana in her car, and a jail body scan turned up 28 bags of fentanyl she had hidden on her body, Sheriff Grady Judd said.',
 'charge': 'Drug trafficking (fentanyl); misuse of 911; marijuana possession',
 'source_name': 'CBS12',
 'source_url': 'https://cbs12.com/news/addicted-florida/florida-woman-calls-911-over-ticket-deputies-find-28-bags-of-fentanyl-polk-county-sheriff-fentanyl-fentanyl-trafficking-drug-trafficking-hidden-drugs-body-scan-jail-booking-traffic-ticket',
 'image_prompt': 'Photorealistic, over-the-top daytime scene on a rural Florida road lined with pine trees and a utility bucket truck working on power lines: a small sedan with dark tinted '
                 'windows tailgating a sheriff patrol SUV, the fictional woman driver visibly shouting into her phone held to her ear while waving a paper traffic ticket out the window, '
                 'orange traffic cones and a road-closed barricade in the rearview, bright harsh Florida sun, dashcam-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-03',
 'place': 'West Palm Beach',
 'county': 'Palm Beach',
 'emoji': '🛵',
 'headline': "Man on a lightless moped begs deputies not to open his backpack because of 'personal photos.' They found meth instead.",
 'blurb': 'Palm Beach County deputies say they stopped the 39-year-old riding an unregistered moped in the dark with no lights and a license suspended for years. He said the backpack held '
          'private photos of himself; deputies say it held 14 grams of meth, fentanyl capsules and paraphernalia. His dog JoJo briefly delayed things until his mom picked the dog up.',
 'charge': 'Trafficking in methamphetamine; delivery of a controlled substance; possession of drug paraphernalia; driving with a suspended license; failure to register a motor vehicle',
 'source_name': 'CBS12',
 'source_url': 'https://cbs12.com/news/local/naked-photos-excuse-backfires-during-west-palm-beach-drug-bust-west-palm-beach-palm-beach-county-florida-drug-bust-drug-arrest-methamphetamine-crystal-meth-fentanyl-drug-trafficking-controlled-substance-drug-paraphernalia-palm-beach-county',
 'image_prompt': 'Photorealistic, over-the-top night scene on a dark West Palm Beach street lined with royal palms: a beat-up moped with no headlight parked at the curb, a fictional '
                 'deputy in a green uniform holding open a black backpack and pulling out a glasses case with a skeptical look, a fictional man on a bus bench nearby looking sheepish, '
                 'a scruffy dog on a leash barking at the deputy, glow of a patrol car spotlight, bodycam-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-03',
 'place': 'Lakeland',
 'county': 'Polk',
 'emoji': '🧺',
 'headline': 'Deputies searched the house for a wanted woman. They found her folded inside a front-load washing machine.',
 'blurb': 'Polk County deputies say they got a tip that the 34-year-old, wanted on two warrants tied to meth charges, was at a home on Hicks Road and found her squeezed into the washer in the '
          'laundry room. Getting her out was difficult, and she allegedly tangled with a police K-9 along the way.',
 'charge': 'Outstanding warrants; battery on a police canine; resisting an officer without violence; violation of probation',
 'source_name': 'Tampa Free Press',
 'source_url': 'https://www.tampafp.com/wanted-lakeland-woman-attempts-spin-cycle-escape-found-hiding-in-washing-machine/',
 'image_prompt': 'Photorealistic, over-the-top scene in a cramped Florida laundry room: a white front-load washing machine with its round glass door open and a fictional woman in a hoodie folded '
                 'impossibly inside the drum, only her sneakers and one hand sticking out, a fictional sheriff deputy in a green uniform crouching with a flashlight and a police German shepherd '
                 'peering in beside him, a laundry basket knocked over with socks everywhere, harsh flashlight glare, bodycam-still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-03',
 'place': 'Fort Pierce',
 'county': 'St. Lucie',
 'emoji': '🏍️',
 'headline': 'Police say a motorcyclist topped 140 mph fleeing officers through downtown Fort Pierce, then posted his own video of the ride.',
 'blurb': 'Fort Pierce police say the September chase started downtown and continued onto U.S. 1, and the 20-year-old Port St. Lucie rider later shared firsthand video on social media. He was '
          'arrested this week.',
 'charge': 'Aggravated fleeing and eluding; reckless driving; super speeder; operating a motorcycle without an endorsement',
 'source_name': 'WPBF 25 News',
 'source_url': 'https://www.wpbf.com/article/florida-man-accused-140-mph-fort-pierce-arrested/74615281',
 'image_prompt': 'Photorealistic, over-the-top night scene on a Florida coastal highway lined with palm trees: a sport motorcycle streaking past as a blur of light trails at extreme speed, the '
                 'fictional rider in a black helmet holding a phone on a selfie mount filming himself, a police cruiser with flashing blue lights far behind, neon storefronts smeared by motion blur, '
                 'cinematic action-movie lighting, invented fictional people only, no logos, no readable text'},
{'date': '2026-12-03',
 'place': 'Fort Walton Beach',
 'county': 'Okaloosa',
 'emoji': '🦎',
 'headline': 'FWC says a man sold Gila monsters, venomous snakes and protected indigo snakes to undercover officers for two years. 57 charges.',
 'blurb': 'Wildlife officers say the 55-year-old had no permits, and a search of his home turned up a green anaconda, a reticulated python, tegus and more.',
 'charge': 'Six felony counts of selling a venomous reptile; five felony counts of unlawful use of a two-way communication device; 46 misdemeanors',
 'source_name': 'WEAR News',
 'source_url': 'https://weartv.com/news/local/fwc-charges-fort-walton-beach-man-after-investigation-into-illegal-sale-of-reptiles',
 'story': 'fort-walton-beach-man-57-charges-venomous-reptile-sting-gila-monsters'},
{'date': '2026-12-03',
 'place': 'West Palm Beach',
 'county': 'Palm Beach',
 'emoji': '🎄',
 'headline': "Police say he helped haul $56,825 in light-show gear out of a tent beside the city's sand Christmas tree.",
 'blurb': 'West Palm Beach police say surveillance video showed two men making several trips to a pickup early Dec. 2, and the $56,000 lighting console later turned up at his home. He told '
          'investigators he went to Clematis Street after a kava bar and cannot remember what happened next.',
 'charge': 'Burglary of an unoccupied structure; grand theft',
 'source_name': 'CBS12 News',
 'source_url': 'https://cbs12.com/news/local/humbug-man-accused-of-stealing-56825-in-equipment-from-sandi-tree-site-downtown-west-palm-beach-waterfront-sculpture-holiday-in-paradise-sand-sculpture',
 'story': 'west-palm-beach-sandi-tree-light-show-equipment-stolen-humbug'},
{'date': '2026-12-03',
 'place': 'Miami',
 'county': 'Miami-Dade',
 'emoji': '⌚',
 'headline': 'Woman met a man at a casino blackjack table. Police say she left his apartment with two suitcases and two safes full of Cartier.',
 'blurb': 'North Miami Beach police say the safes held about $200,000 in Cartier watches and jewelry, taken in May 2025 after the pair left the Seminole Hard Rock together. The 23-year-old Texas '
          'woman was arrested Thursday at Miami International Airport, nearly five months after a warrant was issued.',
 'charge': 'First-degree grand theft; organized scheme to defraud',
 'source_name': 'CBS News Miami',
 'source_url': 'https://www.cbsnews.com/miami/news/north-miami-beach-casino-woman-arrested-luxury-jewelry-theft/',
 'image_prompt': 'Photorealistic, over-the-top dawn scene in a sleek Miami high-rise apartment hallway: two rolling suitcases and two small metal wall safes stacked on a luggage cart being wheeled '
                 'toward an elevator by a fictional woman in a sparkly evening dress seen only from behind, a trail of gold watches spilling out of a half-open safe onto the carpet, Biscayne Bay '
                 'glowing pink through a window at the end of the hall, security-camera still look, invented fictional people only, no logos, no readable text'},
{'date': '2026-11-12',
 'place': 'Plantation',
 'county': 'Broward',
 'emoji': '🥜',
 'headline': 'Police say a man mailed a greeting card coated in peanut butter to a longtime friend with a severe peanut allergy.',
 'blurb': 'Investigators say the woman got hives after opening the card in August 2025, and they traced the envelope, sent under a fake name and return address, to stamps bought at a Davie post '
          'office kiosk. The 68-year-old was arrested at his Plantation home.',
 'charge': 'Aggravated battery with a deadly weapon; culpable negligence',
 'source_name': 'WEAR',
 'source_url': 'https://weartv.com/news/local/florida-man-accused-of-mailing-peanut-butter-smeared-card-to-woman-with-deadly-allergy-11-15-2026',
 'image_prompt': 'Photorealistic, over-the-top close-up of a suburban Florida mailbox at sunny midday, its door hanging open with a pastel greeting card envelope poking out, the card inside visibly '
                 'smeared with thick brown peanut butter, a single whole peanut balanced on top, palm fronds and a pink stucco house blurred behind, dramatic shallow depth of field, news-photo look, '
                 'no people, no logos, no readable text'},
{'date': '2026-12-01',
 'place': 'Coconut Grove',
 'county': 'Miami-Dade',
 'emoji': '🛥️',
 'headline': 'Fired yacht captain allegedly keeps coming back for dive gear, wine, a defibrillator and finally the $200,000 tender.',
 'blurb': 'Miami police say the 50-year-old ex-captain, fired in October, made repeated trips to the 97-foot yacht at Grove Isle Marina, and that the tender was later found adrift in Biscayne Bay on '
          'an empty tank. He denies taking the cash or gun the owner reported missing.',
 'charge': 'Burglary; first-degree grand theft',
 'source_name': 'Local 10 News (WPLG)',
 'source_url': 'https://www.local10.com/news/local/2026/12/02/fired-miami-yacht-captain-takes-items-causes-damage-totaling-nearly-200k-cops-say/',
 'story': 'miami-fired-yacht-captain-tender-adrift-defibrillator-coconut-grove'},
{'date': '2026-12-02',
 'place': 'Tallahassee',
 'county': 'Leon',
 'emoji': '🚧',
 'headline': 'More than 200 FDOT signs, poles and brackets turn up at a Tallahassee home, some of them in a burn pit out front.',
 'blurb': 'Deputies say they found $40,124.54 worth of state road signs and hardware at his house, with signs in a burn pit that appeared to be used to strip off the markings. He told them an FDOT '
          'worker gave him permission, but could not provide details of the contract he described.',
 'charge': 'Grand theft',
 'source_name': 'WCTV',
 'source_url': 'https://www.wctv.tv/2026/12/02/tallahassee-man-accused-stealing-more-than-40k-fdot-signs-other-property/',
 'image_prompt': 'Photorealistic, over-the-top North Florida front yard at dusk under tall pines: a towering, teetering pile of more than two hundred green highway signs, orange-and-white road '
                 'signs, metal poles and brackets stacked higher than the house, a smoky backyard burn pit glowing in front with a few blank sign panels sticking out of it, a fictional man in a '
                 'reflective vest shrugging innocently beside it, red and blue lights glowing from the street, news-photo look, invented fictional people only, no logos, no readable text on any sign'},
{'date': '2026-11-29',
 'place': 'Ocala',
 'county': 'Marion',
 'emoji': '💊',
 'headline': "Someone else's $1,652 in prescriptions land on his doorstep. Police say his idea of lost-and-found was the trash can.",
 'blurb': "Police say a woman's prescriptions were delivered to an Ocala man's home on Nov. 6, and he texted her to pick them up that day or they would be thrown away. Two days later he said they "
          'had been tossed; an officer checked the trash and found nothing. He posted a $500 bond.',
 'charge': 'Grand theft (third-degree felony)',
 'source_name': 'Ocala-News.com (via Wisevoter)',
 'source_url': 'https://wisevoter.com/world/us/fl/ocala/2026/11/29/ocala-man-charged-discarding-prescription-medications',
 'image_prompt': 'Photorealistic, over-the-top Florida front-porch scene in harsh afternoon sun: a fictional man in a tank top dramatically dropping a pharmacy delivery bag into a green curbside '
                 'trash bin like it is a basketball dunk, a phone in his other hand glowing with a text bubble with no readable text, a ticking alarm clock perched on the porch railing, palm tree '
                 'and stucco house behind, doorbell-camera look with slight fisheye, invented fictional people only, no logos, no readable text'},
{'date': '2026-11-30',
 'place': 'Sarasota',
 'county': 'Sarasota',
 'emoji': '🚗',
 'headline': 'Former high school coach accused of driving 160 Lyft rides in rental cars billed to the school district.',
 'blurb': "Sarasota police say the former Booker High football coach and athletic director billed more than $16,000 in rentals to the district's account, and that Lyft deposits hit his bank account "
          'on matching dates. He turned himself in and bonded out the next day.',
 'charge': 'Scheming to defraud under $20,000',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/booker-high-football-coach-arrested-billing-16k-rental-cars-sarasota-school-district',
 'story': 'booker-high-coach-lyft-rides-school-rental-cars-sarasota-arrest'},
{'date': '2026-11-29',
 'place': 'St. Petersburg',
 'county': 'Pinellas',
 'emoji': '🏎️',
 'headline': "Deputies clock a 2005 Corvette at 122 mph on Gandy Boulevard. The driver's explanation: he just likes cars.",
 'blurb': 'Pinellas deputies say the 18-year-old was doing 122 mph in a 55 zone shortly after midnight, admitted speeding and told them he "just likes cars."',
 'charge': 'Dangerous excessive speeding over 100 mph (super speeder law)',
 'source_name': 'WTSP 10 Tampa Bay',
 'source_url': 'https://www.wtsp.com/article/news/local/pinellascounty/i-just-like-cars-st-pete-man-arrested-deputies-clock-corvette-122-mph/67-4a52aa86-2fdc-40fc-93fe-592991851d22',
 'image_prompt': 'Photorealistic, over-the-top late-night Florida causeway scene on a long bridge-like boulevard over dark bay water: a gleaming red early-2000s sports car streaking past in a '
                 'dramatic motion blur with light trails, a fictional deputy in a parked green-and-white cruiser in the foreground holding a radar gun with an astonished expression, palm trees and '
                 'city lights reflected on the water, cinematic long-exposure news-photo look, invented fictional people only, no logos, no readable text, no badges'},
{'date': '2026-12-01',
 'place': 'Tampa',
 'county': 'Hillsborough',
 'emoji': '🏈',
 'headline': 'A Hall of Famer asks for public records, gets told to wait, and deputies say it ends with a shoved sergeant.',
 'blurb': "The Hillsborough County Sheriff's Office says the former Buccaneers star became combative at the HCSO Records Unit in Ybor City when told his request had to be processed first. After "
          'about an hour of de-escalation, deputies say he pushed a sergeant while being escorted out.',
 'charge': 'Battery on a law enforcement officer, resisting an officer with violence, trespass in an occupied structure',
 'source_name': "Hillsborough County Sheriff's Office",
 'source_url': 'https://www.teamhcso.com/News/PressRelease/dfa2fd50-98fd-4b05-a803-802d93184421/26-208',
 'story': 'warren-sapp-arrested-hillsborough-records-request-pushed-sergeant'},
{'date': '2026-11-27',
 'place': 'New Port Richey',
 'county': 'Pasco',
 'emoji': '🛒',
 'headline': 'Man allegedly flashes his brights at the Black Friday line outside Five Below, then drives onto the sidewalk.',
 'blurb': 'Deputies say the 37-year-old shouted profanities at people camped out to be among the first 12 customers, then drove over the curb and into the bushes when a fourth person walked up. All '
          'four told deputies they feared he would run them over.',
 'charge': 'Aggravated assault (multiple counts)',
 'source_name': 'WFLA',
 'source_url': 'https://www.wfla.com/news/pasco-county/new-port-richey-man-threatened-to-run-over-black-friday-shoppers-deputies-say/',
 'story': 'new-port-richey-man-five-below-black-friday-line-drove-onto-sidewalk'},
{'date': '2026-12-01',
 'place': 'St. Petersburg',
 'county': 'Pinellas',
 'emoji': '🥋',
 'headline': 'Driver mad about slow driving allegedly follows two martial arts instructors into a 7-Eleven. Bad pick.',
 'blurb': 'St. Petersburg police say a man angry that the instructors were driving too slowly followed them into a 7-Eleven near 30th Avenue North and 16th Street North and reached for a gun. One '
          'instructor restrained him while the other secured the weapon; nobody was hurt.',
 'charge': 'Assault with a deadly weapon',
 'source_name': 'FOX 13 Tampa Bay',
 'source_url': 'https://www.fox13news.com/news/mma-instructors-disarm-man-inside-st-pete-gas-station',
 'image_prompt': 'Photorealistic, over-the-top scene inside a brightly lit Florida convenience store at lunchtime, slushie machines and snack aisles in the background with unreadable signs, a '
                 'fictional fit martial arts instructor in a gym t-shirt calmly pinning a fictional angry man to the tile floor in a textbook hold while a second fictional instructor stands nearby '
                 "holding something away safely at arm's length, a fictional cashier ducking behind the counter with wide eyes, packets of chips scattered across the floor, security-camera still "
                 'look with slight fisheye, invented fictional people only, no logos, no readable text, no visible gun barrel pointed at anyone'},
{'date': '2026-11-20',
 'place': 'Hialeah',
 'county': 'Miami-Dade',
 'emoji': '🐐',
 'headline': 'Police say a woman hot-glued cash to a goat and turned it loose in Hialeah traffic.',
 'blurb': 'Hialeah police say the 34-year-old glued money to a young goat, tied a rope around its neck and released it near Westland Mall; witnesses said she called it a "cursed goat" on Instagram. '
          'The goat was hit and killed.',
 'charge': 'Aggravated animal cruelty resulting in death (felony)',
 'source_name': 'NBC 6 South Florida',
 'source_url': 'https://www.nbcmiami.com/news/local/hialeah-arrest-death-goat-viral-video/3891080/',
 'story': 'hialeah-woman-accused-hot-gluing-cash-to-goat-traffic'},
{'date': '2026-11-13',
 'place': 'Ocala',
 'county': 'Marion',
 'emoji': '🧻',
 'headline': 'Diner tab: $20.29. Offered payment: credit card numbers handwritten on a napkin.',
 'blurb': 'Ocala police say a 61-year-old man ate at a downtown diner, said he could not pay, and handed over a napkin with numbers he called his card information. Police say he admitted the napkin '
          'method had failed several times before, including in Sebastian.',
 'charge': 'Defrauding an innkeeper under $300 (misdemeanor)',
 'source_name': 'Ocala-News.com',
 'source_url': 'https://www.ocala-news.com/2026/11/29/homeless-man-accused-of-trying-to-pay-ocala-diner-tab-with-card-numbers-on-napkin/',
 'image_prompt': 'Photorealistic, over-the-top close-up inside a sunny small-town Florida diner: a crumpled white paper napkin on a Formica counter covered in shaky handwritten numbers, held up '
                 "hopefully by a fictional older man's weathered hand, a fictional waitress in the background holding a receipt and an unimpressed expression, an empty plate with toast crumbs and a "
                 'coffee mug, warm morning light through the blinds, news-photo look, invented fictional people only, no logos, no readable text'},
    {'date': '2026-11-27',
     'place': 'Stuart',
     'county': 'Martin',
     'emoji': '🃏',
     'headline': 'UPS worker allegedly pockets $46,000 in Pokémon cards, sells some to the dealer the buyer was already calling.',
     'blurb': 'Martin County deputies say the 40-year-old took all 52 packs after a labeling error left the shipment at a Stuart UPS facility. The dealer unknowingly offered some to the collector, and '
              "the rest turned up at the employee's home.",
     'charge': 'Grand theft (felony); dealing in stolen property',
     'source_name': 'TCPalm (via Yahoo News)',
     'source_url': 'https://yahoo.com/news/articles/florida-man-accused-pokemon-card-182532831.html',
     'story': 'stuart-ups-worker-accused-stealing-46000-pokemon-cards'},
    {'date': '2026-11-30',
     'place': 'Polk County',
     'county': 'Polk',
     'emoji': '🩳',
     'headline': 'Golf cart thief in plaid pajamas gets spooked by porch lights, swipes an ATV instead, then hides in the water.',
     'blurb': "Polk deputies say neighbors flipped on their lights around 12:30 a.m. and scared off a 21-year-old trying to take a golf cart. The sheriff's helicopter spotted him on a stolen ATV, and he "
              'ditched it to hide in water. Sheriff Grady Judd: "Now he\'s got soggy pajamas."',
     'charge': 'Charges not detailed in initial reports',
     'source_name': 'Tampa Free Press',
     'source_url': 'https://www.tampafp.com/plaid-pajamas-a-stolen-atv-and-a-dip-in-the-water-polk-county-sheriff-details-late-night-chase/',
     'image_prompt': 'Photorealistic, over-the-top midnight scene at a Florida mobile home community pond: a fictional young man in soaking-wet red plaid pajamas crouched up to his chest in dark water '
                     "among lily pads, trying very hard to look like a log, an abandoned four-wheeler parked crookedly on the grass bank, a sheriff's helicopter spotlight blasting down on him from "
                     'above, porch lights glowing in the background, news-photo look, invented fictional people only, no logos, no readable text'},
    {'date': '2026-11-27',
     'place': 'North Fort Myers',
     'county': 'Lee',
     'emoji': '🚁',
     'headline': "Man allegedly aims a green laser at the sheriff's helicopter, forgetting helicopters can follow you.",
     'blurb': 'Lee County deputies say Aviation Unit pilots watched a 34-year-old point a green laser at their aircraft, kept him in sight until ground units arrived, and found the laser in the grass '
              'nearby. Deputies say he resisted.',
     'charge': 'Pointing a laser light at a driver or pilot; obstruction without violence',
     'source_name': 'WBBH Gulf Coast News',
     'source_url': 'https://www.gulfcoastnewsnow.com/article/lee-county-man-arrested-laser-at-helicopter/74567379',
     'image_prompt': "Photorealistic, over-the-top night scene in a North Fort Myers neighborhood: a bright green laser beam slicing up through the humid sky toward a sheriff's helicopter whose powerful "
                     "spotlight is aimed straight back down at a fictional startled man in shorts and flip-flops standing in a grassy yard, palm silhouettes, deputies' flashlights approaching, cinematic "
                     'action-movie lighting, news-photo look, invented fictional people only, no logos, no readable text'},
    {'date': '2026-11-26',
     'place': 'Palm Harbor',
     'county': 'Pinellas',
     'emoji': '🦆',
     'headline': 'Homeowner allegedly fires a shotgun toward Lake Tarpon duck hunters to show them how annoying gunshots are.',
     'blurb': 'Pinellas deputies say the 57-year-old fired one round from his seawall on Thanksgiving; the three hunters say it landed about 20 yards away. He told deputies he shot into the water and '
              "wasn't aiming at them.",
     'charge': 'Aggravated assault with a deadly weapon',
     'source_name': 'WFLA',
     'source_url': 'https://www.wfla.com/news/pinellas-county/lake-tarpon-homeowner-fires-shot-at-duck-hunters-to-let-them-know-how-annoying-the-noise-is-pcso/',
     'story': 'palm-harbor-homeowner-fires-shotgun-near-lake-tarpon-duck-hunters'},
    {'date': '2026-11-30',
     'place': 'Bushnell',
     'county': 'Sumter',
     'emoji': '👕',
     'headline': 'Car theft suspect gives deputies the slip, dyes his hair, then hides under a pile of laundry.',
     'blurb': 'Sumter County deputies say the man ran from a trespassing call on Sunday and escaped a drone and K-9 search. When detectives learned he had come back to the same Bushnell home on Monday, '
              'they found him under a pile of clothes, with a new hair color, WFTV reported.',
     'charge': 'Grand theft auto; two counts of resisting arrest without violence',
     'source_name': 'WFTV (via Yahoo News)',
     'source_url': 'https://www.yahoo.com/news/articles/sumter-county-deputies-arrest-grand-171935775.html',
     'image_prompt': 'Photorealistic, over-the-top scene in a cluttered small-town Florida bedroom: a towering, messy mountain of laundry with one sneaker and a tuft of freshly dyed bright hair poking '
                     "out of the top, two fictional sheriff's detectives standing over it with flashlights and deadpan expressions, a K-9 dog sniffing at the pile, afternoon light through blinds, "
                     'news-photo look, invented fictional people only, no logos, no readable text'},
    {'date': '2026-11-27',
     'place': 'Palm Coast',
     'county': 'Flagler',
     'emoji': '💍',
     'headline': 'Man caught leaving a Palm Coast home with its jewelry on Black Friday says he was just "curious."',
     'blurb': 'Flagler County deputies say the homeowner watched a stranger inside on security cameras. Deputies say the 44-year-old North Carolina man told them he used a card to open the garage door '
              'and was carrying jewelry from the house, plus a THC vape with no medical card.',
     'charge': 'Burglary; grand theft; possession of a controlled substance without a prescription',
     'source_name': "Flagler County Sheriff's Office",
     'source_url': 'https://flaglersheriff.com/news/holiday-weekend-roundup-november-26-29',
     'image_prompt': 'Photorealistic, over-the-top Black Friday scene in a tidy Palm Coast, Florida driveway: a fictional man in a polo shirt frozen mid-step with jewelry dangling from his fists and a '
                     "look of innocent curiosity, the garage door half open behind him, two fictional sheriff's deputies stepping out of a patrol SUV, a doorbell camera glowing on the wall, palm trees "
                     'and bright sun, news-photo look, invented fictional people only, no logos, no readable text'},
    {'date': '2026-11-29',
     'place': 'Cocoa Beach',
     'county': 'Brevard',
     'emoji': '🚔',
     'headline': "Melbourne Beach's police chief allegedly flees a Cocoa Beach traffic stop and parks it in a construction site.",
     'blurb': "Cocoa Beach police say the 51-year-old chief was speeding on South Orlando Avenue, didn't stop for lights and siren, then crashed at a construction site on South Atlantic Avenue. Police "
              'say he refused sobriety exercises and a chemical test.',
     'charge': 'Fleeing and eluding (felony), DUI, DUI with property damage, refusal to submit to testing',
     'source_name': 'News 6 WKMG',
     'source_url': 'https://www.clickorlando.com/news/local/2026/11/29/melbourne-police-chief-arrested-on-dui-related-charges-sheriffs-office-says/',
     'story': 'melbourne-beach-police-chief-dui-fleeing-cocoa-beach-construction-site'},
    {'date': '2026-11-26',
     'place': 'Hurlburt Field',
     'county': 'Okaloosa',
     'emoji': '🚧',
     'headline': "Woman drives through the Hurlburt Field main gate on Thanksgiving and says her car has explosives. It didn't.",
     'blurb': 'Okaloosa County deputies say the 38-year-old went through the gate, stopped just past it, refused to get out and claimed there were explosives inside; her 10-year-old son was in the car. '
              'Bomb teams found no explosives, WEAR reported, and the child went into protective custody.',
     'charge': 'False report of planting a bomb; child abuse',
     'source_name': 'WEAR ABC 3',
     'source_url': 'https://weartv.com/news/local/deputies-woman-arrested-after-breaching-hurlburt-field-gate-claiming-explosives',
     'image_prompt': 'Photorealistic, over-the-top scene at a military base main gate under a hot Florida sky: a plain silver minivan stopped awkwardly in a turnaround lane just past the gate arm, '
                     "surrounded at a safe distance by sheriff's SUVs with flashing lights, a bomb squad robot rolling toward it on tank treads, fictional security officers in plain tactical gear "
                     'watching from behind barriers, palm trees and pine scrub, heat shimmer, news-photo look, invented fictional people only, no insignia, no logos, no readable text'},
    {'date': '2026-11-26',
     'place': 'Bonita Springs',
     'county': 'Lee',
     'emoji': '💡',
     'headline': "Bonita Springs' mayor allegedly meets a light pole at 12:30 a.m. on Thanksgiving.",
     'blurb': "Lee County deputies say the mayor's vehicle left Old 41 Road at Wilson Street and hit a light pole; nobody was hurt. Per the arrest report cited by Gulf Coast News, he couldn't finish "
              "field sobriety tests and didn't blow long enough for a valid breath sample.",
     'charge': 'DUI (refusal to submit to testing); DUI with property damage',
     'source_name': 'Gulf Coast News (WBBH)',
     'source_url': 'https://www.gulfcoastnewsnow.com/article/bonita-springs-mayor-mike-gibson-dui-arrest/74550270',
     'image_prompt': 'Photorealistic, over-the-top late-night scene on a quiet Southwest Florida road: a light pole leaning at a crazy angle with its lamp still glowing, the front bumper of a plain dark '
                     "SUV pressed against its base, a sheriff's patrol car with flashing blue lights parked behind, a fictional deputy holding a small handheld breath-test device, palm trees and a "
                     'small-town street sign with no readable text, cinematic night lighting, invented fictional people only, no logos, no readable text'},
    {'date': '2026-11-10',
     'place': 'Davenport',
     'county': 'Polk',
     'emoji': '🌳',
     'headline': "Wanted man found hiding in the woods tells deputies his name is 'Jeremy.' It is not Jeremy.",
     'blurb': 'Polk County deputies say a tipster sent them to the woods behind a U.S. 27 hotel, where the 40-year-old, wanted for failure to appear, gave a fake name. Deputies say he later admitted he '
              'made it up because he knew about the warrant.',
     'charge': 'Failure to appear warrant; giving a false name to law enforcement',
     'source_name': 'Tampa Free Press',
     'source_url': 'https://www.tampafp.com/davenport-man-wanted-on-warrant-nabbed-in-woods-while-giving-fake-name/',
     'image_prompt': 'Photorealistic, over-the-top scene in a scrubby Central Florida pine woods behind a highway hotel: a fictional man in a wrinkled T-shirt peeking out from behind a skinny pine tree '
                     "far too narrow to hide him, two fictional sheriff's deputies standing right in front of him with deadpan expressions and a notepad, a palmetto thicket, the back of a plain hotel "
                     'building visible through the trees, afternoon light, news-photo look, invented fictional people only, no logos, no readable text'},
    {
        "date": '2026-11-23',
        "place": 'Orlando',
        "county": 'Orange',
        "emoji": '🐾',
        "headline": 'Bomb threat against an Orlando furry convention traced back to the guy deputies say meowed at them last year.',
        "blurb": "Orange County deputies say a 28-year-old Colorado man posted a threat on X against the Hyatt Regency Orlando, home of the Megaplex convention. Detectives say photos from a 2025 incident at the con and the account's phone number led them to him; he was extradited and booked Nov. 23.",
        "charge": 'Transmitting an electronic threat to conduct an act of terrorism',
        "source_name": 'News 6 WKMG',
        "source_url": 'https://www.clickorlando.com/news/local/2026/11/24/furry-fury-colorado-man-blamed-for-bomb-threat-at-orlando-furry-convention/',
        "story": 'colorado-man-extradited-bomb-threat-orlando-furry-convention-megaplex',
    },
    {
        "date": '2026-11-23',
        "place": 'Bradenton',
        "county": 'Manatee',
        "emoji": '🧰',
        "headline": 'Man admits $149,000 in Home Depot refunds for products he never sent back.',
        "blurb": 'Federal prosecutors say the 41-year-old claimed items were damaged, wrong or never delivered, kept them, and sometimes returned unrelated cheap stuff instead. He pleaded guilty and agreed to forfeit $149,473.50.',
        "charge": 'Wire fraud (guilty plea)',
        "source_name": "U.S. Attorney's Office, Middle District of Florida",
        "source_url": 'https://www.justice.gov/usao-mdfl/pr/bradenton-man-pleads-guilty-defrauding-home-depot-refund-fraud-scheme',
        "story": 'bradenton-man-home-depot-refund-scheme-149000-guilty-plea',
    },
    {
        "date": '2026-11-27',
        "place": 'Arcadia',
        "county": 'DeSoto',
        "emoji": '🚔',
        "headline": "Deputy's 2 a.m. drive ends in a barbed-wire fence. FHP charges him with DUI.",
        "blurb": "Troopers say the 22-year-old DeSoto County deputy's Toyota left NE Washington Street and hit the fence; nobody was hurt. The sheriff's office says his appointment as a deputy has been withdrawn.",
        "charge": 'DUI with a 0.15+ BAC and a minor in the vehicle; DUI with property damage',
        "source_name": 'WINK News',
        "source_url": 'https://www.winknews.com/news/desoto/desoto-county-deputy-arrested-loses-job-for-dui-after-crash-this-morning/article_74e82f40-5075-482d-9138-4612dd5b2665.html',
        "image_prompt": "Photorealistic, over-the-top pre-dawn rural Florida scene: a silver sedan nosed into a sagging barbed-wire cattle fence at the edge of a dark pasture, fence posts leaning, strands of wire draped over the hood like tinsel, a few startled cows staring from the field under a big full moon, Florida Highway Patrol cruiser lights flashing blue across the grass, Spanish moss in the oak trees, cinematic news-photo look, invented fictional scene, nobody's face visible, no logos, no badges, no readable text",
    },
    {
        "date": '2026-11-19',
        "place": 'Brooksville',
        "county": 'Hernando',
        "emoji": '🎈',
        "headline": 'Jail call reveals the plan: drugs in a balloon, inside another balloon, left for an inmate work crew.',
        "blurb": 'Hernando deputies say recorded jail calls tipped them off, and detectives waiting at the drop site intercepted a 20-year-old man holding an orange balloon with about 0.4 grams of torn Suboxone strips inside a second balloon. The 20-year-old inmate was charged the next day.',
        "charge": 'Conspiracy to introduce contraband into a county detention facility (both); drug possession and paraphernalia (accomplice)',
        "source_name": 'WFLA News Channel 8',
        "source_url": 'https://www.wfla.com/news/local-news/hernando-county/inmate-plots-to-smuggle-balloon-concealed-drugs-into-hernando-county-jail-accomplice-arrested/',
        "image_prompt": 'Photorealistic, over-the-top scene at a weedy roadside drop spot near a Florida county jail on a bright afternoon: a single shiny orange party balloon tucked absurdly under a palm frond in the tall grass, glowing like a treasure, with two plainclothes detectives crouching behind a hedge in the foreground watching it through binoculars, an inmate work-crew van parked far in the background, puffy clouds, cinematic news-photo look, invented fictional people only, faces not clearly visible, no logos, no readable text',
    },
    {
        "date": '2026-11-17',
        "place": 'St. Pete Beach',
        "county": 'Pinellas',
        "emoji": '📫',
        "headline": 'Driver flattens a mailbox, then drives right into the deputy who parked in his way outside the Don CeSar.',
        "blurb": 'Pinellas deputies say the 45-year-old nearly hit two vehicles before they found him on the wrong side of the road and a deputy stopped a cruiser in his path. Deputies say he appeared heavily intoxicated, refused sobriety exercises and has two prior DUI arrests.',
        "charge": 'DUI, refusal to submit to testing (prior refusal), leaving the scene of a crash with property damage',
        "source_name": 'WFLA News Channel 8',
        "source_url": 'https://www.wfla.com/news/pinellas-county/dui-driver-nearly-hits-2-vehicles-runs-over-mailbox-in-st-pete-beach-deputies/',
        "image_prompt": "Photorealistic, over-the-top evening scene on a beachfront road in St. Pete Beach: a grand pink castle-like resort hotel glowing in the background at dusk, a flattened curbside mailbox lying in the street with letters fluttering in the air, a sedan stopped nose-to-nose against a sheriff's cruiser parked sideways across the lane with lights flashing, palm trees swaying, a fictional deputy standing calmly beside the cruiser, cinematic news-photo look, invented fictional people only, driver not visible, no logos, no readable text",
    },
    {
        "date": "2026-11-26",
        "place": "Tampa",
        "county": "Hillsborough",
        "emoji": "🎨",
        "headline": "Challenger plows through a work zone, splashes a pallet of paint across SR 400, parks on a concrete slab.",
        "blurb": "FHP says the 31-year-old Melbourne driver hit barrels, a sign, paint and equipment on Thanksgiving night before ending up on top of the slab. Troopers put his BAC at 0.181, and crews cleaned paint until about 3 a.m.",
        "charge": "DUI with property damage, refusal to submit to testing",
        "source_name": "FOX 13 Tampa Bay",
        "source_url": "https://www.fox13news.com/news/florida-man-accused-dui-crash-paint-tampa-construction-zone-fhp",
        "story": "tampa-dui-driver-paint-pallet-challenger-on-concrete-slab",
    },
    {
        "date": "2026-11-23",
        "place": "Winter Haven",
        "county": "Polk",
        "emoji": "🛻",
        "headline": "Owner jumps into the bed of his own F-150 as it's stolen, rides it to Lakeland waving for help.",
        "blurb": "Polk deputies say a 26-year-old woman locked herself in the truck outside a body shop and drove off with him in back, then crashed into a ditch when a deputy lit her up. He got stitches; Sheriff Grady Judd says she admitted trying to fling him out, and she allegedly told deputies she was a deaf 15-year-old.",
        "charge": "Attempted murder, kidnapping, carjacking, fleeing to elude, meth possession, false ID and more",
        "source_name": "FOX 13 Tampa Bay",
        "source_url": "https://www.fox13news.com/news/woman-accused-trying-fling-truck-owner-his-death-during-polk-county-carjacking",
        "image_prompt": "Photorealistic, over-the-top daytime scene on a Central Florida highway lined with orange groves and palm trees: a white full-size pickup truck speeding along, a wide-eyed fictional man in a work shirt crouched in the truck bed gripping the side rail with one hand and waving frantically at traffic with the other, his hair blown straight back, a startled fictional woman in a passing car pointing and holding a phone to her ear, a sheriff's patrol car with flashing lights appearing in the distance, motion blur and harsh Florida sun, news-photo look, invented fictional people only, driver not clearly visible, no logos, no readable text",
    },
    {
        "date": "2026-11-27",
        "place": "Polk County",
        "county": "Polk",
        "emoji": "🍷",
        "headline": "Man arrives at jail booking with a corkscrew in his colon. He says it's been there a year.",
        "blurb": "Sheriff Grady Judd said in a Friday video that the man told deputies he was not in pain. A hospital laxative didn't work, and he was moved to the jail's medical dorm with the corkscrew still inside, WFLA reported.",
        "charge": "Original charges not released",
        "source_name": "WFLA",
        "source_url": "https://www.wfla.com/news/polk-county/all-screwed-up-polk-county-detainee-arrives-with-corkscrew-inside-colon/",
        "story": "polk-county-detainee-corkscrew-inside-colon",
    },
    {
        "date": "2026-11-25",
        "place": "Gainesville",
        "county": "Alachua",
        "emoji": "🍬",
        "headline": "Two candy runs, $776 in sweets, $100,000 bail.",
        "blurb": "Gainesville police say the 56-year-old emptied candy boxes into a bag at a Circle K two days in a row. The manager spotted him the next day at a Wawa.",
        "charge": "Grand theft",
        "source_name": "Alachua Chronicle",
        "source_url": "https://alachuachronicle.com/gainesville-man-with-51-convictions-arrested-for-stealing-over-770-of-candy-from-convenience-store/",
        "story": "gainesville-man-776-candy-theft-100000-bail",
    },
    {
        "date": "2026-11-21",
        "place": "DeLand",
        "county": "Volusia",
        "emoji": "🎮",
        "headline": "Mom takes the Xbox. Deputies say the teen answered with a chainsaw.",
        "blurb": "Volusia deputies say the 16-year-old revved a chainsaw in his mother's face while she recorded on her phone. No one was hurt.",
        "charge": "Aggravated assault with a deadly weapon",
        "source_name": "News 6 WKMG",
        "source_url": "https://www.clickorlando.com/news/local/2026/11/23/deland-teen-accused-of-revving-chainsaw-in-mothers-face-during-argument-over-xbox-hidden-cosmetics/",
        "story": "deland-teen-revs-chainsaw-at-mom-over-xbox",
    },
    {
        "date": "2026-11-17",
        "place": "Bartow",
        "county": "Polk",
        "emoji": "⚡",
        "headline": "Felon allegedly runs from a loose-tag traffic stop, takes a Taser to the groin, keeps running.",
        "blurb": "Polk County deputies say the 21-year-old fled into the woods after a 'look over there' move, got back up after the Taser hit and was caught with two guns in the car, one reported stolen. Sheriff Grady Judd says he had posted a gun photo online.",
        "charge": "Possession of a firearm by a convicted felon (2 counts), grand theft of a firearm, battery on a law enforcement officer, resisting with violence and more",
        "source_name": "FOX 13 Tampa Bay",
        "source_url": "https://www.fox13news.com/news/bartow-felon-tased-fleeing-traffic-stop",
        "story": "bartow-felon-taser-flees-traffic-stop-posted-gun-photo",
    },
    {
        "date": "2026-11-24",
        "place": "Port St. Lucie",
        "county": "St. Lucie",
        "emoji": "🤖",
        "headline": "Man who used an AI clone of a streamer's voice to land $260,000 in crypto gets 47 months.",
        "blurb": "Federal prosecutors say the 36-year-old posed as Kick streamer N3on, signed deals in his name and sent meme coin organizers a fake AI voice recording as proof. He pleaded guilty.",
        "charge": "Money laundering, aggravated identity theft (sentenced to 47 months)",
        "source_name": "Decrypt",
        "source_url": "https://decrypt.co/383941/florida-man-jailed-for-using-ai-to-pose-as-streamer-n3on-in-260k-crypto-scam",
        "story": "port-st-lucie-man-ai-voice-clone-streamer-n3on-crypto-scam-sentenced",
    },
    {
        "date": "2026-11-25",
        "place": "Brooksville",
        "county": "Hernando",
        "emoji": "📻",
        "image_prompt": "Photorealistic, over-the-top early-morning scene outside a small-town Florida radio station building with a tall broadcast antenna and palm trees: a frustrated fictional man in a rumpled hoodie mid-kick against a locked glass front door, a giant comically clear muddy shoe print already stamped on the glass, two startled fictional employees in headphones peeking out from behind a mixing board inside, dawn light and long shadows, cinematic movie-still look, invented fictional people only, no logos, no readable text",
        "headline": "Man allegedly tries to kick his way into a Brooksville radio station. His shoe print signed the door.",
        "blurb": "The Hernando County Sheriff's Office says employees at WWJB heard loud kicks and someone working the front-door handle around 6 a.m. Deputies found a shoe impression on the door, then found a 40-year-old man nearby whose tread matched, the sheriff's office said.",
        "charge": "Attempted burglary",
        "source_name": "Tampa Bay Beacons",
        "source_url": "https://www.tampabaybeacons.com/2026/11/27/man-arrested-after-attempted-break-in-at-brooksville-radio-station/",
    },
    {
        "date": "2026-11-20",
        "place": "Sumter County",
        "county": "Sumter",
        "emoji": "🦌",
        "headline": "FWC says a content creator poached an 8-point buck, then posted the video.",
        "blurb": "FWC says a 41-year-old Plant City man harvested the buck while trespassing on private land in Sumter County, then reported it as a legal public-land harvest. Officers say his own online video helped them check his story.",
        "charge": "Armed trespass, providing false information",
        "source_name": "Florida Fish and Wildlife Conservation Commission",
        "source_url": "https://myfwc.com/news/all-news/poaching-arrest-1126/",
        "story": "plant-city-content-creator-poached-buck-posted-video",
    },
    {
        "date": "2026-11-20",
        "place": "Tampa",
        "county": "Hillsborough",
        "emoji": "🔑",
        "headline": "Police say a man got a $150,000 G-Wagon from a hotel valet by acting like it was his.",
        "blurb": "Tampa police say a 27-year-old man drove off from the Marriott Waterside valet in a 2021 Mercedes G63 without the owner's ticket. Officers tracked the SUV by GPS and arrested him on Platt Street about 30 minutes after the call.",
        "charge": "Grand theft of a motor vehicle, driving with a suspended license, assault on an officer, resisting an officer",
        "source_name": "FOX 13 Tampa Bay",
        "source_url": "https://www.fox13news.com/news/tampa-hotel-valet-theft-man-accused-stealing-150000-mercedes-g-wagon",
        "story": "tampa-valet-hands-150000-g-wagon-to-wrong-man",
    },
    {
        "date": "2026-11-25",
        "place": "Bradenton",
        "county": "Manatee",
        "emoji": "🍻",
        "image_prompt": "Photorealistic, over-the-top night scene on a downtown Florida street lined with palm trees and string lights: a state trooper cruiser with flashing blue and red lights stopped nose-to-nose with a small sedan pointed the wrong way down a one-way street, the open passenger door revealing a comical avalanche of empty, unlabeled aluminum cans spilling onto the pavement, a trooper with a flashlight staring at the pile, cinematic dashcam-meets-movie-still look, the driver not visible, invented fictional people only, no logos, no brand labels, no readable text",
        "headline": "Wrong-way driver stopped in downtown Bradenton with a .258 BAC and 38 cans along for the ride.",
        "blurb": "Florida Highway Patrol troopers stopped an alleged wrong-way driver in downtown Bradenton during a Thanksgiving Eve enforcement operation. FHP says the driver's blood alcohol level was .258, roughly three times the legal limit, and troopers counted 38 cans in the vehicle.",
        "charge": "Stopped for wrong-way driving while impaired, per FHP",
        "source_name": "WWSB ABC7",
        "source_url": "https://www.mysuncoast.com/2026/11/26/alleged-wrong-way-driver-stopped-during-fhp-enforcement-operation/",
    },
    {
        "date": "2026-11-25",
        "place": "Palm Beach County",
        "county": "Palm Beach",
        "emoji": "⛳",
        "image_prompt": "Photorealistic, over-the-top scene in a bright Florida golf shop: a sneaky fictional man in a visor and windbreaker crouched behind a rack of golf clubs, using a small hand tool to pop the heads off drivers and stuff them into his jacket pockets, a pile of headless club shafts at his feet, palm trees and a sunny fairway visible through the store window, cinematic security-cam-meets-movie-still look, invented fictional people only, no logos, no brand names, no readable text",
        "headline": "Deputies say a golf club thief went for the heads: $23,000 worth, across five counties.",
        "blurb": "The Palm Beach County Sheriff's Office says a 56-year-old man stole more than $23,000 in golf clubs across five Florida counties, allegedly using a tool to remove the club heads and hide them. PBSO lists 12 thefts and 49 items.",
        "charge": "Theft charges (12 thefts cited by PBSO)",
        "source_name": "CBS12 News",
        "source_url": "https://cbs12.com/news/local/man-accused-of-stealing-23000-in-golf-gear-across-five-florida-counties-pbso-says-florida-news-local-news-florida-crime",
    },
    {
        "date": "2026-11-25",
        "place": "Tampa",
        "county": "Hillsborough",
        "emoji": "🍺",
        "image_prompt": "Photorealistic, over-the-top late-night traffic stop on a Tampa street: police lights washing a parked sedan in red and blue, the open back door revealing an absurd mountain of assorted cans and bottles spilling across the seat and floor, a uniformed officer with a flashlight staring at the pile in disbelief, palm trees and humid night haze, cinematic body-cam-meets-movie-still look, the driver not visible, invented fictional people only, no logos, no brand labels, no readable text",
        "headline": "Tampa police count 18 alcoholic drinks in one car. The driver allegedly blew three times the limit.",
        "blurb": "Tampa police say body camera video captured the early Wednesday arrest of a man they say was driving under the influence with 18 alcoholic drinks in his car. Police say he was at three times the legal limit.",
        "charge": "DUI",
        "source_name": "WFLA",
        "source_url": "https://www.wfla.com/news/hillsborough-county/tampa-police-find-18-alcoholic-drinks-in-car-driver-at-3x-the-legal-limit/",
    },
    {
        "date": "2026-11-24",
        "place": "Charlotte County",
        "county": "Charlotte",
        "emoji": "🚨",
        "image_prompt": "Photorealistic, over-the-top night scene on a Florida interstate: a pickup truck weaving across lanes at high speed with motion blur, a highway patrol cruiser with flashing lights closing in behind, palm trees and green highway signs with no readable text, rain-slick asphalt reflecting the lights, cinematic dashcam look, no people visible, no logos, no readable text",
        "headline": "Pickup clocked weaving down I-75 at nearly 100 mph after 1 a.m.",
        "blurb": "Florida Highway Patrol troopers say a 38-year-old Punta Gorda man was weaving across southbound I-75 at speeds near 100 mph. They say they found fentanyl, a scale and needles in the truck. FHP asks drivers to report reckless or impaired drivers by calling *FHP (*347) or 911.",
        "charge": "DUI, drug possession, paraphernalia",
        "source_name": "WWSB ABC7",
        "source_url": "https://www.mysuncoast.com/2026/11/25/punta-gorda-man-faces-dui-drug-charges-after-i-75-traffic-stop/",
    },
    {
        "date": "2026-11-21",
        "place": "Punta Gorda",
        "county": "Charlotte",
        "emoji": "📦",
        "image_prompt": "Photorealistic, over-the-top scene in a sunny Florida waterfront tiki bar parking lot: a fictional man in a polo shirt eagerly accepting a small brown package from a fictional older man, while in the background several plainclothes police officers pop up from behind palm trees and parked cars, one woman in sunglasses on her phone fleeing across the lot, thatched tiki roofs, bright midday light, cinematic movie-still look, invented fictional people only, no logos, no readable text",
        "headline": "Alleged scam courier picks up a package of gold. It was a decoy. So was the whole afternoon.",
        "blurb": "Police say callers posing as a credit union drained more than $635,000 from a Punta Gorda man over 65, then sent a Davenport man to collect another gold handoff at a tiki bar parking lot. Detectives swapped in a decoy package and arrested him on the spot. A woman watching from the lot ran and was detained.",
        "charge": "Scheme to defraud ($50,000 or more)",
        "source_name": "WWSB ABC7",
        "source_url": "https://www.mysuncoast.com/2026/11/23/davenport-man-arrested-after-picking-up-decoy-package-punta-gorda/",
    },
    {
        "date": "2026-10-17",
        "place": "Lakeland",
        "county": "Polk",
        "emoji": "👻",
        "headline": "Grandma allegedly swipes a $15 inflatable ghost because the grandkids asked.",
        "blurb": "Deputies say a 53-year-old woman unplugged a porch ghost while driving her three grandchildren around to see Halloween decorations. She returned it and bonded out.",
        "charge": "Burglary, petit theft, criminal mischief, contributing to delinquency of a child",
        "source_name": "WKRC Local 12",
        "source_url": "https://local12.com/news/nation-world/woman-charged-stealing-halloween-decoration-told-deputies-grandkids-asked-for-it-tonya-mannion-lakeland-polk-county-florida-sheriff-grady-judd-burglary-petit-theft-deliquency-child-inflatable-ghost-crime-news",
        "story": "florida-grandma-steals-inflatable-halloween-ghost-for-grandkids",
    },
    {
        "date": "2026-11-23",
        "place": "Cape Coral",
        "county": "Lee",
        "emoji": "📬",
        "headline": "Mailbox rampage ends at a hotel, with a city trash bin still stuck under the SUV.",
        "blurb": "Police say a driver in a plateless black SUV hit mailboxes, trash cans and a road sign on Country Club Boulevard, left his own bumper behind, then backed into a hotel parking spot with part of a mailbox and a city trash bin wedged underneath.",
        "charge": "Four counts of hit and run with property damage, drug possession, driving without a license",
        "source_name": "WINK News",
        "source_url": "https://www.winknews.com/news/lee/cape-coral-man-accused-of-late-night-hit-and-run-spree/article_0d73db77-0ddc-4125-8ad5-9ba85bbff36a.html",
        "story": "cape-coral-suv-mailbox-spree-trash-bin-stuck-underneath",
    },
    {
        "date": "2026-11-22",
        "place": "Cape Coral",
        "county": "Lee",
        "emoji": "💦",
        "headline": "Neighbor allegedly answers dog poop with a high-pressure garden hose.",
        "blurb": "Police say a 67-year-old man sprayed a woman walking her four dogs past his lawn, telling officers he wanted her to know how it feels. She says it lasted about three minutes and killed her phone.",
        "charge": "Misdemeanor battery and criminal mischief",
        "source_name": "Gulf Coast News (WBBH)",
        "source_url": "https://www.gulfcoastnewsnow.com/article/florida-man-arrest-dog-waste-argument-hose-lee/74523979",
        "story": "cape-coral-man-hoses-neighbor-over-dog-poop",
    },
    {
        "date": "2026-11-20",
        "place": "Citrus County",
        "county": "Citrus",
        "emoji": "👕",
        "headline": "Her shirt said 'Retired Drug Dealer.' Deputies say the backpack disagreed.",
        "blurb": "Deputies say a 54-year-old back-seat passenger in a traffic stop had crack cocaine, a scale, about 150 empty baggies and a ledger of names and dollar amounts. More contraband turned up at the jail, they say.",
        "charge": "Possession of cocaine with intent to sell, paraphernalia, introducing contraband into a jail",
        "source_name": "FOX 13 Tampa Bay",
        "source_url": "https://www.fox13news.com/news/florida-woman-retired-drug-dealer-shirt-arrested-deputies-cocaine-fentanyl",
        "story": "florida-woman-retired-drug-dealer-shirt-citrus-county",
    },
    {
        "date": "2026-11-13",
        "place": "The Villages",
        "county": "Sumter",
        "emoji": "⛳",
        "image_prompt": "Photorealistic, over-the-top night scene in a sleepy Florida retirement town square with string lights and palm trees: two fictional men in dark hoodies tiptoe in an exaggerated cartoon-burglar crouch while quietly pushing a shiny white golf cart away from a row of parked golf carts, one holding a tangle of wires, while in the background a row of fictional retirees in bathrobes and visors peer out from a balcony with flashlights, a glowing GPS-tracker blinking on the cart, cinematic movie-still lighting, invented fictional people only, no logos, no readable text",
        "headline": "Golf cart thieves allegedly hot-wire The Villages, list the loot on Facebook Marketplace.",
        "blurb": "Sumter County deputies say two men hot-wired and rekeyed golf carts parked around Lake Sumter Landing, stashed them overnight at local businesses and tried to sell them online. A GPS tracker on one cart helped crack the case; deputies were looking for a third suspect.",
        "charge": "Charges connected to the stolen golf carts",
        "source_name": "News 6 ClickOrlando",
        "source_url": "https://www.clickorlando.com/news/local/2026/11/13/two-men-arrested-third-suspect-wanted-in-villages-golf-cart-theft-ring/",
    },
    {
        "date": "2026-11-19",
        "place": "Tampa",
        "county": "Hillsborough",
        "emoji": "💳",
        "image_prompt": "Hyper-realistic security-camera still from a high ceiling angle in a generic home-improvement store self-checkout area, CCTV color tone. Two fictional men in hoodies and sunglasses crouch at a self-checkout, one prying a small device off the card reader with exaggerated sneakiness, while three loss-prevention staff in plain vests stand behind them with arms crossed, one waving.",
        "headline": "Man returns to scene of the crime. Specifically, to pick up his card skimmer.",
        "blurb": "Deputies say a 45-year-old man and a buddy went back to a Lowe's self-checkout to collect a credit card skimmer that had been planted on the card machine. Store loss-prevention staff spotted them first. One man was arrested; deputies are still looking for the other.",
        "charge": "Several fraud-related charges",
        "source_name": "Tampa Bay 28",
        "source_url": "https://www.tampabay28.com/news/region-hillsborough/man-arrested-in-tampa-credit-card-skimming-case-deputies-seek-second-suspect",
    },
    {
        "date": "2026-11-15",
        "place": "North Fort Myers",
        "county": "Lee",
        "emoji": "☕",
        "headline": "Roommate allegedly answers a sugar complaint with a sword.",
        "blurb": "Deputies say an argument over borrowed coffee sugar ended with one roommate threatening the other with a martial arts weapon.",
        "charge": "Aggravated assault with a deadly weapon",
        "source_name": "Tampa Free Press",
        "source_url": "https://www.tampafp.com/sword-pulled-over-stolen-coffee-sugar-lands-florida-man-in-jail/",
        "story": "florida-man-sword-over-roommates-coffee-sugar",
    },
    {
        "date": "2026-11-06",
        "place": "Miami Gardens",
        "county": "Miami-Dade",
        "emoji": "🚌",
        "headline": "Man takes a school bus for a full-day joyride. His reason: he thought he'd get away with it.",
        "blurb": "Deputies say a 23-year-old took a bus from a private company's gated lot and drove it around for a whole day. The company already knew him.",
        "charge": "Three felony charges",
        "source_name": "Local 10 News",
        "source_url": "https://www.local10.com/news/local/2026/11/06/south-florida-man-stole-school-bus-drove-it-around-for-a-day-deputies-say/",
        "story": "florida-man-steals-school-bus-drives-it-all-day",
    },
    {
        "date": "2025-10-27",
        "place": "Sanibel",
        "county": "Lee",
        "emoji": "🚽",
        "headline": "Stolen SUV, smashed gate, porta-potty hideout. Pants not included.",
        "blurb": "Police say a 43-year-old man took a construction worker's SUV, drove through a gate and ended up holed up in a portable toilet, minus his pants.",
        "charge": "Multiple charges",
        "source_name": "Tampa Free Press via AOL",
        "source_url": "https://www.aol.com/news/pants-optional-porta-potty-pursuit-201945746.html",
        "story": "sanibel-man-stolen-suv-porta-potty-pants",
    },
    {
        "date": "2026-06-24",
        "place": "Thonotosassa",
        "county": "Hillsborough",
        "emoji": "🚨",
        "image_prompt": "Ultra-realistic dashcam-style photo on a Florida highway at dusk. A black SUV with cheap flashing blue dashboard lights has pulled over an unmarked gray sedan, whose hidden police lights suddenly blaze red and blue through its grille as a fictional undercover detective steps out smirking. The fake-cop driver freezes wide-eyed. Palm trees, heat haze.",
        "headline": "Fake cop tries to pull over a real cop's car.",
        "blurb": "Deputies say a man in a black Suburban flipped on emergency lights behind a vehicle on U.S. 301 to make a traffic stop. The vehicle was an undercover sheriff's car. Detectives say they found two illegal light setups and a gun.",
        "charge": "False personation, unlawful use of blue lights, firearm during a felony",
        "source_name": "WWSB / ABC7 Sarasota",
        "source_url": "https://www.mysuncoast.com/2026/06/25/man-arrested-impersonating-law-enforcement",
    },
    {
        "date": "2026-05-28",
        "place": "Ocala",
        "county": "Marion",
        "emoji": "🍸",
        "headline": "Woman calls 911 three times over a denied Jell-O shot.",
        "blurb": "Police say the bar cut her off, so she reported it to 911. Repeatedly.",
        "charge": "Charges including misuse of 911",
        "source_name": "Fox News",
        "source_url": "https://www.foxnews.com/category/us/us-regions/southeast/florida?page=13",
        "story": "florida-woman-calls-911-over-jello-shot",
    },
]

ARRESTS.sort(key=lambda a: a["date"], reverse=True)
