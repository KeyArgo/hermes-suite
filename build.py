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
        "accent": "#67d4ff",
        "category": "Observability & Replay",
        "seo_title": "Omniscience — Local Debugger, Trace Viewer & Replay for Hermes Agent",
        "tagline": "Watch your Hermes agent live on an execution map, then scrub back to the exact step where a run broke.",
        "edge": "Unlike cloud tracers, nothing leaves your machine: zero accounts, metadata-only SQLite, and deterministic offline replay.",
        "problem": "Long agent loops fail quietly. Scrolling raw terminal logs or shipping private prompts to a third-party SaaS dashboard is slow and exposes your data.",
        "solution": "Omniscience records sanitized metadata into a local SQLite database and renders a live React Flow graph of every turn, model call, tool, and subagent — with a time scrubber that replays any recorded run step by step.",
        "repo": "https://github.com/KeyArgo/hermes-omniscience",
        "image": "banners/omniscience-banner.png",
        "screenshots": [
            "https://raw.githubusercontent.com/KeyArgo/hermes-omniscience/e78ab9fc2ddc0347446629fe4c4faef024c8d0e6/docs/screenshots/hero.png",
            "https://raw.githubusercontent.com/KeyArgo/hermes-omniscience/e78ab9fc2ddc0347446629fe4c4faef024c8d0e6/docs/img/window-map.png",
        ],
        "tests": "1,400+ tests",
        "platforms": "Windows · macOS · Linux",
        "telemetry": "None (metadata-only SQLite on 127.0.0.1)",
        "features": [
            "Live execution graph of sessions, turns, model requests, tool calls, helper agents, and GAP markers",
            "Deterministic step-by-step replay scrubber — rebuilds the exact graph at any step without re-running the agent",
            "Plain-English failure briefings, latency breakdown, token/cache usage tables, and /omni chat commands",
            "Strict privacy boundary: prompts, arguments, outputs, headers, and credentials are never written to disk",
            "Includes a built-in --demo mode so you can inspect the viewer in 10 seconds with synthetic data",
        ],
        "privacy": "Recorder makes zero network calls. The viewer binds 127.0.0.1 behind a per-launch key and opens the recording read-only.",
    },
    {
        "slug": "revamp",
        "id": "revamp",
        "title": "REVamp",
        "accent": "#8ef7c8",
        "category": "Desktop Media",
        "seo_title": "REVamp — Winamp-Style Music, Audiobook & Radio Player for Hermes Desktop",
        "tagline": "Classic Winamp inside Hermes Desktop — local music, audiobooks, internet radio, .wsz skins, and MilkDrop.",
        "edge": "Full classic Winamp skin support (Skin Museum), synced lyrics, agent DJ controls, and direct playback of your Music Studio library.",
        "problem": "Coding alongside an AI agent usually means juggling bloated web players, subscriptions, and browser tabs that your agent cannot see or control.",
        "solution": "REVamp brings a fast, local Winamp-style player right into Hermes Desktop with real .wsz skins, MilkDrop visuals, audiobooks, Radio Browser stations, and agent tools so Hermes can queue tracks or play your own Music Studio renders.",
        "repo": "https://github.com/KeyArgo/hermes-revamp",
        "image": "banners/revamp-banner.png",
        "screenshots": [
            "https://raw.githubusercontent.com/KeyArgo/hermes-revamp/ba151786747978995799017316992def3fa96fe8/assets/screenshots/full-player.png",
        ],
        "tests": "1,071+ tests",
        "platforms": "Windows · macOS · Linux",
        "telemetry": "None (local playback; opt-in Radio Browser / lyrics)",
        "features": [
            "Classic Winamp layout with .wsz skin loading from the Skin Museum and custom playlists",
            "Local MP3/FLAC music libraries, audiobook resume, internet radio, and synchronized lyrics",
            "MilkDrop visualizer plus a live credential-masked agent-activity ticker",
            "Directly reads your Music Studio library so newly rendered tracks play in one click",
            "Agent tools: revamp_player, revamp_library, revamp_playlist, revamp_radio",
        ],
        "privacy": "Serves a token-protected loopback API on 127.0.0.1. No accounts, no telemetry, and no stored passwords.",
    },
    {
        "slug": "aura",
        "id": "aura",
        "title": "Aura",
        "accent": "#ffb347",
        "category": "Film & Visualizer",
        "seo_title": "Aura — YouTube Film Pane & 140-Preset MilkDrop Visualizer for Hermes Desktop",
        "tagline": "Dock a film, lecture, or playlist beside your work — or let 140 MilkDrop WebGL presets breathe with your speakers.",
        "edge": "Listens to system loopback only (never your microphone), requires zero accounts, and reacts to your agent's live moods.",
        "problem": "Keeping a lecture, documentary, or ambient visualizer beside your work usually eats half a monitor or demands browser logins and extensions.",
        "solution": "Aura adds a docked right-hand theatre pane, a full Aura page, and a floating watch window inside Hermes Desktop — playing YouTube videos, playlists, direct MP4/WebM links, internet radio, and 140 Butterchurn/MilkDrop presets.",
        "repo": "https://github.com/KeyArgo/hermes-aura",
        "image": "banners/aura-banner.png",
        "screenshots": [
            "https://raw.githubusercontent.com/KeyArgo/hermes-aura/6b72d2a32b68cf233cebbd4e65b4c3a6657cc476/assets/visualiser-skylight.jpg",
            "https://raw.githubusercontent.com/KeyArgo/hermes-aura/6b72d2a32b68cf233cebbd4e65b4c3a6657cc476/assets/visualiser-spiral-movement.jpg",
        ],
        "tests": "621 tests",
        "platforms": "Windows · Linux (macOS via BlackHole)",
        "telemetry": "None (system loopback only, never microphone)",
        "features": [
            "One player across three surfaces: docked Right panel, full Aura page, or floating pop-out window",
            "YouTube videos, public/unlisted playlists (with auto-skip), direct MP4/WebM streams, and internet radio",
            "Per-film playback resume keyed by URL so switching sources never loses your place",
            "140 audio-reactive MilkDrop / Butterchurn WebGL presets driven by system loopback",
            "Live agent mood reactions for thinking, tools, approvals, errors, and streaming",
        ],
        "privacy": "Audio is captured from system loopback only — never the microphone — and analysed in memory with zero recording or uploads.",
    },
    {
        "slug": "music-studio",
        "id": "hermes-music-studio",
        "title": "Music Studio",
        "accent": "#ff66d9",
        "category": "Creative Studio",
        "seo_title": "Music Studio — Local AI Music Generator & Songwriting Studio for Hermes Agent",
        "tagline": "Describe a song. Hermes drafts lyrics and style with you, renders on your own hardware, and checks the take.",
        "edge": "Nothing renders until you approve; runs locally on ACE-Step 1.5 or MiniMax Music 3 via ComfyUI with no subscription lock-in.",
        "problem": "Cloud music generators burn credits on blind guesses, lock your library behind subscriptions, and give your AI agent zero workflow control.",
        "solution": "Music Studio pairs collaborative lyric and style drafting with a detached local render worker. Approve the brief, render on ACE-Step 1.5 or ComfyUI/MiniMax, verify the output, and send finished tracks straight to REVamp.",
        "repo": "https://github.com/KeyArgo/hermes-music-studio",
        "image": "banners/music-studio-banner.png",
        "screenshots": [
            "https://raw.githubusercontent.com/KeyArgo/hermes-music-studio/00bddcc548fcfb9ec0d38487f39347a02634b46e/docs/screenshots/hero.png",
            "https://raw.githubusercontent.com/KeyArgo/hermes-music-studio/00bddcc548fcfb9ec0d38487f39347a02634b46e/docs/screenshots/library.png",
            "https://raw.githubusercontent.com/KeyArgo/hermes-music-studio/00bddcc548fcfb9ec0d38487f39347a02634b46e/docs/screenshots/player.png",
        ],
        "tests": "3-OS CI verified",
        "platforms": "Windows · macOS · Linux",
        "telemetry": "None (talks only to render hosts you configure)",
        "features": [
            "Simple and Custom songwriting modes: Hermes drafts lyrics, structure, and style prompts with you",
            "Explicit approval gate before any GPU render begins",
            "Detached worker supports local/remote ACE-Step 1.5 (including section repaint) and MiniMax Music 3 via ComfyUI",
            "Built-in take library, waveform player, and verification against your song brief",
            "Seamless handoff to REVamp so your generated tracks live alongside your local music",
        ],
        "privacy": "Writes drafts and takes to its own local folder and talks only to render endpoints you configure. No telemetry.",
    },
    {
        "slug": "hail-hermes",
        "id": "hail-hermes",
        "title": "Hail Hermes",
        "accent": "#ff7a59",
        "category": "Voice & Watch",
        "seo_title": "Hail Hermes — Push-to-Talk Voice Assistant & Wear OS Watch Companion for Hermes",
        "tagline": "Talk to your Hermes agent out loud — in the Desktop voice panel, or from a Wear OS watch paired in 4 digits.",
        "edge": "Real local-network watch pairing (no cloud relay), auto-reconnects on drops, and works in Desktop even without a watch.",
        "problem": "Stepping away from your keyboard shouldn't disconnect you from a running agent — and most voice bridges require cloud relays or third-party accounts.",
        "solution": "Hail Hermes adds a push-to-talk voice panel right in Hermes Desktop plus a Wear OS / Galaxy Watch companion over your local Wi-Fi. Approve a 4-digit pairing code on your PC and switch sessions, characters, voices, and models from your wrist.",
        "repo": "https://github.com/KeyArgo/hail-hermes",
        "image": "banners/hail-hermes-banner.png",
        "screenshots": [
            "https://raw.githubusercontent.com/KeyArgo/hail-hermes/d64f83319728319c2a325d2255bc254870c66a12/assets/screenshots/01-talk.png",
            "https://raw.githubusercontent.com/KeyArgo/hail-hermes/d64f83319728319c2a325d2255bc254870c66a12/assets/screenshots/02-sessions.png",
            "https://raw.githubusercontent.com/KeyArgo/hail-hermes/d64f83319728319c2a325d2255bc254870c66a12/assets/screenshots/05-topology.png",
        ],
        "tests": "483 tests",
        "platforms": "Windows · Linux · Wear OS",
        "telemetry": "None (local loopback / LAN only)",
        "features": [
            "Push-to-talk Desktop voice panel with spoken replies and animated face synced to real audio",
            "Wear OS / Galaxy Watch companion paired with a manual 4-digit code on your computer",
            "Automatic reconnection after hub restarts or Wi-Fi hiccups",
            "Switch character, voice, model, and session directly from the wrist",
            "Agent tools: device_notify, device_say, device_haptic, device_battery",
        ],
        "privacy": "Runs on local loopback or LAN only with explicit 4-digit approval and zero automatic pairing. Reads no credential files.",
    },
    {
        "slug": "game-center",
        "id": "hermes-gameshelf",
        "title": "Game Center",
        "accent": "#5ff0d0",
        "category": "Games & Arena",
        "seo_title": "Game Center — Chess, Go, Sea Battle & Board Games Inside Hermes Desktop",
        "tagline": "Eleven real board and card games inside Hermes Desktop — each with its own rules engine and referee.",
        "edge": "Models cannot hallucinate illegal moves: the referee validates every turn, and you can play solo, 2-player, vs. Hermes, or opt-in online.",
        "problem": "Playing chess or board games with an LLM in plain chat breaks down in five turns because models lose track of board state and invent illegal moves.",
        "solution": "Game Center ships real rules engines and an active referee for 11+ games (chess, go, checkers, connect four, reversi, gomoku, hex, breakthrough, sea battle, blackjack, slots). Challenge built-in AI tiers, a friend, your Hermes model via games_play, or an opt-in online lobby.",
        "repo": "https://github.com/KeyArgo/hermes-game-center",
        "image": "banners/game-center-banner.png",
        "screenshots": [
            "https://raw.githubusercontent.com/KeyArgo/hermes-game-center/bd98769be0e1f779ea36331340df2b5252eecf7b/screenshots/game-center-home.png",
            "https://raw.githubusercontent.com/KeyArgo/hermes-game-center/bd98769be0e1f779ea36331340df2b5252eecf7b/screenshots/chess-in-play.png",
            "https://raw.githubusercontent.com/KeyArgo/hermes-game-center/bd98769be0e1f779ea36331340df2b5252eecf7b/screenshots/referee-refusal.png",
        ],
        "tests": "3-OS CI verified",
        "platforms": "Windows · macOS · Linux",
        "telemetry": "None (offline by default; online lobby opt-in)",
        "features": [
            "11+ curated games ready on first run: chess, go, checkers, connect four, reversi, gomoku, hex, breakthrough, sea battle, blackjack, slots",
            "Real rules engine + active referee that refuses and logs illegal moves from any AI",
            "Play solo vs. 4 built-in computer levels, local 2-player, or your own Hermes model",
            "Opt-in online multiplayer lobby (games.hermesnet.xyz) — completely off until you enable it",
            "Extensible game.json plugin format so anyone can drop in new games",
        ],
        "privacy": "Local play makes zero network calls. Online play and match alerts stay off until you explicitly turn them on in the dock.",
    },
]

