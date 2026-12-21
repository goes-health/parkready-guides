src("zion-cond", "Zion Current Conditions", "https://www.nps.gov/zion/planyourvisit/conditions.htm")
src("zion-hours", "Zion operating hours & facility hours", "https://www.nps.gov/zion/planyourvisit/hours.htm")
src("zion-shuttle", "Zion Canyon shuttle schedule", "https://www.nps.gov/zion/planyourvisit/zion-canyon-shuttle-system.htm")
src("zion-zmch", "News release: Zion-Mt. Carmel Highway reopens (Oct 9, 2026)", "https://www.nps.gov/zion/learn/news/2026-10-09-zmch.htm")
src("zion-large", "Zion large-vehicle restrictions", "https://www.nps.gov/zion/planyourvisit/large-vehicles.htm")
src("zion-cyano", "Zion toxic cyanobacteria advisory", "https://www.nps.gov/zion/planyourvisit/toxic-cyanobacteria-bloom-in-the-virgin-river-and-the-streams-of-zion-national-park.htm")
src("zion-angels", "Angels Landing permits", "https://www.nps.gov/zion/planyourvisit/angels-landing-hiking-permits.htm")
src("zion-kolob", "Kolob Canyons", "https://www.nps.gov/zion/planyourvisit/kolob-canyons.htm")
src("udot-zion", "UDOT Zion Canyon fiber project: construction update (Dec 17, 2026)", "https://udotinput.utah.gov/ziontechnology")
src("zion-narrows", "Zion: The Narrows (permits, closures)", "https://www.nps.gov/zion/planyourvisit/thenarrows.htm")
src("zion-safety", "Zion safety: flash floods, cliffs, hypothermia, water", "https://www.nps.gov/zion/planyourvisit/safety.htm")

