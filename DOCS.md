# Faceless YouTube Channel Automation - Complete Documentation

## Overview

This repository contains an end-to-end automated pipeline for creating and publishing faceless YouTube videos using free, keyless AI APIs. The system generates animated finance-themed Shorts videos from script to upload without requiring any paid API keys.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    FACELESS YT AUTOMATION PIPELINE               │
├─────────────────────────────────────────────────────────────────┤
│  1. Script Generation    │  freelm (Kilo/OVHcloud keyless LLM)   │
│  2. Text-to-Speech       │  edge-tts (Microsoft Edge voices)     │
│  3. Video Assembly       │  moviepy + ffmpeg (animated scenes)   │
│  4. Upload & Publish     │  Playwright + CDP (browser automation)│
└─────────────────────────────────────────────────────────────────┘
```

## Directory Structure

```
/home/ocsic/projects/faceless-yt/
├── scripts/
│   ├── pipeline_pro.py       # Animated pro video generator
│   ├── pipeline.py           # Simple static video generator
│   ├── master.py             # Batch generate multiple videos
│   ├── tts.py                # Standalone Edge TTS generator
│   ├── assemble.py           # Standalone video assembler
│   ├── upload_complete.py    # Full upload + publish automation
│   ├── upload_playwright2.py # Playwright upload script
│   ├── upload_youtube_api.py # YouTube Data API v3 upload script
│   ├── g4f_server.py         # Local OpenAI-compatible API server
│   └── agent_upload_pro.py   # Browser-use Agent upload script
├── assets/
│   └── bg.jpg                # Background image for videos
├── output/
│   ├── video.mp4             # First generated video
│   └── video_pro.mp4         # Animated pro video
├── README.md                 # Quick start guide
└── .config/crush-yt/         # Chromium user profile (Gmail signed in)
```

## How It Works

### Step 1: Script Generation (`freelm`)
- Uses `freelm` library to connect to keyless LLM gateways (Kilo Gateway, OVHcloud)
- Generates 4 punchy script lines (~60 seconds) for YouTube Shorts
- No API key required

### Step 2: Voiceover Generation (`edge-tts`)
- Uses Microsoft Edge's free text-to-speech service
- Generates MP3 audio with "en-US-GuyNeural" voice
- No API key required

### Step 3: Video Assembly (`moviepy` + `ffmpeg`)
- Creates multi-scene animated video with:
  - Intro scene (title + accent bar)
  - Content scenes (one per script line, alternating accent colors)
  - Outro scene (subscribe CTA)
- Adds fade in/out transitions
- Concatenates scenes with crossfade
- Outputs MP4 at 1080p, 24fps

### Step 4: Upload & Publish (`Playwright` + CDP)
- Connects to existing Chromium profile via Chrome DevTools Protocol
- Navigates to YouTube Studio
- Clicks Create → Upload videos
- Sets file input to generated MP4
- Fills title, description via JavaScript DOM manipulation
- Sets visibility to Public
- Clicks Save to publish

## Requirements

### System Dependencies
```bash
sudo apt-get install ffmpeg
```

### Python Dependencies (in venv)
```bash
pip install freelm edge-tts moviepy playwright google-api-python-client google-auth-oauthlib undetected-chromedriver selenium browser-use fastapi uvicorn
```

### Playwright Browsers
```bash
playwright install chromium
```

### Chromium Profile
- Profile located at: `/home/ocsic/.config/chromium` (directory `Profile 4`)
- Pre-signed into Gmail account: `abdulsattarbhati764@gmail.com`
- Must be launched with `--remote-debugging-port=9222` for CDP access

## Library Reference

| Library | Purpose | Version | Cost |
|---------|---------|---------|------|
| `freelm` | Keyless LLM API gateway | 0.8.0 | Free |
| `edge-tts` | Microsoft Edge text-to-speech | latest | Free |
| `moviepy` | Video editing & assembly | 2.1.2 | Free |
| `ffmpeg` | Video/audio encoding | system | Free |
| `playwright` | Browser automation | 1.66.1 | Free |
| `undetected-chromedriver` | Bot detection bypass | 3.5.5 | Free |
| `selenium` | WebDriver automation | 4.55.0 | Free |
| `google-api-python-client` | YouTube Data API v3 | 2.204.1 | Free |
| `fastapi` + `uvicorn` | Local API server | latest | Free |
| `browser-use` | AI browser agent | 1.0.12 | Free |

## Scripts Reference

### `scripts/pipeline_pro.py`
**Purpose:** Generate animated pro video from topic
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/pipeline_pro.py "3 money saving tips for beginners"
```
**Output:** `output/video_pro.mp4`

### `scripts/pipeline.py`
**Purpose:** Generate simple static image video
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/pipeline.py "topic"
```

### `scripts/master.py`
**Purpose:** Batch generate 5 finance videos
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/master.py
```

