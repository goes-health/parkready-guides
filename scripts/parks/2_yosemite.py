src("yose-cond", "Yosemite Current Conditions (updated Dec 13, 2026)", "https://www.nps.gov/yose/planyourvisit/conditions.htm")
src("yose-hours", "Yosemite operating hours (Hetch Hetchy daylight hours)", "https://www.nps.gov/yose/planyourvisit/hours.htm")
src("yose-driving", "Yosemite driving directions, fuel & GPS warning", "https://www.nps.gov/yose/planyourvisit/driving.htm")
src("yose-bears", "Yosemite bears", "https://www.nps.gov/yose/learn/nature/bears.htm")
src("yose-hetch", "Yosemite: Hetch Hetchy day hikes", "https://www.nps.gov/yose/planyourvisit/hetchhetchy.htm")
src("yose-dome", "Dome Fire update, Oct 13, 2026", "https://www.nps.gov/yose/learn/news/dome-fire-update-october-13-2026-morning.htm")

PARKS.append({
 "slug": "yosemite", "code": "yose", "name": "Yosemite National Park", "short": "Yosemite",
 "state": "CA",
 "tagline": "Winter Storm Warning Monday with snow across the approaches; clear and cold midweek, then more snow and rain for Christmas weekend.",
 "summary": "Yosemite is open 24 hours a day, with Tioga Road (Hwy 120 through the park) and Glacier Point Road closed for the season due to snow (usually reopening late May or June). NPS lists El Portal Road (Hwy 140), Wawona Road (Hwy 41) and Big Oak Flat Road (Hwy 120 west) as open, but NWS has a Winter Storm Warning until 4 pm Monday, Dec 21 for the Big Oak Flat, South and Hetch Hetchy approaches — call 209/372-0200 (press 1, then 1) before you drive and carry tire chains (they can become mandatory at any time, even for 4WD). After Monday's snow, Tuesday and Wednesday turn sunny and cold (Valley highs 33–43°F, lows down to 10–15°F), followed by another round of snow and rain Thursday night through Sunday. On the trails, the upper Mist Trail (above the Vernal Fall footbridge) and the John Muir Trail between Clark Point and the Panorama Trail junction are closed for the season due to ice, and the Four Mile Trail is closed near Union Point.",
 "summary_sources": ["yose-alerts", "yose-cond", "nws"],
 "cta_reason": "Black bears active in every part of the park, slick granite by the rivers, and snowy, freezing conditions. GOES works offline, so its assessment and how-to guides still help if a fall or a cold soaking happens out of signal.",
 "fees": "Private vehicle $35. Non-US residents 16+ pay an additional $100 nonresident fee unless entering with an annual / America the Beautiful pass.",
 "fees_sources": ["yose-fees", "nps-api"],
 "closed": [
   {"name": "Tioga Pass Entrance (Hwy 120 east, from Lee Vining)", "note": "Tioga Road is closed for the season due to snow. NPS says the Tioga Pass Entrance is closed from approximately November through late May or June, so there's no entrance page for it this week.", "sources": ["yose-alerts", "yose-cond", "nps-api"]},
   {"name": "Glacier Point Road", "note": "Closed for the season due to snow (usually reopens late May or June). Part of the Glacier Point Road area remains under a Dome Fire safety closure.", "sources": ["yose-alerts", "yose-cond"]},
 ],
 "park_risks": [
   R("Black bears in all areas", "NPS: bears remain active in all areas of the park. Store food properly, use bear-proof dumpsters, and stay at least 50 yards from bears in forest and meadows — but yell at and scare away a bear that approaches you or is in a developed area. Yosemite has an estimated 300–500 black bears and no grizzlies.", ["yose-cond", "yose-bears"], "bears"),
   R("Rivers and slick rock", "Waterfalls are flowing low, as usual for this time of year, but NPS still asks visitors to use caution along rivers and creeks: rocks are slippery even when dry.", ["yose-cond"], "injury"),
   R("Snow, chains and freezing nights", "NWS has a Winter Storm Warning until 4 pm Monday, Dec 21 for Big Oak Flat, South Entrance and Hetch Hetchy, with light snow across the park Monday, sunny and cold weather Tuesday–Wednesday (lows 8–22°F across the entrances), and snow and rain returning Thursday night through Sunday. NPS: carry tire chains even with 4WD, and expect icy spots on roads and trails.", ["yose-alerts", "yose-cond", "nws"], "cold"),
   R("Smoke and air quality", "The Dome Fire (Sept–Oct) was 86% contained with minimal activity as of NPS's Oct 13 update, and fire closures remain around the Glacier Point Road area. Air quality can still be affected by fires elsewhere or prescribed burns, so check current AQI before strenuous hikes.", ["yose-dome", "yose-cond", "airnow"], "smoke"),
 ],
 "entrances": [
  {
   "slug": "arch-rock-entrance", "name": "Arch Rock Entrance", "gateway": "El Portal / Mariposa (Hwy 140)", "nws": "yose-arch-rock", "status": "open",
   "status_label": "Open — Hwy 140 / El Portal Road",
   "intro": "Arch Rock is the Highway 140 entrance from Merced, Mariposa and El Portal, along the Merced River. NPS puts it about 20–25 minutes from Yosemite Valley.",
   "conditions": [
     C("El Portal Road (Hwy 140): open. Call 209/372-0200 (press 1, then 1) for live chain controls or storm updates.", ["yose-cond", "yose-alerts"], "open"),
     C("Yosemite Valley roads: open, with 15-minute delays on weekdays 7 am – 7 pm at El Capitan Bridge (stabilization work through December 2026). The Valley Loop Trail crossing at El Capitan Bridge is closed on weekdays.", ["yose-cond"], "caution"),
     C("Valley campgrounds: Upper Pines open (reservation required) and Camp 4 open (first-come, first-served). Lower Pines and North Pines are closed.", ["yose-cond"], None),
     C("Icy-trail closures: the Mist Trail above the Vernal Fall footbridge junction and the John Muir Trail between Clark Point and the Panorama Trail junction are closed for the season; the open sections still reach the tops of Vernal and Nevada falls. The Four Mile Trail is closed near Union Point, with no access to Glacier Point.", ["yose-cond"], "closed"),
     C("Fuel: 24/7 by credit card at El Portal, Wawona and Crane Flat. There's no gas in Yosemite Valley.", ["yose-driving"], None),
     C("Half Dome cables are down for the season.", ["yose-cond"], "closed"),
   ],
   "risks": [
     R("Merced River banks", "The river is low, but NPS warns rocks are slippery even when dry. Stay off wet or icy granite near waterfalls and the river's edge.", ["yose-cond"], "injury"),
     R("Valley bears", "Bears are active in all areas, including the Valley. Use food lockers and bear-proof trash cans, and never leave food unattended at picnic spots.", ["yose-cond", "yose-bears"], "bears"),
     R("Snow Monday and wet holiday weekend", "This week's NWS forecast for the Arch Rock area: light snow Monday into Monday night, sunny Tuesday and Wednesday (highs 34–41°F, lows 19–22°F), then light snow likely Thursday night turning to rain and snow Friday through Sunday (highs 43–47°F). Shaded river rock and road bends can stay icy.", ["nws"], "cold"),
   ],
   "prep": [
     ("Fuel at El Portal or before", "No gas in the Valley."),
     ("Chains in the trunk", "Chains can become mandatory at any time, even with 4WD."),
     ("Follow road signs over GPS", "NPS: when your GPS and a road sign disagree, the sign is right."),
     ("Download GOES before the canyon", "Don't count on coverage in the Merced canyon and Valley."),
   ],
   "cta_reason": "Bears in the Valley, slick river rock and snowy December roads. Get GOES before the canyon so its offline injury assessment and how-to guides are ready without a signal.",
  },
  {
   "slug": "big-oak-flat-entrance", "name": "Big Oak Flat Entrance", "gateway": "Groveland (Hwy 120 west)", "nws": "yose-big-oak-flat", "status": "open",
   "status_label": "Open — Winter Storm Warning Mon",
   "intro": "Big Oak Flat is the Highway 120 entrance from the Bay Area via Groveland, next to Hodgdon Meadow. With Tioga Road closed, Hwy 120 inside the park now leads only toward Crane Flat and Yosemite Valley (about 45 minutes away).",
   "conditions": [
     C("Big Oak Flat Road: open, with an NWS Winter Storm Warning until 4 pm Monday, Dec 21. Call 209/372-0200 (press 1, then 1) for live chain controls and road status.", ["yose-cond", "nws"], "caution"),
     C("Tioga Road (east of Crane Flat) is closed for the season due to snow.", ["yose-alerts", "yose-cond"], "closed"),
     C("Hodgdon Meadow Campground (by this entrance): open, first-come, first-served. Crane Flat, Tamarack Flat and White Wolf campgrounds are closed.", ["yose-cond"], None),
     C("Fuel: Crane Flat, 24/7 by credit card.", ["yose-driving"], None),
   ],
   "risks": [
     R("Winter Storm Warning and bitter nights", "NWS has a Winter Storm Warning until 4 pm Monday (freezing fog and light snow), followed by widespread frost and very cold nights Tuesday–Wednesday (lows down to 8–10°F, highs 38–41°F), then snow and rain likely Thursday night through Sunday (highs 45–50°F). Carry chains and warm layers.", ["nws", "yose-alerts"], "cold"),
     R("Bears at campgrounds and pullouts", "Hodgdon Meadow is open. Use the food lockers, keep a clean camp, and stay 50 yards from bears in the forest.", ["yose-cond", "yose-bears"], "bears"),
     R("Wildlife on the road", "Deer and bears cross Big Oak Flat Road. NPS posts signs where bears have been hit by vehicles, so drive the speed limit, especially at dawn and dusk.", ["yose-cond", "yose-bears"], "wildlife"),
   ],
   "prep": [
     ("Chains, even with 4WD", "Chains can become mandatory at any time."),
     ("Call before you drive", "209/372-0200, press 1, then 1, for current road conditions."),
     ("Don't plan on Tioga", "It's closed for the season."),
     ("Download GOES in Groveland", "Before the climb into the park."),
   ],
   "cta_reason": "Snow, single-digit nights, wildlife on the road and bears around camp. Download GOES before Groveland so its hypothermia guidance and offline how-to guides work without a signal.",
  },
  {
   "slug": "south-entrance", "name": "South Entrance", "gateway": "Fish Camp / Oakhurst (Hwy 41)", "nws": "yose-south", "status": "open",
   "status_label": "Open — Winter Storm Warning Mon",
   "intro": "The South Entrance on Highway 41 from Fresno, Oakhurst and Fish Camp leads to the Mariposa Grove of Giant Sequoias, Wawona, and then Yosemite Valley, a little over an hour north.",
   "conditions": [
     C("Wawona Road (Hwy 41): open, with an NWS Winter Storm Warning until 4 pm Monday, Dec 21. Conditions can change quickly this week, so call 209/372-0200 (press 1, then 1) before you drive.", ["yose-cond", "nws"], "caution"),
     C("Mariposa Grove Road: closed for the season. (When open, it's for vehicles with a disability placard only; the free shuttle from the Welcome Plaza runs approximately late April through November.)", ["yose-cond"], "closed"),
     C("Wawona Campground: open, first-come, first-served. Bridalveil Creek Campground: closed. NPS says it may burn debris piles around the park at times, which can cause locally smoky conditions.", ["yose-cond"], None),
     C("Glacier Point Road is closed for the season due to snow. An area east of Wawona Road and south of Glacier Point Road remains closed after the Dome Fire; the Chilnualna Falls trail has reopened.", ["yose-alerts", "yose-cond"], "closed"),
     C("Fuel: Wawona, 24/7 by credit card.", ["yose-driving"], None),
   ],
   "risks": [
     R("Snow and icy nights on Hwy 41", "NWS has a Winter Storm Warning until 4 pm Monday (light snow, high 29°F, low 11°F), sunny and cold Tuesday–Wednesday (highs 32–37°F, lows 16–24°F), then light snow likely Thursday night, Christmas Day and Saturday night (highs 41–46°F). NPS says chain controls can start at any time.", ["nws", "yose-cond"], "cold"),
     R("Fire-scarred areas", "Stay out of the posted Dome Fire closure area. Burned slopes can drop rocks and trees, especially in rain or snow.", ["yose-cond", "yose-dome"], "injury"),
     R("Bears in the groves and around Wawona", "Bears are active parkwide. Store food properly and keep your distance in forest and meadows.", ["yose-cond"], "bears"),
   ],
   "prep": [
     ("Call before you drive", "209/372-0200, press 1, then 1, for Wawona Road conditions."),
     ("Chains and a full tank", "Fuel at Wawona; carry chains even with 4WD."),
     ("Skip Mariposa Grove this trip", "Its road is closed for the season."),
     ("Download GOES in Oakhurst or Fish Camp", "Before you drive into the forest."),
   ],
   "cta_reason": "Snowy passes, freezing nights, fire-scarred slopes and bears in the groves. Get GOES before Fish Camp so its offline cold-weather and injury guidance is ready.",
  },
  {
   "slug": "hetch-hetchy-entrance", "name": "Hetch Hetchy Entrance", "gateway": "Evergreen Road (off Hwy 120)", "nws": "yose-hetch-hetchy", "status": "limited",
   "status_label": "Daylight only — closes for snow",
   "intro": "Hetch Hetchy is Yosemite's quiet northwest corner, a reservoir valley at about 3,900 feet reached on Evergreen and Hetch Hetchy roads off Hwy 120. NPS puts it about 1.5 hours from Yosemite Valley.",
   "conditions": [
     C("Hetch Hetchy Road: open sunrise to sunset only, and closed when it's snowing or snow is forecast overnight. With Monday's Winter Storm Warning and snow forecast Thursday night through Saturday night, call 209/372-0200 (press 1, then 1) before driving. Day visitors must leave by sunset.", ["yose-cond", "yose-hours", "nws", "nps-api"], "caution"),
     C("No current trail closures in the Hetch Hetchy area.", ["yose-cond"], "open"),
     C("Swimming and boating are prohibited in the reservoir (it's a drinking water supply). Pets aren't allowed on the dam or trails.", ["yose-hetch"], None),
   ],
   "risks": [
     R("Getting caught by darkness", "Late December has the shortest days of the year, and the gate closes at sunset. Turn around with daylight to spare: a twisted ankle on the Wapama Falls trail can turn into a cold night out.", ["yose-hours", "yose-hetch"], "injury"),
     R("Rattlesnakes and poison oak", "NPS's Hetch Hetchy page tells hikers to watch for rattlesnakes and poison oak.", ["yose-hetch"], "snakes"),
     R("Snow, frost and road closures", "NWS has a Winter Storm Warning until 4 pm Monday (light snow, low 9°F), widespread frost Tuesday–Wednesday (highs 40–46°F, lows 13–22°F), then rain and snow Thursday night through Sunday (highs 48–52°F). Because the road closes when snow is falling or forecast overnight, call ahead.", ["nws", "yose-cond"], "cold"),
   ],
   "prep": [
     ("Call before you drive", "209/372-0200, then press 1, 1 for current road conditions."),
     ("Be out before sunset", "The road is gated overnight."),
     ("Water, sunscreen and a map", "NPS's own Hetch Hetchy checklist."),
     ("Download GOES before the turnoff", "Snakebite and poisonous-plant guidance that works offline."),
   ],
   "cta_reason": "Rattlesnakes, poison oak and a sunset gate. Download GOES before the turnoff; its wildlife and poisonous-plant guidance works without a signal.",
  },
 ],
})
