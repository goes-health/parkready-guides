src("grca-cond", "Grand Canyon Alerts & Conditions", "https://www.nps.gov/grca/planyourvisit/conditions.htm")
src("grca-key", "Grand Canyon Key Hiking Messages (updated Dec 11, 2026)", "https://www.nps.gov/grca/planyourvisit/key-messages.htm")
src("grca-water", "News release: Projected dates for restoring water to the South Rim (Sep 19, 2026)", "https://www.nps.gov/grca/learn/news/grand-canyon-national-park-announces-projected-dates-for-restoring-water-to-south-rim.htm")
src("grca-lodging", "News release: Stage 3 water conservation and South Rim lodging reopens Nov 20 (Nov 18, 2026)", "https://www.nps.gov/grca/learn/news/transitions-to-stage-3-water-conservation-measures-and-south-rim-lodging-reopens-nov-20.htm")
src("grca-trails", "News release: Select inner canyon trails reopen (Oct 26, 2026)", "https://www.nps.gov/grca/learn/news/select-inner-canyon-trails-reopen-in-grand-canyon-national-park.htm")
src("grca-fire", "News release: Stage 2 fire restrictions rescinded on South Rim (Nov 4, 2026)", "https://www.nps.gov/grca/learn/news/stage-2-fire-restrictions-rescinded-on-south-rim.htm")
src("grca-nr", "News release: Modified fall operations at the North Rim (Sep 30, 2026)", "https://www.nps.gov/grca/learn/news/modified-fall-operations-north-rim-2026.htm")
src("grca-safety", "Grand Canyon safety: elevation, rim edges, winter", "https://www.nps.gov/grca/planyourvisit/safety.htm")
src("grca-roads", "Grand Canyon road conditions & closures", "https://www.nps.gov/grca/planyourvisit/weather-condition.htm")
src("grca-hours", "Grand Canyon operating hours", "https://www.nps.gov/grca/planyourvisit/hours.htm")