def nav_html(active_slug: str) -> str:
    items = [f'<a href="index.html" class="{"active" if active_slug == "index" else ""}">All 6</a>']
    for p in PLUGINS:
        cls = "active" if p["slug"] == active_slug else ""
        items.append(f'<a href="{p["slug"]}.html" class="{cls}">{html.escape(p["title"])}</a>')
    return f"""<header class="nav"><div class="wrap inner">
  <a class="brand" href="index.html"><span class="brand-dot"></span>InovinLabs <span>Hermes Suite</span></a>
  <nav class="links">{"".join(items)}</nav>
</div></header>"""

JS_BUNDLE = """<script>
function copyCmd(btn, text) {
  navigator.clipboard.writeText(text).then(() => {
    const prev = btn.textContent;
    btn.textContent = "Copied!";
    setTimeout(() => { btn.textContent = prev; }, 1400);
  });
}
function selectPack(packId) {
  const cmds = {
    all: "hermes plugins install omniscience && hermes plugins install revamp && hermes plugins install aura && hermes plugins install hermes-music-studio && hermes plugins install hail-hermes && hermes plugins install hermes-gameshelf",
    dev: "hermes plugins install omniscience",
    media: "hermes plugins install revamp && hermes plugins install aura && hermes plugins install hermes-music-studio",
    voice: "hermes plugins install hail-hermes && hermes plugins install hermes-gameshelf"
  };
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.toggle("active", b.dataset.pack === packId));
  const code = document.getElementById("pack-cmd");
  const btn = document.getElementById("pack-copy");
  if (code && btn && cmds[packId]) {
    code.textContent = cmds[packId];
    btn.onclick = () => copyCmd(btn, cmds[packId]);
  }
}
</script>"""

