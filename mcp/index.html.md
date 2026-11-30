# GOES Health MCP server (v0.3.0)

> Ask Claude or ChatGPT before you head out. A free, read-only remote MCP server for U.S. outdoor conditions and safety.

HTML version: https://parks.goes.health/mcp/

- **Server URL:** https://goes-mcp.goes-health.workers.dev/mcp (Streamable HTTP, no authentication)
- **Server card:** https://goes-mcp.goes-health.workers.dev/mcp/server-card
- **MCP Registry:** `health.goes/goes-mcp`

## Setup

### Claude (custom connector)
1. Open https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=GOES%20Health&connectorUrl=https%3A%2F%2Fgoes-mcp.goes-health.workers.dev%2Fmcp, or in Claude go to Customize → Connectors → Add → Add custom connector.
2. Name `GOES Health`, URL `https://goes-mcp.goes-health.workers.dev/mcp`.
3. Leave authentication off (no sign-in), then Add.
4. Turn GOES Health on in a chat and ask an outdoor question.

Claude Code: `claude mcp add --transport http goes-health https://goes-mcp.goes-health.workers.dev/mcp`

### ChatGPT
1. Open GOES Health in ChatGPT: https://chatgpt.com/plugins/plugin_asdk_app_6af8cbdee4e88191a8d42d090f00cf59 and connect it.
2. Ask an outdoor question, or pick GOES Health from the tools menu.
3. Developer mode: create a connector with the same server URL and no authentication.

## Tools (all read-only)

### National parks (ParkReady)
- **`list_parks`** (List covered parks): Lists the U.S. national parks and entrances ParkReady covers this week, with each entrance's status. Inputs: None.
- **`get_park_conditions`** (Park entrance conditions this week): This week's entrance and road status, NPS alerts and closures, an NWS forecast snapshot, seasonal hazards with what to do, and a prep checklist, each with its official source link. If a park isn't covered, it says so and points to the official NPS conditions page instead of guessing. Inputs: park (name, NPS code or slug); entrance (optional).

### Live weather
- **`get_nws_forecast_and_alerts`** (NWS forecast and alerts for a U.S. point): Active National Weather Service alerts (for example heat, winter storm, flash flood, red flag) and the next forecast periods for a latitude and longitude, straight from api.weather.gov, with the NWS forecast page link. Values are quoted as NWS publishes them. Inputs: latitude, longitude; periods (optional, 1–14).

### Family skiing (SkiReady)
- **`list_ski_cold_guides`** (List SkiReady parent guides): Lists SkiReady cold-safety guides for families skiing with kids about 2 to 10 (frostnip and frostbite, hypothermia, wind chill, altitude and more), each with a quick answer, plus the resorts that have live cold checks. Inputs: None.
- **`get_ski_cold_guide`** (Get one SkiReady guide): One parent guide in depth: quick answers, a parent FAQ, CDC, AAP, NWS and Wilderness Medical Society sources, and the link to the full text. Educational, not a diagnosis. Inputs: slug or phrase, e.g. frostbite-kids-skiing or “hypothermia”.
- **`get_ski_resort_conditions`** (Kids' cold check at a family ski resort): For covered resorts (Breckenridge, Keystone, Vail, Beaver Creek, Steamboat, Park City, Palisades Tahoe, Stowe): current temperature and wind, the lowest NWS wind chill in the next 48 hours with a kids' cold band, active NWS alerts, forecast periods and the nearest hospital. If a resort isn't covered, it says so. Inputs: resort (name or slug).

### Outdoor work (HeatReady)
- **`list_heat_guides`** (List HeatReady crew guides): Lists city-by-trade heat-safety guides for outdoor crews (construction, roofing, landscaping, utilities, agriculture, delivery, film and events, oil and gas), with optional city and industry filters. Inputs: city (optional); industry (optional).
- **`get_heat_guide`** (Get one HeatReady guide): A full crew guide: a printable checklist (water, shade, rest, acclimatization, buddy checks, emergency steps), heat triggers, a local regulatory note and OSHA and NIOSH sources. General guidance, not legal advice. Inputs: slug, e.g. houston-roofing (a city + trade phrase also works).

### Outdoor safety
- **`get_outdoor_safety_guidance`** (Official outdoor safety pointers): Official guidance links from CDC, NWS, NPS, EPA, OSHA and the Red Cross for heat, cold and hypothermia, altitude, lightning, flash floods, wildfire smoke, UV, bears and wildlife, ticks, hiking prep and preparedness training, plus when to call 911. Educational pointers, not a diagnosis, and never medication or dosing advice. Inputs: topic (one of 11, e.g. altitude, lightning, cold_hypothermia).

### GOES app
- **`get_goes_app_info`** (GOES app: what works offline): What the GOES app does offline (how-to guides, prevention tips, location-based conditions indicators) and its App Store and Google Play links, for trips where cell signal drops. Inputs: None.

## Example prompts

1. "We're driving into Zion through the East Entrance this weekend. What should we know?" → `get_park_conditions`
2. "Which national parks and entrances does GOES cover this week?" → `list_parks`
3. "Any weather alerts at 36.0544, -112.1401 for tomorrow's hike?" → `get_nws_forecast_and_alerts`
4. "Open the SkiReady frostbite guide for kids and give me the early signs." → `get_ski_cold_guide`
5. "Taking my 5- and 8-year-old skiing at Breckenridge next week. How cold is too cold?" → `get_ski_resort_conditions`, `list_ski_cold_guides`
6. "I run a roofing crew in Houston. Give me a heat plan for this week." → `list_heat_guides`, `get_heat_guide`
7. "Backpacking in the Sierra where there's no signal. What should I prepare for altitude and lightning, and is there an app that works offline?" → `get_outdoor_safety_guidance`, `get_goes_app_info`

## Privacy and safety

It's read-only and needs no account. It doesn't ask for your name, email address or any login.

When your assistant calls a tool, GOES receives only the inputs that tool needs, such as a park, ski resort, safety topic, city, trade, or a latitude and longitude, plus standard request information such as IP address, time of request and the type of client. GOES doesn't receive your conversation or information from your assistant account, and the server doesn't ask for health information about you or your family.

We use this only to answer the request, to operate, secure and debug the server, and to measure aggregate usage. Request logs are kept for 30 days and then deleted. We don't use it to build profiles or for advertising, and we don't sell it. For weather requests, the latitude and longitude are sent to the National Weather Service (api.weather.gov).

Details: section 11 of our privacy policy, "GOES MCP Server and AI Assistants": https://goes.health/privacy-policy#mcp. You can stop at any time by disconnecting GOES Health in your assistant's settings. The server can't book, buy, post or change anything.

**In an emergency, call 911.** GOES provides general guidance and official-source pointers, not emergency response, diagnosis or medical care. It never gives medication or dosing advice.

GOES, ParkReady, SkiReady and HeatReady are not affiliated with or endorsed by the National Park Service, the National Weather Service or any ski resort. Founded by wilderness medicine doctors.

Questions about the MCP server or its data: api@goes.health
