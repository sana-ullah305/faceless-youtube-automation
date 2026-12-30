import asyncio, edge_tts, sys

async def main(text, out):
    communicate = edge_tts.Communicate(text, voice="en-US-GuyNeural")
    await communicate.save(out)
    print("saved", out)

if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "Hello world"
    out = sys.argv[2] if len(sys.argv) > 2 else "voice.mp3"
    asyncio.run(main(text, out))
