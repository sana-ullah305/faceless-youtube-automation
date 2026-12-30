# Faceless YouTube Automation Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Zero Budget](https://img.shields.io/badge/Cost-Zero%20Budget-green.svg)]()
[![No API Key](https://img.shields.io/badge/Keyless-API-brightgreen.svg)]()

End-to-end automated YouTube Shorts production pipeline using **100% keyless, anonymous APIs** with zero budget required. Generate scripts, create animated videos, and upload to YouTube Studio automatically.

## What This Does

| Step | Tool | Cost | API Key? |
|------|------|------|----------|
| Script Generation | Kilo Gateway (`kilo-auto/free`) | Free | ❌ No |
| Voiceover | edge-tts (Microsoft Edge) | Free | ❌ No |
| Video Assembly | moviepy + ffmpeg (animated) | Free | ❌ No |
| Upload & Publish | Playwright + Chrome CDP | Free | ❌ No |

## Quick Start

### 1. Prerequisites
```bash
python3 -m venv venv
source venv/bin/activate
pip install freelm edge-tts moviepy playwright google-api-python-client google-auth-oauthlib undetected-chromedriver selenium browser-use fastapi uvicorn
playwright install chromium
sudo apt-get install ffmpeg
```

### 2. Launch Chromium with your signed-in profile
```bash
runuser -u $USER -- env DISPLAY=:0 chromium \
  --user-data-dir=$HOME/.config/chromium \
  --profile-directory="Profile 4" \
  --no-first-run --no-default-browser-check --no-sandbox \
  --start-maximized --remote-debugging-port=9222 \
  https://studio.youtube.com &
```

### 3. Generate a Video
```bash
python scripts/pipeline_pro.py "3 money saving tips for beginners"
```

This uses Kilo Gateway (`kilo-auto/free`) to write the script, edge-tts for voiceover, and moviepy/ffmpeg to render an animated 1080p video.

### 4. Upload to YouTube
```bash
python scripts/upload_playwright2.py
```
This connects to your running Chromium via CDP, clicks Create → Upload videos, selects the generated MP4, fills title/description/tags, sets visibility to Public, and publishes.

## Key Features

- **Zero API keys** — uses Kilo Gateway free tier (`kilo-auto/free`) and edge-tts
- **Zero budget** — all tools are free and open source
- **Animated videos** — not static images; multi-scene with intro, content, outro, fade transitions
- **Real browser automation** — Playwright + CDP interacts with YouTube Studio like a human
- **Pre-signed profile** — reuses your logged-in Chrome profile (no OAuth dance)
- **Demo video live:** https://youtu.be/GebUrAAr8Zw

## Project Structure

```
faceless-yt/
├── scripts/pipeline_pro.py       # Kilo Gateway + edge-tts + moviepy video generator
├── scripts/upload_playwright2.py # YouTube Studio upload & publish via CDP
├── scripts/upload_complete.py    # Full upload with title/description/visibility
├── scripts/upload_youtube_api.py # YouTube Data API v3 upload (OAuth)
├── scripts/master.py             # Batch generate multiple videos
├── scripts/tts.py                # Standalone Edge TTS generator
├── scripts/assemble.py           # Standalone video assembler
├── scripts/g4f_server.py         # Local OpenAI-compatible API server (g4f)
├── assets/bg.jpg                 # Default background image
├── DOCS.md                       # Full documentation & competitive analysis
└── .gitignore                    # Python & output exclusions
```

## SEO Keywords

youtube automation, faceless youtube channel, youtube shorts automation, automated video creation, kilo gateway, edge-tts, moviepy, ffmpeg, youtube upload automation, keyless api, anonymous api, free ai api, video generation, youtube seo, passive income youtube, faceless channel automation, youtube studio upload bot, no api key youtube, zero budget youtube

## Monetization Strategy

**Niche:** Personal finance / money saving / investing for beginners (high RPM)

**Revenue Streams:**
1. YouTube AdSense (1,000 subs + 4,000 watch hours)
2. Affiliate links (brokerage accounts, budgeting apps)
3. Sponsorships (fintech companies)
4. Digital products (budget templates, finance guides)

**Upload cadence:** 1 Short per day = 30/month  
**Time to monetization:** 2-4 months with consistent posting

## Competitive Advantage

Unlike other GitHub YouTube automation projects (darkzOGx, strangedeev, etc.) that require manual approval or paid API keys, this pipeline is **fully autonomous with 100% keyless APIs**. No OpenAI, Anthropic, ElevenLabs, or Creatomate required.

## License

MIT License - Free to use and modify.