def render_index() -> str:
    cards = []
    trust_rows = []
    for p in PLUGINS:
        cmd = f"hermes plugins install {p['id']}"
        cards.append(f"""<article class="card" style="--card-accent:{p['accent']}">
  <a href="{p['slug']}.html"><img class="thumb" src="{p['image']}" alt="{html.escape(p['title'])} banner" loading="lazy"/></a>
  <div class="body">
    <div class="card-top">
      <h2><a href="{p['slug']}.html">{html.escape(p['title'])}</a></h2>
      <span class="badge">{html.escape(p['category'])}</span>
    </div>
    <p>{html.escape(p['tagline'])}</p>
    <div class="edge">{html.escape(p['edge'])}</div>
    <div class="cmd-bar">
      <code>{html.escape(cmd)}</code>
      <button class="btn sm" onclick="copyCmd(this, '{cmd}')">Copy</button>
    </div>
    <div class="actions">
      <a href="{p['slug']}.html"><strong>Explore {html.escape(p['title'])} →</strong></a>
      <span class="meta-pill">{html.escape(p['tests'])} · <a href="https://hermes-agent.nousresearch.com/marketplace/{p['id']}" target="_blank" rel="noopener">Marketplace</a> · <a href="{p['repo']}" target="_blank" rel="noopener">GitHub</a></span>
    </div>
  </div>
</article>""")
        trust_rows.append(f"""<tr>
  <td><strong><a href="{p['slug']}.html">{html.escape(p['title'])}</a></strong></td>
  <td class="ok">Live in official catalog</td>
  <td>{html.escape(p['tests'])}</td>
  <td>{html.escape(p['platforms'])}</td>
  <td>{html.escape(p['telemetry'])}</td>
</tr>""")

    all_cmd = " && ".join(f"hermes plugins install {p['id']}" for p in PLUGINS)
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>InovinLabs Suite for Hermes Desktop — 6 Official Catalog Plugins</title>
<meta name="description" content="Turn Hermes Desktop into a complete local-first workspace. Six official-catalog plugins: Omniscience, REVamp, Aura, Music Studio, Hail Hermes, and Game Center. Zero cloud accounts, zero telemetry."/>
<meta property="og:title" content="InovinLabs Suite for Hermes Desktop — 6 Official Catalog Plugins"/>
<meta property="og:description" content="Debug runs offline, play Winamp + MilkDrop, generate local music, talk from a Wear OS watch, and play refereed board games inside Hermes Desktop."/>
<meta property="og:image" content="{SITE_URL}/banners/omniscience-banner.png"/>
<link rel="stylesheet" href="styles.css"/>
</head><body>
{nav_html("index")}
<main class="wrap">
  <section class="hero">
    <span class="eyebrow">● All 6 plugins live in the <a href="https://hermes-agent.nousresearch.com/marketplace/by/keyargo" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline">official Nous Hermes Marketplace</a></span>
    <h1>Turn Hermes Desktop into a <span class="grad">complete local-first workspace.</span></h1>
    <p class="lead">Debug agent runs with offline step-by-step replay, spin local music with classic Winamp skins and 140 MilkDrop presets, render songs on your own GPU, talk from a Galaxy Watch, and challenge your agent to refereed chess — with zero cloud accounts and zero telemetry.</p>

    <div class="proof-bar">
      <div class="proof-item"><div class="proof-num">6 / 6</div><div class="proof-lbl">Live in official Nous catalog</div></div>
      <div class="proof-item"><div class="proof-num">3,500+</div><div class="proof-lbl">Automated Python &amp; UI tests</div></div>
      <div class="proof-item"><div class="proof-num">0</div><div class="proof-lbl">Cloud accounts or subscriptions</div></div>
      <div class="proof-item"><div class="proof-num">0 B</div><div class="proof-lbl">Telemetry leaving your machine</div></div>
    </div>

    <div class="install-panel">
      <div class="tabs">
        <button class="tab-btn active" data-pack="all" onclick="selectPack('all')">Install All 6</button>
        <button class="tab-btn" data-pack="dev" onclick="selectPack('dev')">Dev Debugger</button>
        <button class="tab-btn" data-pack="media" onclick="selectPack('media')">Media &amp; Music Pack</button>
        <button class="tab-btn" data-pack="voice" onclick="selectPack('voice')">Voice &amp; Games</button>
      </div>
      <div class="cmd-row">
        <code id="pack-cmd">{html.escape(all_cmd)}</code>
        <button id="pack-copy" class="btn primary" onclick="copyCmd(this, '{all_cmd}')">Copy command</button>
      </div>
    </div>
  </section>

  <div class="section-head">
    <div class="section-kicker">The Suite</div>
    <h2 class="section-title">Six purpose-built Desktop plugins, one unified standard</h2>
    <p class="section-sub">Install one or install all six. Every plugin ships with real Hermes Desktop UI, explicit privacy disclosures, and MIT-licensed source code.</p>
  </div>
  <section class="grid">{"".join(cards)}</section>

  <div class="section-head">
    <div class="section-kicker">Better Together</div>
    <h2 class="section-title">Workflows no single plugin can offer</h2>
    <p class="section-sub">Each plugin works great on its own — and unlocks new loops when paired across the suite.</p>
  </div>
  <section class="flow-grid">
    <div class="flow-card">
      <div class="flow-chain">Music Studio → REVamp → Aura</div>
      <h3>Create, play, and visualize — 100% local</h3>
      <p>Draft lyrics and render a full song on your own GPU in Music Studio, queue it automatically in REVamp with a classic .wsz skin, and watch Aura's 140 MilkDrop presets react to your speakers in real time.</p>
    </div>
    <div class="flow-card">
      <div class="flow-chain">Omniscience + Hail Hermes</div>
      <h3>Steer from your wrist, audit every step</h3>
      <p>Kick off a task from your Galaxy Watch via Hail Hermes over local Wi-Fi, then inspect the exact execution graph and scrub through every model call and tool invocation offline in Omniscience.</p>
    </div>
    <div class="flow-card">
      <div class="flow-chain">Game Center + Aura</div>
      <h3>Refereed AI matches beside your stream</h3>
      <p>Dock a lecture or film in Aura's side pane while challenging your own Hermes model to chess, go, or sea battle — with a rules engine that catches and rejects illegal moves.</p>
    </div>
  </section>

  <div class="section-head">
    <div class="section-kicker">Why Local-First Wins</div>
    <h2 class="section-title">InovinLabs Suite vs. typical cloud-backed plugins</h2>
  </div>
  <div class="table-wrap">
    <table class="trust-table">
      <thead><tr><th>What matters</th><th>InovinLabs Hermes Suite</th><th>Typical SaaS / Cloud-pipe plugins</th></tr></thead>
      <tbody>
        <tr><td><strong>Setup time</strong></td><td class="ok">One CLI command — works immediately</td><td>Create account, grab API keys, configure endpoints</td></tr>
        <tr><td><strong>Your prompts &amp; audio</strong></td><td class="ok">Stays on your machine (loopback / local SQLite)</td><td>Shipped to third-party servers by default</td></tr>
        <tr><td><strong>Interface</strong></td><td class="ok">Native Hermes Desktop panels, maps &amp; players</td><td>Headless exporter — jump to an external web dashboard</td></tr>
        <tr><td><strong>Offline resilience</strong></td><td class="ok">Full local playback, replay, voice &amp; games offline</td><td>Dead or degraded whenever the cloud backend drops</td></tr>
      </tbody>
    </table>
  </div>

  <div class="section-head">
    <div class="section-kicker">Transparency</div>
    <h2 class="section-title">InovinLabs Trust Card</h2>
    <p class="section-sub">Every claim verified in the official Nous catalog disclosures and public CI runs.</p>
  </div>
  <div class="table-wrap">
    <table class="trust-table">
      <thead><tr><th>Plugin</th><th>Catalog Status</th><th>Test Coverage</th><th>Platforms</th><th>Telemetry / Network Posture</th></tr></thead>
      <tbody>{"".join(trust_rows)}</tbody>
    </table>
  </div>

  <div class="section-head">
    <div class="section-kicker">Quick Answers</div>
    <h2 class="section-title">FAQ</h2>
  </div>
  <section class="faq">
    <details><summary>Do I need any cloud accounts, subscriptions, or API keys?</summary><p>No. All six plugins work out of the box with zero InovinLabs accounts and zero subscriptions. Optional features (like Game Center's online lobby or remote Music Studio render servers) stay off until you turn them on.</p></details>
    <details><summary>Does Omniscience store my prompts or tool outputs?</summary><p>Never. Omniscience records sanitized metadata only (IDs, timestamps, durations, model/provider names, token counts, statuses, tool names, and character lengths) into a local SQLite file. Prompts, conversation text, arguments, outputs, and credentials are never stored.</p></details>
    <details><summary>Can I install just one plugin instead of the whole suite?</summary><p>Yes. Every plugin is an independent entry in the official Nous catalog. Install just the one you want with <code>hermes plugins install &lt;name&gt;</code>, or install several together.</p></details>
    <details><summary>How do I find all six inside Hermes CLI?</summary><p>Run <code>hermes plugins search inovinlabs</code> (once catalog metadata syncs) or install directly by ID: <code>omniscience</code>, <code>revamp</code>, <code>aura</code>, <code>hermes-music-studio</code>, <code>hail-hermes</code>, and <code>hermes-gameshelf</code>.</p></details>
  </section>
</main>
<footer class="wrap"><div class="foot-inner">
  <div>Built by <a href="https://github.com/KeyArgo">KeyArgo</a> · InovinLabs · MIT Licensed</div>
  <div>Independent community suite for <a href="https://github.com/NousResearch/hermes-agent">NousResearch/hermes-agent</a> (not affiliated with Nous Research).</div>
</div></footer>
{JS_BUNDLE}
</body></html>"""

def render_plugin(p: dict) -> str:
    cmd = f"hermes plugins install {p['id']}"
    feats = "".join(f"<li>{html.escape(f)}</li>" for f in p["features"])
    shots = "".join(f'<img src="{s}" alt="{html.escape(p["title"])} screenshot" loading="lazy"/>' for s in p["screenshots"])
    others = []
    for o in PLUGINS:
        if o["slug"] == p["slug"]:
            continue
        ocmd = f"hermes plugins install {o['id']}"
        others.append(f"""<article class="card" style="--card-accent:{o['accent']}">
  <a href="{o['slug']}.html"><img class="thumb" src="{o['image']}" alt="{html.escape(o['title'])} banner" loading="lazy"/></a>
  <div class="body">
    <div class="card-top">
      <h2><a href="{o['slug']}.html">{html.escape(o['title'])}</a></h2>
      <span class="badge">{html.escape(o['category'])}</span>
    </div>
    <p>{html.escape(o['tagline'])}</p>
    <div class="cmd-bar">
      <code>{html.escape(ocmd)}</code>
      <button class="btn sm" onclick="copyCmd(this, '{ocmd}')">Copy</button>
    </div>
  </div>
</article>""")

    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(p['seo_title'])}</title>
<meta name="description" content="{html.escape(p['tagline'])} {html.escape(p['edge'])}"/>
<meta property="og:title" content="{html.escape(p['seo_title'])}"/>
<meta property="og:description" content="{html.escape(p['tagline'])}"/>
<meta property="og:image" content="{SITE_URL}/{p['image']}"/>
<link rel="stylesheet" href="styles.css"/>
<style>:root {{ --accent: {p['accent']}; }}</style>
</head><body>
{nav_html(p["slug"])}
<main class="wrap">
  <section class="hero">
    <span class="eyebrow">● Official Nous Catalog · {html.escape(p['category'])} · {html.escape(p['tests'])}</span>
    <h1>{html.escape(p['title'])}</h1>
    <p class="lead">{html.escape(p['tagline'])}</p>
    <div class="install-panel">
      <div class="cmd-row">
        <code>{html.escape(cmd)}</code>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button class="btn primary" onclick="copyCmd(this, '{cmd}')">Copy install command</button>
          <a class="btn" href="https://hermes-agent.nousresearch.com/marketplace/{p['id']}" target="_blank" rel="noopener">Hermes Marketplace ↗</a>
          <a class="btn" href="{p['repo']}" target="_blank" rel="noopener">View on GitHub ★</a>
        </div>
      </div>
    </div>
  </section>

  <img class="hero-shot" src="{p['image']}" alt="{html.escape(p['title'])} banner"/>

  <section class="two-col">
    <div class="panel">
      <h3>Why it exists</h3>
      <p style="color:var(--ink-muted);margin:0">{html.escape(p['problem'])}</p>
    </div>
    <div class="panel">
      <h3>How {html.escape(p['title'])} solves it</h3>
      <p style="color:var(--ink-muted);margin:0">{html.escape(p['solution'])}</p>
    </div>
  </section>

  <section class="two-col">
    <div class="panel">
      <h3>Key capabilities</h3>
      <ul>{feats}</ul>
    </div>
    <div class="panel">
      <h3>Privacy &amp; verification</h3>
      <p style="color:var(--ink-muted);margin:0 0 14px">{html.escape(p['privacy'])}</p>
      <p style="margin:0;color:var(--ink-muted)">
        <strong style="color:var(--ink)">Verification:</strong> {html.escape(p['tests'])}<br/>
        <strong style="color:var(--ink)">Platforms:</strong> {html.escape(p['platforms'])}<br/>
        <strong style="color:var(--ink)">Telemetry:</strong> {html.escape(p['telemetry'])}
      </p>
    </div>
  </section>

  <div class="section-head">
    <div class="section-kicker">Inside {html.escape(p['title'])}</div>
    <h2 class="section-title">Real product screenshots</h2>
  </div>
  <section class="shot-grid">{shots}</section>

  <div class="section-head">
    <div class="section-kicker">InovinLabs Hermes Suite</div>
    <h2 class="section-title">More official-catalog plugins from InovinLabs</h2>
  </div>
  <section class="grid">{"".join(others)}</section>
</main>
<footer class="wrap"><div class="foot-inner">
  <div><a href="index.html">← Back to InovinLabs Hermes Suite</a> · <a href="{p['repo']}">Source on GitHub</a> · MIT License</div>
  <div>Independent community plugin for Hermes Agent (not affiliated with Nous Research).</div>
</div></footer>
{JS_BUNDLE}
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
    print(f"Built {len(urls)} upgraded pages in {OUT}")

if __name__ == "__main__":
    main()