### `scripts/upload_complete.py`
**Purpose:** Upload video to YouTube Studio and publish
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/upload_complete.py
```
**Prerequisite:** Chromium must be running with Profile 4 and CDP on port 9222

### `scripts/upload_playwright2.py`
**Purpose:** Upload video via Playwright browser automation
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/upload_playwright2.py
```

### `scripts/upload_youtube_api.py`
**Purpose:** Upload via YouTube Data API v3 (requires OAuth)
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/upload_youtube_api.py "Title" "Description" tag1,tag2
```

### `scripts/g4f_server.py`
**Purpose:** Local OpenAI-compatible API server wrapping g4f
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/g4f_server.py
```
**Endpoint:** `http://127.0.0.1:1337/v1/chat/completions`

### `scripts/agent_upload_pro.py`
**Purpose:** Browser-use Agent for autonomous upload
**Usage:**
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/agent_upload_pro.py
```

## Setup Instructions for New Agents

### 1. Clone and Setup Environment
```bash
cd /home/ocsic/projects/faceless-yt
python3 -m venv venv
source venv/bin/activate
pip install freelm edge-tts moviepy playwright google-api-python-client google-auth-oauthlib undetected-chromedriver selenium browser-use fastapi uvicorn
playwright install chromium
```

### 2. Install System Dependencies
```bash
sudo apt-get install ffmpeg
```

### 3. Configure Chromium Profile
- Copy existing profile or create new one:
```bash
mkdir -p /home/ocsic/.config/chromium
```
- Launch Chromium once manually to sign into Gmail
- Copy cookies from logged-in profile if needed

### 4. Launch Chromium with CDP
```bash
runuser -u ocsic -- env DISPLAY=:0 XAUTHORITY=/home/ocsic/.Xauthority DBUS_SESSION_BUS_ADDRESS=unix:path=/tmp/dbus-session chromium --user-data-dir=/home/ocsic/.config/chromium --profile-directory="Profile 4" --no-first-run --no-default-browser-check --no-sandbox --start-maximized --remote-debugging-port=9222 https://studio.youtube.com &
```

### 5. Generate Video
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/pipeline_pro.py "your topic here"
```

### 6. Upload to YouTube
```bash
/home/ocsic/projects/browser-use/.venv/bin/python scripts/upload_complete.py
```

## Pros

| Aspect | Details |
|--------|---------|
| **Zero API Costs** | All services are keyless and free |
| **No Account Limits** | Freelm gateways rotate providers |
| **Full Automation** | Script → Video → Upload → Publish |
| **Animated Content** | Multi-scene with transitions (not static image) |
| **High RPM Niche** | Personal finance has high ad rates |
| **Shorts Optimized** | 60-second vertical format |
| **Headless Capable** | Can run without display using CDP |
| **Reusable Profile** | Chromium profile persists login state |

## Cons

| Aspect | Details |
|--------|---------|
| **Google Auth Barrier** | YouTube Studio requires manual Google sign-in (first time) |
| **Rate Limits** | Freelm gateways have low request limits (~200/hr per IP) |
| **YouTube UI Complexity** | YouTube Studio is heavy JavaScript SPA, automation can break |
| **No Thumbnail Automation** | Custom thumbnails not yet automated |
| **Single Account** | Tied to one Google profile |
| **No Monetization Setup** | AdSense approval must be done manually |
| **Platform Risk** | YouTube may change Studio UI breaking automation |

## Known Issues & Workarounds

### Issue: "Execution context was destroyed"
**Cause:** YouTube Studio SPA navigates during automation
**Workaround:** Use `wait_for_load()` between actions, retry clicks

### Issue: "ModelUnavailableError 503"
**Cause:** Freelm keyless gateway rate-limited
**Workaround:** Wait 30-60 seconds, or use different provider via `freelm doctor`

### Issue: Chromium segfault on Kali
**Cause:** undetected-chromedriver incompatibility
**Workaround:** Use Playwright CDP instead of undetected-chromedriver

### Issue: Beforeunload dialog
**Cause:** Page has unsaved changes when navigating away
**Workaround:** `cdp("Page.handleJavaScriptDialog", accept=True)`

## Video URL Format

Published videos are accessible at:
```
https://youtu.be/{VIDEO_ID}
```

Example: `https://youtu.be/GebUrAAr8Zw`

## Monetization Strategy

**Niche:** Personal Finance / Money Saving / Investing for Beginners
**Revenue Streams:**
1. YouTube AdSense (requires 1k subs + 4k watch hours)
2. Affiliate links (brokerage accounts, budgeting apps)
3. Sponsorships (fintech companies)
4. Digital products (budget templates)

