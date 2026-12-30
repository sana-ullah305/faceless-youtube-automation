#!/usr/bin/env python3
"""
Faceless YouTube Channel - Master Pipeline
Generates finance Shorts videos end-to-end using free keyless APIs.
"""
import asyncio, sys, os

BASE = "/home/ocsic/projects/faceless-yt"
sys.path.insert(0, f"{BASE}/scripts")

def generate_video(topic, idx):
    import pipeline
    print(f"\n=== Generating video {idx}: {topic} ===")
    asyncio.run(pipeline.main_custom(topic, f"{BASE}/output/video_{idx}.mp4"))

if __name__ == "__main__":
    topics = [
        "3 money saving tips for beginners",
        "5 passive income ideas under $100",
        "How to start investing with $50",
        "Stop wasting money on subscriptions",
        "Budget rule 50/30/20 explained"
    ]
    for i, topic in enumerate(topics, 1):
        generate_video(topic, i)
    print("\nAll videos generated in output/")
    print("Next: upload via scripts/upload_youtube_api.py (needs OAuth client_secret.json)")
    print("Or: scripts/upload_playwright.py (needs logged-in Chrome profile)")
