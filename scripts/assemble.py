import sys
from moviepy import AudioFileClip, ImageClip, concatenate_videoclips

def make(script_txt, audio, image, out):
    # Generate audio via tts.py first; here just assemble
    audio_clip = AudioFileClip(audio)
    img = ImageClip(image).with_duration(audio_clip.duration).with_audio(audio_clip)
    video.write_videofile(out, fps=24, codec="libx264", audio_codec="aac", logger=None)
    print("done", out)

if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
