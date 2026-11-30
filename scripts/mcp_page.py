"""GOES MCP server docs page: parks.goes.health/mcp/ (HTML + Markdown twin).

Human-readable documentation for the read-only GOES Health MCP server, used as the Documentation URL in the
Claude Connectors Directory and the ChatGPT app listing. Tool list mirrors /workspace/goes-mcp/src/core.js (v0.3.0, 10 tools).
Rules: no pricing/trial/promo text, no drug doses, no NPS/NWS/USFS/resort endorsement claims, no founder names.
"""
import html

e = html.escape
MCP_URL = "https://goes-mcp.goes-health.workers.dev/mcp"
SERVER_CARD = "https://goes-mcp.goes-health.workers.dev/mcp/server-card"
PRIVACY_URL = "https://goes.health/privacy-policy"
VERSION = "0.3.0"
PRIVACY_ANCHOR = PRIVACY_URL + "#mcp"   # section 11, "GOES MCP Server and AI Assistants" (Privacy Notice, Nov 29, 2026)
# Every claim below is taken from section 11 of the GOES Privacy Notice (Last Updated November 29, 2026). Don't add claims it doesn't make.
PRIVACY_PARAS = [
    "It's read-only and needs no account. It doesn't ask for your name, email address or any login.",
    "When your assistant calls a tool, GOES receives only the inputs that tool needs, such as a park, ski resort, safety topic, city, trade, or a latitude and longitude, plus standard request information such as IP address, time of request and the type of client. GOES doesn't receive your conversation or information from your assistant account, and the server doesn't ask for health information about you or your family.",
    "We use this only to answer the request, to operate, secure and debug the server, and to measure aggregate usage. Request logs are kept for 30 days and then deleted. We don't use it to build profiles or for advertising, and we don't sell it. For weather requests, the latitude and longitude are sent to the National Weather Service (api.weather.gov).",
]

# (group, name, title, plain description, inputs)
TOOLS = [
    ("National parks (ParkReady)", "list_parks", "List covered parks",
     "Lists the U.S. national parks and entrances ParkReady covers this week, with each entrance's status.", "None"),
    ("National parks (ParkReady)", "get_park_conditions", "Park entrance conditions this week",
     "This week's entrance and road status, NPS alerts and closures, an NWS forecast snapshot, seasonal hazards with what to do, "
     "and a prep checklist, each with its official source link. If a park isn't covered, it says so and points to the official "
     "NPS conditions page instead of guessing.", "park (name, NPS code or slug); entrance (optional)"),
    ("Live weather", "get_nws_forecast_and_alerts", "NWS forecast and alerts for a U.S. point",
     "Active National Weather Service alerts (for example heat, winter storm, flash flood, red flag) and the next forecast periods "
     "for a latitude and longitude, straight from api.weather.gov, with the NWS forecast page link. Values are quoted as NWS "
     "publishes them.", "latitude, longitude; periods (optional, 1–14)"),
    ("Family skiing (SkiReady)", "list_ski_cold_guides", "List SkiReady parent guides",
     "Lists SkiReady cold-safety guides for families skiing with kids about 2 to 10 (frostnip and frostbite, hypothermia, wind "
     "chill, altitude and more), each with a quick answer, plus the resorts that have live cold checks.", "None"),
    ("Family skiing (SkiReady)", "get_ski_cold_guide", "Get one SkiReady guide",
     "One parent guide in depth: quick answers, a parent FAQ, CDC, AAP, NWS and Wilderness Medical Society sources, and the link "
     "to the full text. Educational, not a diagnosis.", "slug or phrase, e.g. frostbite-kids-skiing or “hypothermia”"),
    ("Family skiing (SkiReady)", "get_ski_resort_conditions", "Kids' cold check at a family ski resort",
     "For covered resorts (Breckenridge, Keystone, Vail, Beaver Creek, Steamboat, Park City, Palisades Tahoe, Stowe): current "
     "temperature and wind, the lowest NWS wind chill in the next 48 hours with a kids' cold band, active NWS alerts, forecast "
     "periods and the nearest hospital. If a resort isn't covered, it says so.", "resort (name or slug)"),
    ("Outdoor work (HeatReady)", "list_heat_guides", "List HeatReady crew guides",
     "Lists city-by-trade heat-safety guides for outdoor crews (construction, roofing, landscaping, utilities, agriculture, "
     "delivery, film and events, oil and gas), with optional city and industry filters.", "city (optional); industry (optional)"),
    ("Outdoor work (HeatReady)", "get_heat_guide", "Get one HeatReady guide",
     "A full crew guide: a printable checklist (water, shade, rest, acclimatization, buddy checks, emergency steps), heat "
     "triggers, a local regulatory note and OSHA and NIOSH sources. General guidance, not legal advice.",
     "slug, e.g. houston-roofing (a city + trade phrase also works)"),
    ("Outdoor safety", "get_outdoor_safety_guidance", "Official outdoor safety pointers",
     "Official guidance links from CDC, NWS, NPS, EPA, OSHA and the Red Cross for heat, cold and hypothermia, altitude, lightning, "
     "flash floods, wildfire smoke, UV, bears and wildlife, ticks, hiking prep and preparedness training, plus when to call 911. "
     "Educational pointers, not a diagnosis, and never medication or dosing advice.",
     "topic (one of 11, e.g. altitude, lightning, cold_hypothermia)"),
    ("GOES app", "get_goes_app_info", "GOES app: what works offline",
     "What the GOES app does offline (how-to guides, prevention tips, location-based conditions indicators) and its App Store "
     "and Google Play links, for trips where cell signal drops.", "None"),
]