PARKS.append({
 "slug": "grand-canyon", "code": "grca", "name": "Grand Canyon National Park", "short": "Grand Canyon",
 "state": "AZ",
 "tagline": "The South Rim is open 24/7 with lodging back; dry early in the week, then rain and snow showers for the New Year's weekend.",
 "summary": "Both South Rim entrances are open 24/7, and South Rim hotels are open to overnight guests (El Tovar, Thunderbird, Kachina, Bright Angel, Maswik and Yavapai lodges) under Stage 3 water conservation; NPS asks everyone to keep conserving water. The Aug. 29 flash flood that damaged the Transcanyon Waterline still has most inner-canyon water off and Phantom Ranch and the North Kaibab Trail closed. Water is on at Havasupai Gardens (the boil water advisory was lifted Dec 7) and Bright Angel Trailhead; expect 30–45 minute delays above 3-Mile Resthouse on the Bright Angel Trail for rockfall mitigation. The North Rim entrance gate on SR 67 closed for winter at sunset Nov 30. NWS forecasts dry days Monday through Thursday (South Rim highs 45–51°F), then rain showers likely on New Year's Day, Friday, Jan 1, and windy snow showers Saturday, with mostly sunny skies returning Sunday. The South Rim is open 365 days a year.",
 "summary_sources": ["grca-lodging", "grca-alerts", "grca-key", "grca-hours", "nws"],
 "cta_reason": "7,000-foot rims, icy overlook paths, a rim edge with no second chances, and no water in the inner canyon. GOES carries altitude, cold and dehydration guidance offline.",
 "fees": "Private vehicle $35 (cash is not accepted at the entrances). Non-US residents 16+ pay an additional $100 nonresident fee unless entering with an annual / America the Beautiful pass.",
 "fees_sources": ["grca-fees", "nps-api"],
 "closed": [
   {"name": "North Rim Entrance (SR 67)", "note": "NPS says the North Rim entrance gate on State Route 67 closed for the winter at sunset Nov 30, 2026. Nearest services are at Jacob Lake, about 45 miles north.", "sources": ["grca-nr"]},
   {"name": "Phantom Ranch, Bright Angel Campground, Black & Silver bridges, entire North Kaibab Trail", "note": "Closed after flash flooding, with no estimated reopening. Boat Beach is closed except for emergencies and brief scouting.", "sources": ["grca-key", "grca-trails", "grca-alerts"]},
 ],
 "park_risks": [
   R("Water: carry your own on the trail", "The South Rim is on Stage 3 water conservation, and NPS asks visitors to keep conserving. Inner-canyon water is off at the 1.5 Mile and 3 Mile resthouses and everywhere below the closed Phantom Ranch area. Water is on at Havasupai Gardens (boil water advisory lifted Dec 7) and at the Bright Angel Trailhead; South Kaibab Trailhead water is off for the winter. NPS says statuses can change suddenly with waterline breaks, so carry all your water plus a treatment option.", ["grca-lodging", "grca-key", "grca-trails", "grca-alerts"], "injury"),
   R("Elevation", "The South Rim is about 7,000 ft and the North Rim about 8,000 ft. NPS warns the altitude and dry air can cause dehydration, nausea, shortness of breath and exhaustion, so take your time at overlooks.", ["grca-safety"], "altitude"),
   R("The rim edge and ice", "Stay on trails and walkways, at least 6 feet from the edge, and never climb railings. In winter, walkways can be icy; NPS recommends over-the-shoe traction and hiking poles.", ["grca-safety"], "injury"),
   R("Inner canyon hiking", "Temperatures rise about 5.5°F for every 1,000 ft you descend. Rescue isn't guaranteed and response can be delayed. Rockfall is common during or after rain and freeze/thaw, and flash floods can hit with no warning.", ["grca-key", "grca-trails"], "cold"),
 ],
 "entrances": [
  {
   "slug": "south-entrance", "name": "South Entrance", "gateway": "Tusayan, AZ (Hwy 64 / 180)", "nws": "grca-south", "status": "open",
   "status_label": "Open 24/7",
   "intro": "The South Entrance just north of Tusayan is the main gate into Grand Canyon's South Rim (NPS says it gets the most traffic). It leads to Grand Canyon Village, the main visitor center and the Bright Angel and South Kaibab trailheads.",
   "conditions": [
     C("Open 24 hours a day, 7 days a week. Credit cards and America the Beautiful passes accepted; cash is not accepted.", ["grca-hours", "nps-api"], "open"),
     C("NWS forecast: dry Monday through Thursday, rain showers likely Friday, Jan 1, then rain and snow Friday night and snow showers Saturday (winds 18–26 mph), turning mostly sunny Sunday.", ["nws"], "caution"),
     C("NPS notes this station has the longest lines, with waits of up to 2 hours between 9:30 am and 4 pm. That's NPS's general guidance, not a live wait time. Desert View (East) usually has shorter waits.", ["nps-api"], "caution"),
     C("South Rim lodging is open to overnight guests: El Tovar, Thunderbird, Kachina, Bright Angel, Maswik and Yavapai lodges. Food and beverage services are resuming gradually; check NPS for current dining hours.", ["grca-lodging"], "open"),
     C("Stage 2 fire restrictions were lifted on the South Rim Nov 4; Stage 1 remains. Campfires at Mather Campground are allowed only in established rings.", ["grca-fire"], None),
     C("Open trails: Bright Angel to River Resthouse, Plateau Point, River Trail, South Kaibab to the Black Bridge, and Tonto Trail (Tip-Off to Havasupai Gardens). On the Bright Angel Trail, expect delays just above 3-Mile Resthouse (typically 30–45 minutes, per NPS) while crews finish rockfall mitigation work.", ["grca-key", "grca-alerts"], "open"),
   ],
   "risks": [
     R("Dehydration in high, dry air", "At 7,000 feet in desert air you lose water fast. The South Rim is on Stage 3 water conservation, and the resthouse water stations are off, so fill up at the Bright Angel Trailhead and carry what you need.", ["grca-safety", "grca-key"], "altitude"),
     R("Weekend snow showers and icy rim paths", "NWS forecast for the South Rim this week: dry Monday through Thursday (highs 45–51°F, lows 21–26°F), rain showers likely Friday, Jan 1, then windy snow showers Saturday (high 36°F) and mostly sunny Sunday (lows 15–16°F Saturday and Sunday nights). Shady stretches of trail will be icy, and freeze/thaw increases rockfall.", ["nws", "grca-key"], "cold"),
     R("Hiking down is the easy half", "NPS: rescue is not guaranteed and response can be delayed. If you feel nauseated, dizzy or exhausted, stop, rest, and slowly eat and drink. Don't force fluids; drinking too much can cause hyponatremia.", ["grca-key", "grca-trails"], "injury"),
   ],
   "prep": [
     ("Water for everyone, plus treatment if hiking", "Stage 3 conservation; resthouse water is off, and NPS says statuses can change suddenly."),
     ("In-park lodging is back", "South Rim hotels are open; book with the lodge directly."),
     ("Card, not cash, at the gate", "Cash isn't accepted."),
     ("Traction devices for icy walkways", "NPS recommends them in winter, especially after the weekend's forecast snow showers."),
     ("Download GOES in Tusayan", "Before you're on the rim or below it."),
   ],
   "cta_reason": "High altitude, icy rim paths and no water below the rim this season. Download GOES in Tusayan; its altitude, cold and dehydration guidance works offline.",
  },
  {
   "slug": "desert-view-east-entrance", "name": "Desert View (East) Entrance", "gateway": "Cameron, AZ (SR 64 via US 89)", "nws": "grca-desert-view", "status": "open",
   "status_label": "Open 24/7",
   "intro": "The East Entrance at Desert View is 25 miles west of Cameron on State Route 64, reached via US 89 through the Navajo Nation. It's 32 miles east of Grand Canyon Village, and NPS says waits here are usually shorter than at the South Entrance.",
   "conditions": [
     C("Open 24 hours a day, 7 days a week. Credit cards and passes accepted; cash is not accepted.", ["grca-hours", "nps-api"], "open"),
     C("NWS forecast: dry Monday through Thursday, a slight chance of snow showers Friday, Jan 1, then rain and snow Friday night and windy snow showers Saturday, turning sunny Sunday.", ["nws"], "caution"),
     C("NPS says most Desert View services are open. Desert View Campground is closed for the season; NPS lists its 2027 season as April 10 – October 15 (reservations required).", ["nps-api"], None),
     C("Park-wide: Stage 3 water conservation, with South Rim lodging open. NPS asks everyone to keep conserving water.", ["grca-lodging"], "caution"),
   ],
   "risks": [
     R("Wind and cold at the Watchtower", "NWS forecast for Desert View: dry Monday through Thursday (highs 36–44°F), a slight chance of snow showers Friday, Jan 1, then rain and snow showers Friday night and snow showers Saturday (high 33°F, winds up to 29 mph), with sunny skies Sunday (lows 24–32°F all week). The rim is exposed, so it feels colder in any wind.", ["nws"], "cold"),
     R("Long, remote approach", "US 89 and SR 64 cross long empty stretches. NPS advises keeping your gas tank full and carrying water in the car.", ["grca-safety"], "weather"),
     R("Edges and overlooks", "Stay 6 feet back from the edge and behind railings, and watch children closely.", ["grca-safety"], "injury"),
   ],
   "prep": [
     ("Fuel and water before Cameron", "NPS: distances are deceiving out here."),
     ("Layers and a windproof shell", "Exposed rim with windy snow showers forecast Friday night and Saturday."),
     ("Download GOES before the drive in", "Plan for gaps in coverage."),
   ],
   "cta_reason": "A cold, windy rim and long remote drives. Download GOES before Cameron so its offline guidance is on your phone when coverage drops.",
  },
  {
   "slug": "north-rim-entrance", "name": "North Rim Entrance", "gateway": "Jacob Lake, AZ (SR 67)", "nws": "grca-north-rim", "status": "closed",
   "status_label": "Closed for winter (since Nov 30)",
   "intro": "The North Rim entrance station is on State Route 67, 30 miles south of Jacob Lake. NPS says the gate closed for winter at sunset Nov 30, 2026, so the North Rim is closed to vehicles this week. Plan your Grand Canyon visit from the South Rim instead.",
   "conditions": [
     C("North Rim: NPS listed it as limited fall day use with no services until the gate closed Nov 30. The campground, store and gas station are closed, and there's no fuel inside the park.", ["grca-cond", "grca-nr"], "closed"),
     C("The SR 67 entrance gate closed for the winter at sunset Nov 30, 2026. NPS anticipates reopening the North Rim on May 15, 2027.", ["grca-nr", "grca-roads"], "closed"),
     C("All North Rim water is off. The North Kaibab Trail is closed in its entirety.", ["grca-key"], "closed"),
     C("NPS's Nov 4 release said Stage 2 fire restrictions remain in effect on the North Rim for the rest of 2026; the North Rim itself is closed for the winter.", ["grca-fire"], None),
     C("Road conditions: Arizona Highway Information, 1-888-411-ROAD (7623). Nearest lodging, food and fuel: Jacob Lake, about 45 miles north.", ["grca-nr"], None),
   ],
   "risks": [
     R("Snow at 8,000 feet", "NPS: snow, ice and rain are common here this time of year. NWS forecast this week: mostly dry Monday through Thursday (highs 36–43°F), then windy snow showers Friday, Jan 1 through Saturday (high 28°F Saturday, winds up to 31 mph), turning mostly sunny Sunday (lows 15–27°F).", ["grca-nr", "nws"], "cold"),
     R("Very limited emergency response", "NPS says emergency response on the North Rim will be extremely limited and response times may be significantly delayed. Travel self-sufficient.", ["grca-nr"], "injury"),
     R("Altitude", "The North Rim is about 8,000 ft. Take it slow if you've come up from lower elevations.", ["grca-safety"], "altitude"),
   ],
   "prep": [
     ("Full tank at Jacob Lake or before", "No fuel in the park."),
     ("All the food, water and warm gear you need", "No services at all on the North Rim."),
     ("The gate is closed for winter", "NPS: it closed at sunset Nov 30. Call 1-888-411-ROAD for SR 67 conditions."),
     ("Download GOES before Jacob Lake", "You'll be far from help and likely out of signal."),
   ],
   "cta_reason": "Snow at 8,000 feet, no services and slow rescue. Wherever you explore this winter, GOES carries offline assessment and cold-weather guidance with you.",
  },
 ],
})
