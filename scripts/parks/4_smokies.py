src("grsm-seasonal", "Smokies seasonal road schedule (2027 season)", "https://www.nps.gov/grsm/planyourvisit/seasonalroads.htm")
src("grsm-cond", "Smokies current conditions & trail closures", "https://www.nps.gov/grsm/planyourvisit/conditions.htm")
src("grsm-temp", "Smokies current road, facility & trail closures (updated Dec 16, 2026)", "https://www.nps.gov/grsm/planyourvisit/temproadclose.htm")
src("grsm-hours", "Smokies operating hours & seasons", "https://www.nps.gov/grsm/planyourvisit/hours.htm")
src("grsm-bears", "Smokies black bears", "https://www.nps.gov/grsm/learn/nature/black-bears.htm")
src("grsm-fall", "News release: View elk and black bears safely this fall (Sep 14, 2026)", "https://www.nps.gov/grsm/learn/news/great-smoky-mountains-national-park-reminds-visitors-to-view-elk-and-black-bears-safely-this-fall.htm")
src("grsm-elk", "News release: Approaching elk is dangerous and illegal (Oct 7, 2026)", "https://www.nps.gov/grsm/learn/news/great-smoky-mountains-national-park-reminds-visitors-approaching-elk-is-both-dangerous-and-illegal.htm")
src("grsm-bullhead", "News release: Bullhead Trail reopens (Nov 19, 2026)", "https://www.nps.gov/grsm/learn/news/great-smoky-mountains-national-park-reopens-rehabilitated-bullhead-trail.htm")
src("grsm-directions", "Smokies directions & GPS warning", "https://www.nps.gov/grsm/planyourvisit/directions.htm")