# Example prompts (also the Claude directory test prompts). Verified against the live server's tools 2026-11-29.
PROMPTS = [
    ("We're driving into Zion through the East Entrance this weekend. What should we know?", ["get_park_conditions"]),
    ("Which national parks and entrances does GOES cover this week?", ["list_parks"]),
    ("Any weather alerts at 36.0544, -112.1401 for tomorrow's hike?", ["get_nws_forecast_and_alerts"]),
    ("Open the SkiReady frostbite guide for kids and give me the early signs.", ["get_ski_cold_guide"]),
    ("Taking my 5- and 8-year-old skiing at Breckenridge next week. How cold is too cold?",
     ["get_ski_resort_conditions", "list_ski_cold_guides"]),
    ("I run a roofing crew in Houston. Give me a heat plan for this week.", ["list_heat_guides", "get_heat_guide"]),
    ("Backpacking in the Sierra where there's no signal. What should I prepare for altitude and lightning, and is there an app "
     "that works offline?", ["get_outdoor_safety_guidance", "get_goes_app_info"]),
]

CSS = """
  <style>
  .mcp-hero .lead{max-width:40rem}
  .mcp-hero .hero-stack > .lead{order:1}
  .mcp-cta{margin-bottom:.5rem}
  .mcp-url{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:1rem;background:var(--goes-white);border:1px solid var(--goes-cloud);border-left:5px solid var(--goes-teal);border-radius:10px;padding:.75rem .9rem;overflow-wrap:anywhere;word-break:break-all;color:var(--goes-charcoal);margin:.25rem 0 0}
  .mcp-url-label{font-weight:700;margin:1.1rem 0 0;font-size:1rem}
  .mcp-facts{display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0 0;padding:0;list-style:none}
  .mcp-facts li{background:var(--goes-white);border:1px solid var(--goes-cloud);border-radius:9999px;padding:.3rem .8rem;font-size:1rem;font-weight:600;color:var(--goes-charcoal)}
  .mcp-steps{padding-left:1.25rem;margin:.5rem 0 0}
  .mcp-steps li{margin:.45rem 0}
  .mcp-steps code,.tool-card code,.prompt-list code,.mcp-inline code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:1em;background:var(--park-teal-soft);border-radius:6px;padding:.05rem .35rem;overflow-wrap:anywhere}
  .tool-group{margin:1.5rem 0 .5rem;font-size:1.05rem;color:var(--park-forest);font-family:var(--font-display);letter-spacing:.1em;text-transform:uppercase}
  .tool-card h3{margin:0 0 .3rem;font-size:1.05rem}
  .tool-card .tool-name{display:inline-block;margin:0 0 .4rem}
  .tool-card p{margin:.3rem 0 0}
  .tool-card .tool-in{font-size:1rem;color:var(--goes-navy)}
  .prompt-list{padding-left:1.25rem}
  .prompt-list li{margin:.6rem 0}
  .prompt-list .uses{display:block;font-size:1rem;color:var(--goes-navy);margin-top:.15rem}
  .mcp-cta{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}
  .mcp-cta .btn{min-height:48px;display:inline-flex;align-items:center}
  .copy-btn{margin-top:.5rem;min-height:44px}
  .try-line{font-size:1rem;margin:.75rem 0 0;color:var(--goes-navy)}
  .try-line a{display:inline-flex;align-items:center;min-height:44px}
  .safety-box{background:#FDEDEC;border:1px solid var(--goes-coral);border-radius:10px;padding:.85rem 1rem;margin:1rem 0}
  .cta-band .app-links{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.9rem}
  </style>
  <script>document.addEventListener("click",function(ev){var b=ev.target.closest(".copy-btn");if(!b||!navigator.clipboard)return;navigator.clipboard.writeText(b.dataset.copy).then(function(){b.textContent="Copied";setTimeout(function(){b.textContent="Copy URL"},2000)})});</script>"""


