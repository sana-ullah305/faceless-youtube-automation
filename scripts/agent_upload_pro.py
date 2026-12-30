#!/usr/bin/env python3
"""
YouTube upload Agent using browser-use with freelm LLM server.
Handles authentication, upload, and publishing autonomously.
"""
import asyncio, sys
from browser_use import Agent
from browser_use.llm import ChatOpenAI
from browser_use.browser import Browser

async def main():
    llm = ChatOpenAI(
        base_url='http://127.0.0.1:4000/v1',
        api_key='anything',
        model='auto',
        temperature=0.7,
    )
    browser = Browser(cdp_url='http://127.0.0.1:9222')
    agent = Agent(
        task='''You are on YouTube Studio. Your goal is to upload and publish a video.

STEP 1: Check if you are signed in. If on accounts.google.com or signin page, go to mail.google.com first to use the existing Gmail session, then navigate back to YouTube Studio.

STEP 2: Once in YouTube Studio, click the "Create" button at the top right.

STEP 3: Click "Upload videos" from the dropdown menu.

STEP 4: When the upload dialog opens, set the file input to /home/ocsic/projects/faceless-yt/output/video_pro.mp4

STEP 5: Wait for the upload to complete.

STEP 6: Fill in the title: "3 Money Saving Tips for Beginners"

STEP 7: Fill in the description: "Quick finance tips to help you save more money. Subscribe for more! #Shorts #MoneyTips #Finance"

STEP 8: Set tags: money, saving, finance, shorts

STEP 9: Set visibility to Public

STEP 10: Click Publish

Complete all steps. Do not stop until the video is published.''',
        llm=llm,
        browser=browser,
    )
    await agent.run()

asyncio.run(main())
