#!/usr/bin/env python3
"""Generate the InovinLabs Hermes Suite static site (zero dependencies)."""
from pathlib import Path
import html

SITE_URL = "https://keyargo.github.io/hermes-suite"
OUT = Path(__file__).parent

PLUGINS = [
    {
        "slug": "omniscience",
        "id": "omniscience",
        "title": "Omniscience",
        "category": "Observability & Replay",
        "seo_title": "Omniscience — Local Debugger, Trace Viewer & Replay for Hermes Agent",
        "tagline": "Local LLM tracing, agent observability, and live execution graph for Hermes Agent.",
        "summary": "Watch every session, turn, model request, tool call, subagent, token usage, and latency on a live canvas, rewind recorded runs with deterministic timeline replay, and read plain-English failure briefings.",
        "repo": "https://github.com/KeyArgo/hermes-omniscience",
        "image": "https://raw.githubusercontent.com/KeyArgo/hermes-omniscience/e78ab9fc2ddc0347446629fe4c4faef024c8d0e6/docs/screenshots/hero.png",
        "tests": "1,400+ tests",
        "telemetry": "None (metadata-only local SQLite)",
        "features": [
            "Live React Flow execution graph of sessions, turns, model calls, tools, and subagents",
            "Deterministic step-by-step timeline replay scrubber without re-running anything",
            "Plain-English failure briefings, latency breakdown, and /omni chat commands",
            "Metadata-only SQLite storage on 127.0.0.1: prompts, arguments, and outputs are never stored",
        ],
        "privacy": "Recorder makes zero network calls. Viewer binds 127.0.0.1 with a per-launch key and opens the database read-only.",
    },
    {
        "slug": "revamp",
        "id": "revamp",
        "title": "REVamp",
        "category": "Desktop Media",
        "seo_title": "REVamp — Winamp-Style Music, Audiobook & Radio Player for Hermes Desktop",
        "tagline": "Winamp-style music player for local files, audiobooks, and internet radio in Hermes Desktop.",
        "summary": "Play local audio libraries, audiobooks, and internet radio right inside Hermes Desktop with MilkDrop visualizer, classic .wsz skins, playlists, synchronized lyrics, and Music Studio library playback.",
        "repo": "https://github.com/KeyArgo/hermes-revamp",
        "image": "https://raw.githubusercontent.com/KeyArgo/hermes-revamp/ba151786747978995799017316992def3fa96fe8/assets/social-card.png",
        "tests": "1,071+ tests",
        "telemetry": "None (local playback, optional Radio Browser / lyrics)",
        "features": [
            "Classic Winamp layout with .wsz skin support, playlists, and synchronized lyrics",
            "MilkDrop visualizer and live agent-activity ticker inside Hermes Desktop",
            "Scans local music folders and plays Music Studio takes directly",
            "Full agent tool control: revamp_player, revamp_library, revamp_playlist, revamp_radio",
        ],
        "privacy": "Runs a token-protected loopback API on 127.0.0.1. No accounts, no telemetry, no stored passwords.",
    },
    {
        "slug": "aura",
        "id": "aura",
        "title": "Aura",
        "category": "Desktop Media",
        "seo_title": "Aura — YouTube Film Pane & MilkDrop Music Visualizer for Hermes Desktop",
        "tagline": "YouTube video player, direct MP4/WebM film pane, internet radio, and MilkDrop / Butterchurn visualizer.",
        "summary": "Watch YouTube videos, lectures, playlists, or direct MP4/WebM streams in the Right panel, on the Aura page, or in a floating watch window, paired with 140 audio-reactive WebGL visualizer presets and live agent moods.",
        "repo": "https://github.com/KeyArgo/hermes-aura",
        "image": "https://raw.githubusercontent.com/KeyArgo/hermes-aura/6b72d2a32b68cf233cebbd4e65b4c3a6657cc476/assets/visualiser-tokamak-witchery.jpg",
        "tests": "CI verified",
        "telemetry": "None (system loopback only, never microphone)",
        "features": [
            "140 MilkDrop / Butterchurn WebGL presets driven by system loopback audio",
            "YouTube keyless search, playlists, direct MP4/WebM playback, and internet radio",
            "Live agent mood reactions for thinking, tools, approvals, errors, and streaming",
            "Right panel, full Aura page, or floating watch window",
        ],
        "privacy": "Audio comes from system loopback only, never the microphone, and is analysed in memory. No account or uploads.",
    },
    {
        "slug": "music-studio",
        "id": "hermes-music-studio",
        "title": "Music Studio",
        "category": "Creative Studio",
        "seo_title": "Music Studio — Local AI Music Generator & Songwriting Studio for Hermes Agent",
        "tagline": "AI music generator and songwriting studio for Hermes Agent (text-to-music).",
        "summary": "Describe a song and Hermes drafts lyrics and style with you, renders nothing until you approve, then makes a real take on ACE-Step 1.5 (local or remote server) or MiniMax Music 3 through ComfyUI and verifies the result.",
        "repo": "https://github.com/KeyArgo/hermes-music-studio",
        "image": "https://raw.githubusercontent.com/KeyArgo/hermes-music-studio/00bddcc548fcfb9ec0d38487f39347a02634b46e/assets/catalog/banner.png",
        "tests": "CI verified",
        "telemetry": "None (renders on your chosen local/remote engine)",
        "features": [
            "Collaborative lyrics and style drafting with explicit approval before rendering",
            "Detached local worker for ACE-Step 1.5 or MiniMax Music 3 via ComfyUI",
            "Built-in take library, player, and verification against your song brief",
            "Plays straight into REVamp when both plugins are installed",
        ],
        "privacy": "Talks only to render addresses you configure. No telemetry and no forced cloud subscription.",
    },
    {
        "slug": "hail-hermes",
        "id": "hail-hermes",
        "title": "Hail Hermes",
        "category": "Voice & Watch",
        "seo_title": "Hail Hermes — Push-to-Talk Voice Assistant & Wear OS Watch Companion for Hermes",
        "tagline": "Push-to-talk voice assistant (STT & TTS) for Hermes Desktop and Wear OS smartwatches.",
        "summary": "Talk to your Hermes agent out loud in a desktop voice panel or from a Wear OS watch (including Galaxy Watch) paired in four digits over your local network. Replies are spoken aloud and sessions resolve to folders on disk.",
        "repo": "https://github.com/KeyArgo/hail-hermes",
        "image": "https://raw.githubusercontent.com/KeyArgo/hail-hermes/d64f83319728319c2a325d2255bc254870c66a12/assets/screenshots/01-talk.png",
        "tests": "483 tests",
        "telemetry": "None (local network only, 4-digit pairing)",
        "features": [
            "Desktop voice panel with push-to-talk and spoken replies (no hardware required)",
            "Wear OS / Galaxy Watch companion with 4-digit code approval on your computer",
            "Auto-reconnects after hub restarts or network drops",
            "Switch character, voice, model, and session directly from the wrist",
        ],
        "privacy": "Runs on local loopback or LAN only, with manual 4-digit pairing approval and no automatic approval path.",
    },
    {
        "slug": "game-center",
        "id": "hermes-gameshelf",
        "title": "Game Center",
        "category": "Games & Arena",
        "seo_title": "Game Center — Chess, Go, Card & Board Games Inside Hermes Desktop",
        "tagline": "Playable board and card games inside Hermes Desktop with a rules engine and referee.",
        "summary": "Play chess, go, checkers, connect four, reversi, gomoku, hex, breakthrough, sea battle, blackjack, and slots — solo vs. built-in AI opponents, local multiplayer, your own Hermes model, or opt-in online multiplayer.",
        "repo": "https://github.com/KeyArgo/hermes-game-center",
        "image": "https://raw.githubusercontent.com/KeyArgo/hermes-game-center/bd98769be0e1f779ea36331340df2b5252eecf7b/screenshots/game-center-home.png",
        "tests": "CI verified",
        "telemetry": "None (local play offline; online lobby opt-in)",
        "features": [
            "11+ curated board and card games ready on first run",
            "Real rules engine and referee that refuses illegal moves from humans or AI",
            "Play solo vs. 4 computer tiers, local 2-player, or your Hermes model via games_play",
            "Opt-in online multiplayer lobby and extensible game.json plugin format",
        ],
        "privacy": "Local play makes zero network calls. Online play is off until you turn it on in the Game Center dock.",
    },
]