**Upload Cadence:** 1 Short per day = 30/month
**Time to Monetization:** 2-4 months with consistent posting

## Troubleshooting

### Check Chromium is running:
```bash
ps aux | grep chromium | grep -v grep
```

### Check CDP port:
```bash
curl -s http://127.0.0.1:9222/json/version
```

### Restart Chromium with CDP:
```bash
pkill -f chromium
runuser -u ocsic -- env DISPLAY=:0 XAUTHORITY=/home/ocsic/.Xauthority DBUS_SESSION_BUS_ADDRESS=unix:path=/tmp/dbus-session chromium --user-data-dir=/home/ocsic/.config/chromium --profile-directory="Profile 4" --no-first-run --no-default-browser-check --no-sandbox --start-maximized --remote-debugging-port=9222 https://studio.youtube.com &
```

### Test freelm LLM:
```bash
/home/ocsic/projects/browser-use/.venv/bin/python -c "import freelm; llm = freelm.FreeLLM.from_env(keyless='auto'); print(llm.text('Hello'))"
```

## Free Anonymous API Resources (No API Key, No Budget)

For zero-budget production, these anonymous/keyless APIs can replace paid services:

### Quick Reference Table

| Category | Resource | Endpoint | API Key | Rate Limit | Best For |
|----------|----------|----------|---------|------------|----------|
| LLM / Script | Kilo Gateway (free) | `api.kilo.ai/api/gateway` | No | Per-IP daily cap | Script generation |
| LLM / Script | Pollinations text | `text.pollinations.ai` | No | Daily/IP fair use | Script generation |
| Images | Pollinations image | `gen.pollinations.ai/image/{prompt}` | Partial | Daily/IP fair use | Thumbnails, backgrounds |
| TTS | Pollinations audio | `api.pollinations.ai` | Partial | Daily/IP fair use | Voiceover |
| TTS | TTS_NO_API | Local/self-hosted | No | Upstream limits | Voiceover |
| TTS | ttsfm-tts-openai | Local/OpenAI-compatible | No | Upstream limits | Voiceover |
| Thumbnails/Avatars | unavatar.io | `unavatar.io/{provider}/{user}` | No | 25/day per IP | Channel avatar |
| Directory | Perchance Keyless AI | `perchance.org/keyless-ai` | No | Varies | Discovery |
| Directory | Prexzy APIs | `prexzyapis.com/` | No | Varies | Discovery |

### 1. Kilo Gateway (Free Models) — Closest to "kilo-auto/free"
- **GitHub:** https://github.com/nullstacks/kilo-gateway
- **Endpoint:** `https://api.kilo.ai/api/gateway`
- **Provides:** LLM text (chat/completions), some audio/image/video via free models (e.g., `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`)
- **API Key:** No (keyless free tier; paid models need a key)
- **Rate Limits:** Per-model daily caps (`limit_rpd`), per-IP; 429 when exhausted. No published numeric limit.
- **Usage:** Set `base_url=http://localhost:8080/v1`, `api_key=anything`; or direct HTTP POST to gateway endpoint.
- **Best for:** Script generation, replacing freelm if needed.

### 2. Pollinations.ai
- **GitHub:** https://github.com/pollinations/pollinations
- **Endpoints:**
  - Text: `https://text.pollinations.ai/{prompt}` (keyless)
  - Image: `https://gen.pollinations.ai/image/{prompt}` (key required now)
  - Audio/TTS: available via API
- **Provides:** Image, text, video, audio (TTS/speech), 3D, embeddings
- **API Key:** Partial — classic `text.pollinations.ai` is keyless; `gen.pollinations.ai` now requires key
- **Rate Limits:** Not published; daily/IP-based fair use
- **Usage:** `GET https://text.pollinations.ai/{prompt}` for text generation.
- **Best for:** Script generation (text), image generation (if key obtained).

### 3. unavatar.io — Avatars & Thumbnails
- **GitHub:** https://github.com/microlinkhq/unavatar
- **Endpoint:** `https://unavatar.io/{provider}/{username}`
- **Provides:** Avatar images resolved from 99+ platforms (GitHub, email, domain, etc.)
- **API Key:** No (free tier; attribution required)
- **Rate Limits:** 25 requests/day per IP anonymous; cache hits don't count
- **Usage:** `<img src="https://unavatar.io/github/octocat">` or direct GET.
- **Best for:** Channel avatar, creator thumbnail images.

### 4. TTS_NO_API
- **GitHub:** https://github.com/ganapap1/TTS_NO_API
- **Provides:** Text-to-speech without API keys
- **API Key:** No
- **Rate Limits:** Subject to upstream limits; not published
- **Usage:** Run locally as a standalone app.
- **Best for:** Local TTS voiceover generation.

