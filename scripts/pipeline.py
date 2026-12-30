import asyncio, sys, os
import edge_tts
import freelm
from moviepy import AudioFileClip, ImageClip

BASE = "/home/ocsic/projects/faceless-yt"

def gen_script(topic):
    llm = freelm.FreeLLM.from_env(keyless="auto")
    prompt = f"Write a 60-second YouTube Shorts script about: {topic}. Include a hook, 3 tips, and a call to action. Output only the spoken text."
    return llm.text(prompt)

async def tts(text, out):
    comm = edge_tts.Communicate(text, voice="en-US-GuyNeural")
    await comm.save(out)

def assemble(audio, image, out):
    ac = AudioFileClip(audio)
    clip = ImageClip(image).with_duration(ac.duration).with_audio(ac)
    clip.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
    print("video:", out)

async def main_custom(topic, out_video):
    os.makedirs(f"{BASE}/output", exist_ok=True)
    print("Generating script...")
    script = gen_script(topic)
    print(script)
    audio = f"{BASE}/output/voice_{os.path.basename(out_video).replace('.mp4','.mp3')}"
    await tts(script, audio)
    assemble(audio, f"{BASE}/assets/bg.jpg", out_video)
    print("DONE:", out_video)

async def main():
    topic = sys.argv[1] if len(sys.argv) > 1 else "3 money saving tips for beginners"
    out = f"{BASE}/output/video.mp4"
    await main_custom(topic, out)

if __name__ == "__main__":
    asyncio.run(main())