def nav_html(active_slug: str) -> str:
    items = [f'<a href="index.html" class="{"active" if active_slug == "index" else ""}">Suite</a>']
    for p in PLUGINS:
        cls = "active" if p["slug"] == active_slug else ""
        items.append(f'<a href="{p["slug"]}.html" class="{cls}">{html.escape(p["title"])}</a>')
    return f"""<header class="nav"><div class="wrap inner">
  <a class="brand" href="index.html">InovinLabs <span>Hermes Suite</span></a>
  <nav class="links">{"".join(items)}</nav>
</div></header>"""

COPY_JS = """<script>
function copyCmd(btn, text) {
  navigator.clipboard.writeText(text).then(() => {
    const prev = btn.textContent;
    btn.textContent = "Copied";
    setTimeout(() => { btn.textContent = prev; }, 1400);
  });
}
</script>"""

def render_index() -> str:
    cards = []
    rows = []
    for p in PLUGINS:
        cmd = f"hermes plugins install {p['id']}"
        cards.append(f"""<article class="card">
  <a href="{p['slug']}.html"><img class="thumb" src="{p['image']}" alt="{html.escape(p['title'])} screenshot" loading="lazy"/></a>
  <div class="body">
    <div class="card-top">
      <h2><a href="{p['slug']}.html">{html.escape(p['title'])}</a></h2>
      <span class="badge">{html.escape(p['category'])}</span>
    </div>
    <p>{html.escape(p['tagline'])}</p>
    <div class="cmd">{html.escape(cmd)}</div>
    <div class="actions">
      <a href="{p['slug']}.html">Guide &amp; details →</a>
      <a href="{p['repo']}" target="_blank" rel="noopener">GitHub</a>
    </div>
  </div>
</article>""")
        rows.append(f"""<tr>
  <td><strong><a href="{p['slug']}.html">{html.escape(p['title'])}</a></strong></td>
  <td class="ok">Live in official catalog</td>
  <td>{html.escape(p['tests'])}</td>
  <td>{html.escape(p['telemetry'])}</td>
</tr>""")

    all_cmd = " && ".join(f"hermes plugins install {p['id']}" for p in PLUGINS)
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>InovinLabs Suite for Hermes Agent — 6 Local-First Official Catalog Plugins</title>
<meta name="description" content="Six official-catalog, local-first plugins for Hermes Desktop: Omniscience (debugger & replay), REVamp (Winamp player), Aura (visualizer), Music Studio, Hail Hermes (voice & watch), and Game Center."/>
<link rel="stylesheet" href="styles.css"/>
</head><body>
{nav_html("index")}
<main class="wrap">
  <section class="hero">
    <span class="eyebrow">All 6 live in the official Nous Hermes Plugin Catalog</span>
    <h1>The local-first plugin suite for Hermes Desktop.</h1>
    <p class="lead">Debug agent runs with offline replay, play music with Winamp skins and MilkDrop visuals, generate songs locally, talk from a Wear OS watch, and play refereed board games — with zero cloud accounts and zero telemetry.</p>
    <div class="install-box">
      <code>hermes plugins install omniscience</code>
      <button class="btn primary" onclick="copyCmd(this, '{all_cmd}')">Copy install-all command</button>
    </div>
  </section>

  <h2 class="section-title">All 6 Official Catalog Plugins</h2>
  <section class="grid">{"".join(cards)}</section>

  <h2 class="section-title">InovinLabs Trust Card</h2>
  <table class="trust-table">
    <thead><tr><th>Plugin</th><th>Catalog Status</th><th>Verification</th><th>Telemetry / Data Leaving Machine</th></tr></thead>
    <tbody>{"".join(rows)}</tbody>
  </table>