PARKS.append({
 "slug": "great-smoky-mountains", "code": "grsm", "name": "Great Smoky Mountains National Park", "short": "Great Smoky Mountains",
 "state": "TN · NC",
 "tagline": "US-441/Newfound Gap Road is temporarily closed for snow and ice; Forge Creek Road closes for the season Dec 31.",
 "summary": "NPS reports that Newfound Gap Road (US-441), between Gatlinburg and Cherokee, is closed due to snow and ice (alert dated Dec 28). Little River Road and Laurel Creek Road are primary roads that are open 24/7 year-round, weather permitting. Seasonal secondary roads — including Kuwohi Road, Roaring Fork Motor Nature Trail, Little Greenbrier Road, Heintooga Ridge Road, Parson Branch Road and Rich Mountain Road — are closed for the season, along with Straight Fork, the one-way section of Balsam Mountain Road, and Park Headquarters Road (water/wastewater work). Forge Creek Road in Cades Cove closes Dec 31 and is scheduled to reopen Mar 5, 2027. The park is open 24 hours a day, 365 days a year, and NPS lists visitor centers as open year-round with Christmas Day as the exception. NWS forecasts snow showers on the Tennessee side Tuesday, sunny weather Wednesday and Thursday, chances of rain and snow showers Friday and Saturday, and mostly sunny to partly cloudy skies Sunday (lowland highs 39–56°F). There's no entrance fee, but any vehicle parked longer than 15 minutes needs a parking tag ($5 daily, $15 weekly, $40 annual).",
 "summary_sources": ["grsm-hours", "grsm-alerts", "grsm-seasonal", "grsm-cond", "grsm-bullhead", "nps-api", "nws"],
 "cta_reason": "Black bears, elk near Cherokee, wet cold that leads to hypothermia, and mountain roads where GPS and signal both fail. GOES works offline.",
 "fees": "No entrance fee. A parking tag is required for any vehicle parked more than 15 minutes: daily $5, weekly $15, annual $40. America the Beautiful passes are not accepted in place of a tag.",
 "fees_sources": ["grsm-alerts", "grsm-fees"],
 "closed": [
   {"name": "Newfound Gap Road (US-441)", "note": "Temporarily closed due to snow and ice, per NPS's Dec 28 alert. Check NPS alerts before driving between Gatlinburg and Cherokee.", "sources": ["grsm-alerts"]},
   {"name": "Seasonal secondary roads", "note": "Kuwohi Road, Heintooga Ridge Road, Parson Branch Road and Rich Mountain Road are closed for the season, and Roaring Fork Motor Nature Trail and Little Greenbrier Road's 2026 seasons ended Nov 29. Straight Fork and the one-way section of Balsam Mountain Road are closed. Park Headquarters Road is closed for water and wastewater work.", "sources": ["grsm-alerts", "grsm-seasonal"]},
 ],
 "park_risks": [
   R("Black bears", "Over the last 10 years the Smokies averaged 339 reported negative human–bear encounters a year. Bears can still be active in mild winter weather and show up near roadsides. Approaching within 50 yards (150 ft) is illegal. If a black bear attacks and isn't after your food, fight back; don't play dead.", ["grsm-bears", "grsm-fall"], "bears"),
   R("Elk", "It's illegal to approach elk within 25 yards (75 ft). Give elk plenty of space around Oconaluftee and Cataloochee, and obey any posted closures.", ["grsm-fall", "grsm-elk"], "wildlife"),
   R("Wet cold and fast-changing mountain weather", "Temperatures can vary 10–20°F between base and summit, and clear skies lower down don't guarantee the same up high. This week Newfound Gap is forecast with patchy fog Monday night and Tuesday, a chance of light snow Tuesday (low 19°F Tuesday night), sunny weather Wednesday and Thursday, more chances of light snow Friday and Saturday, and highs 29–46°F overall; wet clothes plus wind on a ridge can chill you fast.", ["nps-api", "nws"], "cold"),
   R("GPS and no signal", "NPS warns that GPS units may send drivers the wrong way on one-way roads or to dead ends, and points mobile users to offline maps for areas without cell service.", ["grsm-directions"], "weather"),
 ],
 "entrances": [
  {
   "slug": "gatlinburg-entrance", "name": "Gatlinburg Entrance (Sugarlands)", "gateway": "Gatlinburg, TN (US-441)", "nws": "grsm-gatlinburg", "status": "limited",
   "status_label": "Limited — US-441 closed for snow and ice",
   "intro": "The Gatlinburg entrance on US-441 leads to Sugarlands Visitor Center and then up Newfound Gap Road over the crest to North Carolina. It's one of the park's three main entrances.",
   "conditions": [
     C("Newfound Gap Road (US-441) is closed due to snow and ice, per NPS's Dec 28 alert. NWS forecast at Newfound Gap: patchy fog Monday night and Tuesday, a chance of light snow Tuesday (high 29°F, low 19°F Tuesday night), sunny Wednesday and Thursday, chances of light snow Friday and Saturday, then mostly sunny Sunday (high 46°F).", ["grsm-alerts", "nws"], "closed"),
     C("Kuwohi Road (formerly Clingmans Dome Road): closed for the season, per NPS.", ["grsm-alerts", "grsm-seasonal"], "closed"),
     C("Roaring Fork Motor Nature Trail: its 2026 season ran Apr 17 – Nov 29, per the NPS seasonal road schedule.", ["grsm-seasonal"], "closed"),
     C("Laurel Falls Trail is closed for rehabilitation (closed since Jan 2025); NPS anticipates reopening it sometime in 2027. Bullhead Trail, one of the routes to Mount Le Conte, reopened Nov 19 after rehabilitation.", ["grsm-cond", "grsm-temp", "grsm-bullhead"], "closed"),
     C("Park Headquarters Road is closed for Sugarlands water and wastewater work.", ["grsm-alerts"], "closed"),
     C("Parking tags are sold at the Gatlinburg Welcome Center, Sugarlands Visitor Center, and online.", ["grsm-fees", "grsm-cond"], None),
   ],
   "risks": [
     R("Cold, windy crest", "Gatlinburg highs run 40–56°F this week, while Newfound Gap drops to 19°F Tuesday night and stays below freezing Tuesday (high 29°F), with more chances of light snow Friday and Saturday. Bring a warm, windproof layer for the overlooks.", ["nws"], "cold"),
     R("Roadside bears", "Use pull-offs, get fully off the road, and stay 50 yards away. Never feed bears, and put trash in bear-proof containers.", ["grsm-fall", "grsm-bears"], "bears"),
     R("Snow showers Tuesday and short days", "This week in Gatlinburg: mostly cloudy Monday, snow showers likely Tuesday (high 40°F), sunny Wednesday and Thursday (highs 46–51°F), chances of rain and snow showers Friday and Saturday, then mostly sunny Sunday (high 56°F). Sunset comes early, so carry a light and a warm layer.", ["nws"], "cold"),
   ],
   "prep": [
     ("Buy a parking tag first", "Required for any stop over 15 minutes; buy online or at a visitor center."),
     ("Rain shell and warm, non-cotton layers", "Summit temps run 10–20°F colder than town, dropping to 19°F Tuesday night."),
     ("Check road status before crossing the crest", "NPS reports US-441 closed due to snow and ice as of Dec 28."),
     ("Download GOES in Gatlinburg", "Before the signal drops on the climb."),
   ],
   "cta_reason": "Roadside bears, a freezing crest and early sunsets. Download GOES in Gatlinburg so its offline hypothermia and wildlife guidance is ready.",
  },
  {
   "slug": "townsend-entrance", "name": "Townsend Entrance", "gateway": "Townsend, TN (TN-73)", "nws": "grsm-townsend", "status": "open",
   "status_label": "Open — Cades Cove & Little River",
   "intro": "The Townsend entrance on TN-73 is the 'quiet side' gateway to Little River Road, Laurel Creek Road and Cades Cove.",
   "conditions": [
     C("Little River Road and Laurel Creek Road: primary roads, open 24/7 year-round, weather permitting.", ["nps-api"], "open"),
     C("Cades Cove Loop Road: open sunrise to sunset daily, weather permitting.", ["grsm-seasonal"], "open"),
     C("Rich Mountain Road and Parson Branch Road (out of Cades Cove) are closed for the season. Forge Creek Road closes Dec 31 (subject to earlier closures for snow, ice or mud) and is scheduled to reopen Mar 5, 2027.", ["grsm-alerts", "grsm-seasonal"], "closed"),
     C("Parking tags are sold at The Great Smokies Welcome Center in Townsend, Cades Cove Visitor Center, the Tremont Institute store, and online. Cades Cove Campground is open year-round.", ["grsm-fees", "grsm-cond"], None),
   ],
   "risks": [
     R("Bear jams in Cades Cove", "Cades Cove is one of the park's best places to see bears, and one of the easiest places to get too close. Approaching within 50 yards is illegal. Use pull-offs and don't stop in the road.", ["grsm-fall", "grsm-bears"], "bears"),
     R("Early-week snow showers and freezing mornings", "NWS forecast for Townsend: cloudy Monday, rain and snow showers Tuesday (high 39°F, low 26°F Tuesday night), mostly sunny Wednesday and sunny Thursday, chances of rain and snow showers Friday and Saturday, then partly sunny Sunday (high 55°F).", ["nws"], "cold"),
     R("Little River's slick rocks", "Wet rocks and cold water make the Little River a fall and hypothermia risk. NPS links to USGS gauges for current flow.", ["grsm-cond"], "injury"),
   ],
   "prep": [
     ("Parking tag before Cades Cove", "Required for stops over 15 minutes; buy online or at a visitor center."),
     ("Time Cades Cove for daylight", "The loop is open sunrise to sunset."),
     ("Download GOES in Townsend", "Before you head up Little River Road."),
   ],
   "cta_reason": "Cades Cove bears, cold mornings and slick river rock. Download GOES in Townsend so its offline wildlife and cold-weather guidance travels with you.",
  },
  {
   "slug": "cherokee-entrance", "name": "Cherokee Entrance (Oconaluftee)", "gateway": "Cherokee, NC (US-441)", "nws": "grsm-cherokee", "status": "limited",
   "status_label": "Limited — US-441 closed for snow and ice",
   "intro": "The Cherokee entrance on US-441 in North Carolina leads to Oconaluftee Visitor Center and the Mountain Farm Museum, then north up Newfound Gap Road to the state line.",
   "conditions": [
     C("Newfound Gap Road (US-441): closed due to snow and ice, per NPS's Dec 28 alert. NWS forecasts patchy fog Monday night and Tuesday at Newfound Gap, a chance of light snow Tuesday, sunny weather Wednesday and Thursday, and more chances of light snow Friday and Saturday.", ["grsm-alerts", "nws"], "closed"),
     C("Heintooga Ridge Road (off the Blue Ridge Parkway) is closed for the season, and Straight Fork and the one-way section of Balsam Mountain Road are closed.", ["grsm-alerts", "grsm-seasonal"], "closed"),
     C("Kuwohi Road: closed for the season, per NPS.", ["grsm-alerts", "grsm-seasonal"], "closed"),
     C("Cataloochee Road: a year-round gravel road that may close for snow and ice.", ["grsm-seasonal"], None),
     C("Parking tags are sold at Oconaluftee Visitor Center and online.", ["grsm-fees", "grsm-cond"], None),
   ],
   "risks": [
     R("Elk in the Oconaluftee fields", "Stay at least 25 yards (75 ft) from elk; bulls can charge people, cars and pets. Follow posted closures and ranger instructions.", ["grsm-fall", "grsm-elk"], "wildlife"),
     R("Bears along US-441", "Black bears can still move across the park in mild winter weather. Never stop in the roadway to watch; use pull-offs.", ["grsm-fall"], "bears"),
     R("Morning fog and freezing nights", "NWS forecast for Cherokee: sunny Monday with patchy fog Monday night and Tuesday, mostly sunny Tuesday through Thursday (highs 42–52°F, lows 24–26°F Monday through Wednesday nights), a chance of light snow or rain Friday, Jan 1, and mostly sunny to partly cloudy skies Saturday and Sunday.", ["nws"], "cold"),
   ],
   "prep": [
     ("Bring binoculars", "25 yards from elk and 50 from bears is the law."),
     ("Check alerts before heading up", "US-441 is closed for snow and ice as of Dec 28; Kuwohi Road is closed for the season."),
     ("Download GOES in Cherokee", "Before the climb toward the state line."),
   ],
   "cta_reason": "Elk in the fields, bears by the road and cold nights. Download GOES in Cherokee so its offline wildlife and cold guidance is on your phone.",
  },
 ],
})