def build(G):
    page, write, URLS, BASE = G["page"], G["write"], G["URLS"], G["BASE"]
    stores, set_campaign, GOES = G["stores"], G["set_campaign"], G["GOES"]
    CHATGPT_URL, CLAUDE_URL = G["CHATGPT_URL"], G["CLAUDE_URL"]
    agents = G["agents"]
    set_campaign("mcp")
    rel, path = "../", "mcp/index.html"
    URLS.append("mcp/")

    groups, cards = [], {}
    for g, n, t, d, i in TOOLS:
        if g not in cards:
            groups.append(g); cards[g] = []
        cards[g].append(f'<div class="card tool-card"><h3>{e(t)}</h3><code class="tool-name">{e(n)}</code>'
                        f'<p>{e(d)}</p><p class="tool-in"><strong>Inputs:</strong> {e(i)}</p></div>')
    tools_html = "".join(f'<h3 class="tool-group">{e(g)}</h3><div class="grid grid-2">{"".join(cards[g])}</div>' for g in groups)
    prompts_html = "".join(f'<li>“{e(q)}”<span class="uses">Uses {", ".join(f"<code>{e(t)}</code>" for t in ts)}</span></li>'
                           for q, ts in PROMPTS)

    body = f'''{CSS}
    <article>
      <section class="hero park-hero mcp-hero">
        <img class="hero-pattern" src="{rel}assets/brand/pattern/Pattern_TopRight.svg" alt="" aria-hidden="true">
        <div class="wrap-narrow hero-stack">
          <p class="kicker"><a href="{rel}index.html">ParkReady</a> / GOES in Claude and ChatGPT</p>
          <p class="eyebrow">GOES Health MCP server · v{VERSION}</p>
          <h1>Ask Claude or ChatGPT before you head out.</h1>
          <p class="lead">Connect GOES Health and your assistant can pull this week's national park conditions, live National Weather Service alerts, kids' cold checks at family ski resorts, crew heat plans and official safety guidance, each with a link to its source.</p>
          <p class="mcp-url-label">Server URL</p>
          <code class="mcp-url" id="mcp-url">{MCP_URL}</code>
          <button type="button" class="btn btn-secondary copy-btn" data-copy="{MCP_URL}">Copy URL</button>
          <ul class="mcp-facts" aria-label="At a glance"><li>Read-only</li><li>No account or sign-in</li><li>10 tools</li><li>Sources on every answer</li></ul>
          <div class="mcp-cta">
            <a class="btn btn-primary" href="{e(CLAUDE_URL)}" rel="noopener" data-cta="claude-mcp-top">Add GOES to Claude</a>
            <a class="btn btn-secondary" href="{e(CHATGPT_URL)}" rel="noopener" data-cta="chatgpt-mcp-top">Use GOES in ChatGPT</a>
          </div>
          <p class="try-line"><strong>Try asking:</strong> “Is it too cold for kids at Breckenridge tomorrow?” · “What should we know before driving into Zion this weekend?” <a href="#examples">More examples</a></p>
        </div>
      </section>

      <section class="section" id="setup">
        <div class="wrap-narrow">
          <p class="eyebrow">Setup</p>
          <h2>Connect in about a minute</h2>
          <h3>Claude (custom connector)</h3>
          <ol class="mcp-steps">
            <li>Open <a href="{e(CLAUDE_URL)}" rel="noopener" data-cta="claude-mcp-steps">this install link</a>, or in Claude go to <strong>Customize → Connectors → Add → Add custom connector</strong>.</li>
            <li>Name: <code>GOES Health</code>. URL: <code>{MCP_URL}</code>.</li>
            <li>Leave authentication off (no sign-in), then select <strong>Add</strong>.</li>
            <li>In a chat, turn GOES Health on from the tools menu and ask an outdoor question, such as one of the examples below.</li>
          </ol>
          <p class="mcp-inline">Claude Code: <code>claude mcp add --transport http goes-health {MCP_URL}</code></p>
          <h3>ChatGPT</h3>
          <ol class="mcp-steps">
            <li>Open <a href="{e(CHATGPT_URL)}" rel="noopener" data-cta="chatgpt-mcp-steps">GOES Health in ChatGPT</a> and connect it.</li>
            <li>Start a chat and ask an outdoor question. ChatGPT calls GOES when it helps, or you can pick GOES Health from the tools menu.</li>
            <li>Using developer mode instead? Create a connector with the same server URL and no authentication.</li>
          </ol>
          <h3>Other MCP clients</h3>
          <p>Any client that supports remote MCP over Streamable HTTP can use the server URL above with no authentication. Metadata: <a href="{SERVER_CARD}" rel="noopener">server card</a>. Also listed in the official MCP Registry as <code>health.goes/goes-mcp</code>.</p>
        </div>
      </section>

      <section class="section" id="tools">
        <div class="wrap">
          <p class="eyebrow">Tools</p>
          <h2>All 10 tools</h2>
          <p class="section-intro">Every tool is read-only and returns official source links (NPS, NWS, CDC, AAP, OSHA, NIOSH and others), plus the reminder that GOES gives general guidance, not emergency response.</p>
          {tools_html}
        </div>
      </section>

      <section class="section" id="examples">
        <div class="wrap-narrow">
          <p class="eyebrow">Try it</p>
          <h2>Example prompts</h2>
          <ol class="prompt-list">{prompts_html}</ol>
        </div>
      </section>

      <section class="section" id="privacy">
        <div class="wrap-narrow">
          <p class="eyebrow">Privacy and safety</p>
          <h2>Read-only, no account</h2>
          {"".join(f"<p>{e(x)}</p>" for x in PRIVACY_PARAS)}
          <p>Details: section 11 of our <a href="{PRIVACY_ANCHOR}" rel="noopener">privacy policy</a>, “GOES MCP Server and AI Assistants.” You can stop at any time by disconnecting GOES Health in your assistant's settings. The server can't book, buy, post or change anything.</p>
          <div class="safety-box"><p><strong>In an emergency, call 911.</strong> GOES provides general guidance and official-source pointers, not emergency response, diagnosis or medical care. It never gives medication or dosing advice.</p></div>
          <p class="rules-note">Follow official park rules, posted closures and ranger or ski patrol instructions. GOES, ParkReady, SkiReady and HeatReady are not affiliated with or endorsed by the National Park Service, the National Weather Service or any ski resort. HeatReady guides are general guidance, not legal advice.</p>
          <p>Questions about the MCP server or its data: <a href="mailto:api@goes.health">api@goes.health</a></p>
        </div>
      </section>

      <section class="section" id="get-goes">
        <div class="wrap-narrow">
          <div class="cta-band">
            <img class="goes-mark" src="{rel}assets/brand/logo/GOES_offwhite.svg" alt="GOES" width="90" height="28">
            <p class="partner-line">Confidence. Outdoors.</p>
            <h2>When signal drops, GOES steps in.</h2>
            <p class="reason">Your assistant helps you plan while you have coverage. The GOES app keeps how-to guides and prevention tips on your phone once the signal is gone. Founded by wilderness medicine doctors.</p>
            {stores(where="-mcp")}
          </div>
        </div>
      </section>

      <section class="section" id="sources">
        <div class="wrap-narrow">
          <p class="eyebrow">Sources</p>
          <h2>Where the data comes from</h2>
          <ul class="sources-list">
            <li><a href="https://www.weather.gov/documentation/services-web-api" rel="noopener">National Weather Service API (api.weather.gov), live</a></li>
            <li><a href="https://www.nps.gov/subjects/developer/api-documentation.htm" rel="noopener">NPS Data API and park conditions pages, via ParkReady</a></li>
            <li><a href="https://skiready.goes.health/" rel="noopener">SkiReady guides, citing CDC, AAP and NWS</a></li>
            <li><a href="https://heatready.goes.health/" rel="noopener">HeatReady guides, citing OSHA and NIOSH</a></li>
          </ul>
        </div>
      </section>
    </article>'''

    title = "GOES Health MCP server: use GOES in Claude and ChatGPT (setup, 10 tools, privacy)"
    desc = ("Connect the free, read-only GOES Health MCP server to Claude or ChatGPT: national park conditions, live NWS alerts, "
            "kids' ski cold checks, crew heat plans and official outdoor safety guidance. No account needed.")
    ld = ('\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"TechArticle","headline":"GOES Health MCP server",'
          f'"url":"{BASE}mcp/","about":"Read-only MCP server for outdoor conditions and safety","publisher":{{"@type":"Organization","name":"GOES Health","url":"https://goes.health/"}}}}</script>')
    html_out = page(rel, title, desc, "mcp/", body, active=None, extra_head=ld, weekbar=False)
    write(path, html_out)

    # Markdown twin (mcp/index.md + mcp/index.html.md)
    md = [f"# GOES Health MCP server (v{VERSION})", "",
          "> Ask Claude or ChatGPT before you head out. A free, read-only remote MCP server for U.S. outdoor conditions and safety.", "",
          f"HTML version: {BASE}mcp/", "",
          f"- **Server URL:** {MCP_URL} (Streamable HTTP, no authentication)",
          f"- **Server card:** {SERVER_CARD}",
          "- **MCP Registry:** `health.goes/goes-mcp`", "",
          "## Setup", "",
          "### Claude (custom connector)",
          f"1. Open {CLAUDE_URL}, or in Claude go to Customize → Connectors → Add → Add custom connector.",
          f"2. Name `GOES Health`, URL `{MCP_URL}`.",
          "3. Leave authentication off (no sign-in), then Add.",
          "4. Turn GOES Health on in a chat and ask an outdoor question.", "",
          f"Claude Code: `claude mcp add --transport http goes-health {MCP_URL}`", "",
          "### ChatGPT",
          f"1. Open GOES Health in ChatGPT: {CHATGPT_URL} and connect it.",
          "2. Ask an outdoor question, or pick GOES Health from the tools menu.",
          "3. Developer mode: create a connector with the same server URL and no authentication.", "",
          "## Tools (all read-only)", ""]
    for g in groups:
        md.append(f"### {g}")
        for gg, n, t, d, i in TOOLS:
            if gg == g:
                md.append(f"- **`{n}`** ({t}): {d} Inputs: {i}.")
        md.append("")
    md += ["## Example prompts", ""]
    md += [f"{k}. \"{q}\" → {', '.join(f'`{t}`' for t in ts)}" for k, (q, ts) in enumerate(PROMPTS, 1)]
    md += ["", "## Privacy and safety", "",
           *[x + "\n" for x in PRIVACY_PARAS],
           f"Details: section 11 of our privacy policy, \"GOES MCP Server and AI Assistants\": {PRIVACY_ANCHOR}. You can stop at any time by disconnecting GOES Health in your assistant's settings. The server can't book, buy, post or change anything.", "",
           "**In an emergency, call 911.** GOES provides general guidance and official-source pointers, not emergency response, diagnosis or medical care. It never gives medication or dosing advice.", "",
           "GOES, ParkReady, SkiReady and HeatReady are not affiliated with or endorsed by the National Park Service, the National Weather Service or any ski resort. Founded by wilderness medicine doctors.", "",
           "Questions about the MCP server or its data: api@goes.health", ""]
    text = "\n".join(md)
    write("mcp/index.md", text)
    write("mcp/index.html.md", text)