</main>
<footer class="wrap">Built by <a href="https://github.com/KeyArgo">KeyArgo</a> · InovinLabs · MIT Licensed · For <a href="https://github.com/NousResearch/hermes-agent">NousResearch/hermes-agent</a>.</footer>
{COPY_JS}
</body></html>"""

def render_plugin(p: dict) -> str:
    cmd = f"hermes plugins install {p['id']}"
    feats = "".join(f"<li>{html.escape(f)}</li>" for f in p["features"])
    others = []
    for o in PLUGINS:
        if o["slug"] == p["slug"]:
            continue
        others.append(f"""<div class="panel">
  <h3><a href="{o['slug']}.html">{html.escape(o['title'])}</a></h3>
  <p style="color:var(--ink-muted);margin:0 0 10px;font-size:0.9rem">{html.escape(o['tagline'])}</p>
  <code style="font-size:0.8rem">hermes plugins install {o['id']}</code>
</div>""")
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(p['seo_title'])}</title>
<meta name="description" content="{html.escape(p['summary'])}"/>
<link rel="stylesheet" href="styles.css"/>
</head><body>
{nav_html(p["slug"])}
<main class="wrap">
  <section class="hero">
    <span class="eyebrow">Official Hermes Plugin Catalog · {html.escape(p['category'])}</span>
    <h1>{html.escape(p['title'])}</h1>
    <p class="lead">{html.escape(p['summary'])}</p>
    <div class="install-box">
      <code>{html.escape(cmd)}</code>
      <button class="btn primary" onclick="copyCmd(this, '{cmd}')">Copy</button>
      <a class="btn" href="{p['repo']}" target="_blank" rel="noopener">GitHub Repo</a>
    </div>
  </section>

  <img class="hero-shot" src="{p['image']}" alt="{html.escape(p['title'])} screenshot"/>

  <section class="two-col">
    <div class="panel">
      <h3>What it does</h3>
      <ul>{feats}</ul>
    </div>
    <div class="panel">
      <h3>Privacy &amp; trust</h3>
      <p style="color:var(--ink-muted);margin:0 0 12px">{html.escape(p['privacy'])}</p>
      <p style="margin:0"><strong>Verification:</strong> {html.escape(p['tests'])}<br/><strong>Telemetry:</strong> {html.escape(p['telemetry'])}</p>
    </div>
  </section>

  <h2 class="section-title">More from the InovinLabs Hermes Suite</h2>
  <section class="grid">{"".join(others)}</section>
</main>
<footer class="wrap"><a href="index.html">← Back to InovinLabs Hermes Suite</a> · <a href="{p['repo']}">Source on GitHub</a> · MIT License</footer>
{COPY_JS}
</body></html>"""

def main() -> None:
    (OUT / "index.html").write_text(render_index(), encoding="utf-8")
    urls = [f"{SITE_URL}/"]
    for p in PLUGINS:
        (OUT / f"{p['slug']}.html").write_text(render_plugin(p), encoding="utf-8")
        urls.append(f"{SITE_URL}/{p['slug']}.html")
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(urls)} pages in {OUT}")

if __name__ == "__main__":
    main()