PARKS.append({
 "slug": "zion", "code": "zion", "name": "Zion National Park", "short": "Zion",
 "state": "UT",
 "tagline": "Drive the Scenic Drive through Christmas Day; shuttles resume Saturday, Dec 26. Light snow Monday, then sunny all week.",
 "summary": "Zion is open 24/7 year-round, and shuttle rules switch over this weekend: there's no shuttle service through Friday, Dec 25 (you can drive the Zion Canyon Scenic Drive in your own car, though NPS may temporarily close it if parking fills), and free shuttles resume Saturday, Dec 26 through Jan 2 (first bus 8 am; last bus out of Temple of Sinawava 5:45 pm). NPS has lifted the recent closure alerts for Weeping Rock Trail and Watchman Trail; the road to Lava Point and the West Rim Trailhead remains closed for snow, and Hidden Canyon remains closed from a past rockfall. UDOT's fiber work on SR-9 continues at the south end of Springdale with daytime one-way traffic and minor delays through Wednesday, Dec 23, then pauses Dec 24–27 for the holiday. NWS forecasts light snow likely Monday and Monday night across the park, then sunny, dry weather Tuesday through Sunday (Springdale highs 41–59°F, lows down to 19°F midweek). The Narrows closes whenever NWS issues a Flash Flood Warning or the Virgin River tops 150 cfs.",
 "summary_sources": ["zion-shuttle", "zion-hours", "zion-alerts", "udot-zion", "nws", "zion-cond"],
 "cta_reason": "Flash floods, cliff edges, cold water that causes hypothermia, and toxic cyanobacteria in the river. GOES carries offline guidance for all of these.",
 "fees": "Private vehicle $35. Non-US residents 16+ pay an additional $100 nonresident fee unless entering with an annual / America the Beautiful pass. Angels Landing requires a separate permit.",
 "fees_sources": ["zion-fees", "nps-api", "zion-angels"],
 "closed": [
   {"name": "Lava Point and West Rim Trailhead road", "note": "Regular seasonal closure for snow; Lava Point Overlook is also closed. NPS will lift it when the snow melts.", "sources": ["zion-alerts"]},
   {"name": "Hidden Canyon / Observation Point from Zion Canyon", "note": "The East Rim Trail is partially closed by a large rockfall: Hidden Canyon is closed, and Observation Point can only be reached from the east.", "sources": ["zion-cond"]},
 ],
 "park_risks": [
   R("Flash floods", "Flash floods can happen at any time in Zion, carrying trees and boulders. The Narrows closes when flow exceeds 150 cfs or when NWS issues a Flash Flood Warning. After Monday's light snow, Tuesday through Sunday look sunny and dry, but conditions upstream can change, so check the forecast the morning you go.", ["zion-safety", "zion-cond", "nws"], "weather"),
   R("Toxic cyanobacteria", "Don't drink water from rivers, streams or pools, and don't submerge your head in them. Use potable water, and treat spring water only as a last resort.", ["zion-cyano", "zion-alerts"], "injury"),
   R("Hypothermia in the canyons", "NPS: hypothermia is a major hazard in narrow canyons, and immersion in water is the fastest way to lose body heat. Avoid cotton and eat before you get chilled.", ["zion-safety"], "cold"),
   R("Cliffs", "Falls from cliffs on trails have caused deaths. Loose sand on stone is slippery, so stay on the trail and back from edges.", ["zion-safety"], "injury"),
 ],
 "entrances": [
  {
   "slug": "south-entrance", "name": "South Entrance", "gateway": "Springdale, UT (SR-9)", "nws": "zion-south", "status": "open",
   "status_label": "Open — shuttles resume Sat Dec 26",
   "intro": "The South Entrance at Springdale leads to the Zion Canyon Visitor Center, where shuttles leave for the Zion Canyon Scenic Drive, the Riverside Walk and The Narrows.",
   "conditions": [
     C("Shuttle switchover this weekend: no Zion Canyon or Springdale shuttle through Friday, Dec 25 (drive the Zion Canyon Scenic Drive in your own vehicle; NPS may temporarily close it if parking fills). Shuttles resume Saturday, Dec 26 through Jan 2 (first bus 8 am; last bus up-canyon 4:30 pm; last bus out of Temple of Sinawava 5:45 pm; Springdale shuttle 8 am – 6 pm).", ["zion-shuttle", "zion-hours"], "open"),
     C("Zion Canyon Visitor Center and park store: 8 am – 5 pm. Human History Museum: 10 am – 5 pm. Wilderness desk: 8–10 am and 3–5 pm (closed 10 am – 3 pm).", ["zion-hours"], None),
     C("The Narrows: NPS lists no Narrows closure in this week's park alerts. Bottom-up to Big Spring needs no permit; the 16-mile top-down through-hike needs a wilderness permit. It closes above 150 cfs or under a Flash Flood Warning.", ["zion-alerts", "zion-narrows"], "open"),
     C("Trail status: NPS has removed the recent Weeping Rock Trail and Watchman Trail closure alerts. Hidden Canyon remains closed due to a past rockfall, and Angels Landing requires a permit.", ["zion-alerts", "zion-cond", "zion-angels"], "open"),
     C("UDOT fiber work on SR-9: UDOT's Dec 17 update says daytime drilling continues along the westbound shoulder at the south end of Springdale (MP 30–31) with one-way traffic, minor delays, and pedestrian/bike detours; work pauses Thursday, Dec 24 through Sunday, Dec 27 for the holiday and resumes Dec 28.", ["udot-zion"], "caution"),
     C("Parking is limited. When park lots fill, park in Springdale; vehicles outside designated spaces can be cited and towed.", ["zion-alerts"], "caution"),
     C("Watchman Campground is open year-round (reservations required). South Campground closes seasonally in winter.", ["zion-cond", "zion-hours"], None),
   ],
   "risks": [
     R("The Narrows in December", "Cold water and short days. Check USGS flow and the NWS forecast the morning you go; the route closes at 150 cfs or under a Flash Flood Warning. NWS forecasts light snow Monday into Monday night, then sunny days Tuesday through Sunday (highs 41–59°F, lows down to 19°F Tue–Wed nights), and the river stays cold, so dress in non-cotton layers.", ["zion-cond", "zion-narrows", "nws"], "cold"),
     R("Icy morning trails and shaded cliffs", "After Monday's light snow and midweek lows near 19°F, shaded trail stretches and sandstone steps can stay icy in the morning. Watch for falling ice under shaded walls.", ["nws", "zion-safety"], "injury"),
     R("Cyanobacteria in the Virgin River", "Don't drink river water or put your head under. NPS's advisory covers rivers, streams and pools parkwide.", ["zion-cyano"], "injury"),
   ],
   "prep": [
     ("Arrive early or park in Springdale", "Lots fill, and towing is enforced."),
     ("Know the shuttle switchover", "Drive Scenic Drive Mon–Fri (Dec 21–25); ride the free shuttle starting Sat Dec 26."),
     ("A gallon of water per person per day", "NPS's desert rule applies even when it's cool."),
     ("Download GOES in Springdale", "Don't count on coverage in the canyon."),
   ],
   "cta_reason": "Flash floods, cold canyon water and cliff-edge trails. Download GOES in Springdale; its offline assessment and how-to guides work deep in the canyon.",
  },
  {
   "slug": "east-entrance", "name": "East Entrance", "gateway": "Mt. Carmel Junction, UT (SR-9)", "nws": "zion-east", "status": "open",
   "status_label": "Open — Zion–Mt. Carmel Highway",
   "intro": "The East Entrance west of Mt. Carmel Junction starts the Zion–Mt. Carmel Highway: slickrock country, the Canyon Overlook Trail, and the historic tunnel down to Zion Canyon.",
   "conditions": [
     C("The Zion–Mt. Carmel Highway reopened to visitors Oct 9 after a Sept 30 rockfall. One section is temporarily gravel until it's repaved, so drive with caution and watch for crews and pedestrians.", ["zion-zmch"], "caution"),
     C("Large-vehicle restrictions: vehicles over the length, width, height or weight limits can't travel between Canyon Junction and the East Entrance and must go around through Springdale.", ["zion-alerts", "zion-large"], "caution"),
     C("Personal vehicles are allowed on the Zion–Mt. Carmel Highway year-round, including during shuttle season.", ["zion-hours"], "open"),
   ],
   "risks": [
     R("Slickrock edges", "Canyon Overlook and the slickrock pullouts have drop-offs. Sand or frost on stone is slippery: stay back from edges and watch kids.", ["zion-safety"], "injury"),
     R("Colder, higher side of the park", "NWS forecast near the East Entrance: light snow likely Monday and Monday night (low 17°F), then sunny and cold Tuesday–Wednesday (highs 29–31°F, lows 10°F) before warming to 37–47°F Thursday through Sunday. Expect icy mornings.", ["nws"], "cold"),
     R("Short days and flash floods", "Tuesday through Sunday look dry, but NPS warns flash floods can occur at any time in Zion; avoid washes and narrow canyons when storms are around, and plan around a late-December sunset.", ["zion-safety", "nws"], "weather"),
   ],
   "prep": [
     ("Check your vehicle size", "Oversize vehicles must go around through Springdale."),
     ("Allow time for the gravel section", "A temporary surface after the rockfall."),
     ("Download GOES before Mt. Carmel Junction", "Plan for thin coverage on the east side."),
   ],
   "cta_reason": "Slickrock drop-offs, icy mornings and a rebuilt road. Download GOES before Mt. Carmel Junction so its offline injury guidance is ready.",
  },
  {
   "slug": "kolob-canyons-entrance", "name": "Kolob Canyons Entrance", "gateway": "I-15 Exit 40 (near Cedar City)", "nws": "zion-kolob", "status": "open",
   "status_label": "Open — may close for snow or ice",
   "intro": "Kolob Canyons is Zion's quieter northwest district, at I-15 Exit 40, 17 miles south of Cedar City and about an hour from Zion Canyon. A five-mile scenic drive leads to viewpoints and wilderness trails.",
   "conditions": [
     C("Kolob Canyons Visitor Center: 8 am – 12 pm and 1 pm – 5 pm. All visitors must stop to show a pass or pay the entrance fee. The Kolob wilderness desk is closed until further notice; get wilderness permits in Zion Canyon.", ["zion-hours", "zion-kolob"], None),
     C("Kolob Canyons Road may close in winter for snow or ice (light snow is forecast Monday and Monday night), and pedestrians may not walk the road during plowing.", ["zion-kolob", "nws"], "caution"),
     C("Personal vehicles are allowed on Kolob Canyons Scenic Drive year-round.", ["zion-hours"], "open"),
   ],
   "risks": [
     R("Cold, exposed wilderness trails", "NWS forecast for Kolob: light snow Monday into Monday night (breezy, low 19°F), then sunny and cold Tuesday–Wednesday (highs 24–28°F, lows 12–13°F) before warming to 37–47°F Thursday through Sunday. These are designated wilderness trails with few people around to help.", ["nws", "zion-kolob"], "cold"),
     R("Flash floods in narrow canyons", "Know the forecast before entering any narrow canyon and have a plan to reach high ground.", ["zion-safety"], "weather"),
   ],
   "prep": [
     ("Pay or show a pass at the visitor center", "Required for all visitors."),
     ("Get wilderness permits in Zion Canyon", "The Kolob desk is closed."),
     ("Download GOES before leaving I-15", "Offline guidance for remote trails."),
   ],
   "cta_reason": "Remote wilderness, cold weather and flash-flood canyons. Get GOES before you leave I-15 so its offline guidance comes with you.",
  },
 ],
})