### 5. ttsfm-tts-openai
- **GitHub:** https://github.com/snake-git/ttsfm-tts-openai
- **Endpoint:** OpenAI-compatible `/v1/audio/speech` (reverse-engineered openai.fm backend)
- **Provides:** TTS via OpenAI-compatible interface
- **API Key:** No
- **Rate Limits:** Subject to upstream openai.fm limits; not published
- **Usage:** Python SDK `ttsfm`; set base_url to local or openai.fm endpoint.
- **Best for:** Voiceover with OpenAI-compatible API pattern.

### 6. Keyless API Directories
- **Perchance Keyless AI:** https://perchance.org/keyless-ai — Curated directory of keyless audio/video/image/TTS/thumbnail endpoints
- **Prexzy APIs:** https://prexzyapis.com/ — Another directory of anonymous/free API endpoints
- **Purpose:** Discover new keyless endpoints as they become available.

### Current Production Stack (Zero Budget)

| Component | Resource | Endpoint | Cost |
|-----------|----------|----------|------|
| Script LLM | Kilo Gateway (`kilo-auto/free`) | `https://api.kilo.ai/api/gateway` | Free |
| TTS | edge-tts | Microsoft Edge service | Free |
| Video | moviepy + ffmpeg | Local ffmpeg | Free |
| Thumbnails | unavatar.io (optional) | `unavatar.io` | Free |
| Backgrounds | Pexels/Unsplash (static) | `picsum.photos` | Free |

### Recommended Zero-Budget Workflow

1. **Script:** Kilo Gateway `kilo-auto/free` via `https://api.kilo.ai/api/gateway/v1/chat/completions` (keyless, anonymous)
2. **Voice:** `edge-tts` (Microsoft Edge, no key, high quality)
3. **Video:** `moviepy` + `ffmpeg` (local rendering, animated text + transitions)
4. **Thumbnails:** `unavatar.io` for channel avatar; `picsum.photos` for video backgrounds
5. **Upload:** Playwright + CDP to YouTube Studio (automated)

### Limitations to Know

- **No truly unlimited anonymous endpoints** — all public keyless APIs have IP-based daily caps.
- **Rate limits change without notice** — always test before production runs.
- **Self-hosted options** (kilo-gateway, free-image-generation-api) offer more control but require deployment.
- **YouTube auth remains the hard blocker** — Google sign-in cannot be fully automated without credentials.

## Competitive Analysis vs. Existing GitHub Projects

Research of 9 YouTube automation repos on GitHub (June 2026):

| Repository | Stars | Fully Autonomous? | Key Limitation | Our Advantage |
|-----------|-------|-------------------|----------------|---------------|
| darkzOGx/youtube-automation-agent | 5.9k | **No** — manual approval on by default | Requires human approval | Kilo Gateway keyless + full automation |
| metiutek/tube-assistant | 49 | **Yes** — "zero human input" | Uses OpenRouter/Pexels (may need keys) | 100% keyless, anonymous APIs |
| Alfinjohnson/Auto-YouTube | 20 | Claimed yes — unverified | Low activity (9 commits) | Working, tested, deployed |
| collij22/yt-faceless-automation | 10 | Partial — status unclear | Still in development | Production-ready pipeline |
| strangedeev/youtube-automation-agent | 0 | Hybrid — Shorts yes, long-form no | Manual gate on long-form | All videos automated |
| SalmanJunaed/YouTube-Automation-Agent | 0 | Claimed yes — unproven | Minimal code, n8n-based | Python-based, tested |
| iMuhammadSaboor/youtube-automation | 0 | **No** — no upload step | Produces files only | Actually uploads & publishes |
| Likhithsai2580/Automated-YouTube-Video-Creator | 5 | Partial — requires human prompts | Screen recording visuals | Stock footage + animated text |

### Our Position

Your project is **one of the few fully working end-to-end autonomous YouTube automation systems** on GitHub:

- ✅ Script generation (Kilo Gateway — keyless)
- ✅ Voiceover (edge-tts — free)
- ✅ Video assembly (moviepy + ffmpeg — professional animation)
- ✅ Upload & publish (Playwright + CDP — real browser automation)
- ✅ Google authentication handled (Profile 4 pre-signed)
- ✅ Video live on YouTube: `https://youtu.be/GebUrAAr8Zw`

**Key differentiator:** Uses **Kilo Gateway** (`kilo-auto/free`) — a keyless, anonymous LLM gateway. Most competitors require paid API keys (OpenAI, Anthropic, ElevenLabs, Creatomate) or manual approval steps.

## License

MIT License - Free to use and modify.

## Support

For issues with this automation, check:
1. Chromium is running with CDP on port 9222
2. Profile 4 is signed into Gmail
3. Kilo Gateway is reachable (`curl https://api.kilo.ai/api/gateway/v1/models`)
4. All Python packages installed in venv
