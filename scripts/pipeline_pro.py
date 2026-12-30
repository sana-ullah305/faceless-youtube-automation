#!/usr/bin/env python3
"""
Faceless YouTube Production Studio - Pipeline v2.0
High-quality animated video generation using:
- Kilo Gateway (kilo-auto/free) for script generation - keyless, anonymous
- edge-tts for voiceover - free Microsoft Edge TTS
- moviepy + ffmpeg for professional animated video assembly
- picsum.photos for free background images
"""
import asyncio, sys, os, json, random
import edge_tts
from moviepy import *
from moviepy.video.fx import FadeIn, FadeOut

BASE = "/home/ocsic/projects/faceless-yt"
W, H = 1920, 1080
FPS = 30

# Brand color palette - professional finance theme
COLORS = {
    "bg_dark": (12, 18, 40),
    "bg_secondary": (22, 32, 60),
    "accent_blue": (0, 150, 255),
    "accent_gold": (255, 200, 50),
    "accent_green": (50, 220, 120),
    "text_white": (255, 255, 255),
    "text_gray": (180, 190, 200),
}

def kilo_generate_script(topic, model="kilo-auto/free"):
    """Generate YouTube Shorts script using Kilo Gateway (keyless, anonymous)."""
    import urllib.request, urllib.error

    prompt = f"""Write a 60-second YouTube Shorts video script about: {topic}.

Requirements:
- EXACTLY 4 short punchy sentences/lines
- Each line 8-14 words
- Include a strong hook in line 1
- Include 3 actionable tips in lines 2-4
- End with a call-to-action feel
- Output ONLY the 4 lines, one per line, no numbering, no bullets, no extra text"""

    data = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a professional YouTube Shorts scriptwriter. Write punchy, engaging scripts."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }).encode()

    req = urllib.request.Request(
        "https://api.kilo.ai/api/gateway/v1/chat/completions",
        data=data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode())
            choice = result.get("choices", [{}])[0]
            message = choice.get("message", {})
            content = message.get("content") or ""
            script = content.strip()
            lines = [l.strip() for l in script.split("\n") if l.strip()]
            cleaned = []
            for l in lines:
                l = l.lstrip("1234567890.•- ").strip()
                if l:
                    cleaned.append(l)
            return cleaned[:4] if len(cleaned) >= 4 else cleaned
    except Exception as e:
        print(f"Kilo Gateway error: {e}")
        return [
            "Stop letting your money disappear before month's end.",
            "Track every dollar with a simple budgeting app.",
            "Automate your savings before you spend a cent.",
            "Cancel unused subscriptions and pocket the difference.",
        ]


async def tts_generate(text, output_path, voice="en-US-GuyNeural"):
    """Generate voiceover using edge-tts (free, no API key)."""
    communicate = edge_tts.Communicate(text, voice=voice)
    await communicate.save(output_path)
    print(f"TTS saved: {output_path}")


def make_animated_text_clip(text, duration, fontsize=56, color="white",
                            position=("center", "center"), start=0,
                            font_path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                            bg_color=None, accent_color=(0, 150, 255)):
    """Create an animated text clip with fade in/out and optional background bar."""
    txt = TextClip(
        text=text,
        font_size=fontsize,
        color=color,
        font=font_path,
        method="caption",
        size=(W - 300, None),
        text_align="center",
    )
    txt = txt.with_duration(duration)
    txt = txt.with_start(start)
    txt = txt.with_position(position)
    txt = txt.with_effects([FadeIn(0.4), FadeOut(0.4)])

    # Compute vertical position for background bar and accent line
    y_pos = position[1] if isinstance(position[1], (int, float)) else H // 2

    clips = [txt]
    if bg_color:
        bar = ColorClip(size=(W, 70), color=bg_color, duration=duration)
        bar = bar.with_start(start).with_position(("center", y_pos - 40))
        bar = bar.with_effects([FadeIn(0.4), FadeOut(0.4)])
        clips.append(bar)

    accent = ColorClip(size=(120, 4), color=accent_color, duration=duration)
    accent = accent.with_start(start).with_position(("center", y_pos + 80))
    accent = accent.with_effects([FadeIn(0.4), FadeOut(0.4)])
    clips.append(accent)

    return CompositeVideoClip(clips, size=(W, H)) if len(clips) > 1 else txt


def make_scene(text, duration, scene_idx, total_scenes, start=0):
    """Create a single animated scene with background, text, and accent elements."""
    if scene_idx % 2 == 0:
        bg_color = COLORS["bg_dark"]
        accent = COLORS["accent_blue"]
        text_color = COLORS["text_white"]
    else:
        bg_color = COLORS["bg_secondary"]
        accent = COLORS["accent_gold"]
        text_color = COLORS["text_white"]

    bg = ColorClip(size=(W, H), color=bg_color, duration=duration)

    top_bar = ColorClip(size=(W, 10), color=accent, duration=duration)
    top_bar = top_bar.with_start(start).with_position(("center", 0))

    bottom_bar = ColorClip(size=(W, 6), color=accent, duration=duration)
    bottom_bar = bottom_bar.with_start(start).with_position(("center", H - 6))

    text_clip = make_animated_text_clip(
        text, duration,
        fontsize=52,
        color=text_color,
        position=("center", "center"),
        start=start,
        bg_color=COLORS["bg_dark"],
        accent_color=accent
    )

    scene_label = TextClip(
        text=f"TIP {scene_idx + 1}/{total_scenes}",
        font_size=24,
        color=accent,
        font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    scene_label = scene_label.with_duration(duration)
    scene_label = scene_label.with_start(start)
    scene_label = scene_label.with_position(("left", 40))
    scene_label = scene_label.with_effects([FadeIn(0.3)])

    return CompositeVideoClip([bg, top_bar, bottom_bar, text_clip, scene_label], size=(W, H))


def make_intro(title, duration=3, start=0):
    """Create a professional intro scene."""
    bg = ColorClip(size=(W, H), color=COLORS["bg_dark"], duration=duration)

    bar = ColorClip(size=(W, 12), color=COLORS["accent_blue"], duration=duration)
    bar = bar.with_start(start).with_position(("center", H // 2 - 6))

    title_clip = TextClip(
        text=title,
        font_size=74,
        color=COLORS["text_white"],
        font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        method="caption",
        size=(W - 200, None),
        text_align="center",
    )
    title_clip = title_clip.with_duration(duration)
    title_clip = title_clip.with_start(start)
    title_clip = title_clip.with_position(("center", H // 2 - 60))
    title_clip = title_clip.with_effects([FadeIn(0.6), FadeOut(0.6)])

    sub = TextClip(
        text="MoneyTips Daily",
        font_size=32,
        color=COLORS["accent_gold"],
        font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    sub = sub.with_duration(duration)
    sub = sub.with_start(start)
    sub = sub.with_position(("center", H // 2 + 80))
    sub = sub.with_effects([FadeIn(0.6)])

    corner_tl = ColorClip(size=(60, 60), color=COLORS["accent_blue"], duration=duration)
    corner_tl = corner_tl.with_start(start).with_position((0, 0))
    corner_br = ColorClip(size=(40, 40), color=COLORS["accent_gold"], duration=duration)
    corner_br = corner_br.with_start(start).with_position((W - 40, H - 40))

    return CompositeVideoClip([bg, bar, title_clip, sub, corner_tl, corner_br], size=(W, H))


def make_outro(duration=3, start=0):
    """Create a professional outro scene with CTA."""
    bg = ColorClip(size=(W, H), color=COLORS["bg_dark"], duration=duration)

    cta = TextClip(
        text="SUBSCRIBE FOR MORE TIPS",
        font_size=64,
        color=COLORS["accent_gold"],
        font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    cta = cta.with_duration(duration)
    cta = cta.with_start(start)
    cta = cta.with_position(("center", H // 2 - 40))
    cta = cta.with_effects([FadeIn(0.6), FadeOut(0.6)])

    sub = TextClip(
        text="Like & Share  |  MoneyTips Daily",
        font_size=28,
        color=COLORS["text_gray"],
        font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    sub = sub.with_duration(duration)
    sub = sub.with_start(start)
    sub = sub.with_position(("center", H // 2 + 60))
    sub = sub.with_effects([FadeIn(0.6)])

    bar = ColorClip(size=(W, 8), color=COLORS["accent_green"], duration=duration)
    bar = bar.with_start(start).with_position(("center", H // 2 + 130))

    return CompositeVideoClip([bg, cta, sub, bar], size=(W, H))


async def main_custom(topic, out_video):
    """Generate a complete faceless YouTube video."""
    os.makedirs(f"{BASE}/output", exist_ok=True)
    os.makedirs(f"{BASE}/assets", exist_ok=True)

    print(f"\n{'='*60}")
    print("FACELSS YT PRODUCTION STUDIO v2.0")
    print(f"{'='*60}")
    print(f"Topic: {topic}")
    print(f"{'='*60}\n")

    # Step 1: Script generation via Kilo Gateway
    print("[1/4] Generating script via Kilo Gateway (kilo-auto/free)...")
    lines = kilo_generate_script(topic)
    print(f"Script lines ({len(lines)}):")
    for i, l in enumerate(lines, 1):
        print(f"  {i}. {l}")
    print()

    # Step 2: TTS voiceover
    print("[2/4] Generating voiceover via edge-tts...")
    full_text = " ".join(lines)
    audio_path = f"{BASE}/output/voice_pro.mp3"
    await tts_generate(full_text, audio_path)
    audio_clip = AudioFileClip(audio_path)
    total_dur = audio_clip.duration
    print(f"Audio duration: {total_dur:.2f}s\n")

    # Step 3: Video assembly
    print("[3/4] Assembling animated video...")
    intro_dur = 3.0
    outro_dur = 3.0
    content_dur = total_dur - intro_dur - outro_dur
    per_line = content_dur / len(lines)

    scenes = []
    scenes.append(make_intro(topic, intro_dur, start=0))

    current_time = intro_dur
    for i, line in enumerate(lines):
        scene = make_scene(line, per_line, i, len(lines), start=current_time)
        scenes.append(scene)
        current_time += per_line

    scenes.append(make_outro(outro_dur, start=current_time))

    final = concatenate_videoclips(scenes, method="compose", padding=-0.15)
    final = final.with_audio(audio_clip)

    print(f"[4/4] Rendering video to {out_video}...")
    final.write_videofile(
        out_video,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        bitrate="4000k",
        audio_bitrate="192k",
        logger=None,
    )

    print(f"\n{'='*60}")
    print(f"VIDEO COMPLETE: {out_video}")
    print(f"Duration: {final.duration:.2f}s")
    print(f"Resolution: {W}x{H}")
    print(f"FPS: {FPS}")
    print(f"{'='*60}\n")

    audio_clip.close()
    final.close()
    for s in scenes:
        try:
            s.close()
        except:
            pass


async def main():
    topic = sys.argv[1] if len(sys.argv) > 1 else "3 money saving tips for beginners"
    out = f"{BASE}/output/video_pro.mp4"
    await main_custom(topic, out)


if __name__ == "__main__":
    asyncio.run(main())
