#!/usr/bin/env python3
"""
YouTube upload using browser-use Agent with g4f local LLM server.
Connects to existing chromium with Profile 4 (Gmail signed in) via CDP.
"""
import asyncio, sys
from browser_use import Agent
from browser_use.llm import ChatOpenAI
from browser_use.browser import Browser

async def main():
    llm = ChatOpenAI(
        base_url='http://127.0.0.1:1337/v1',
        api_key='anything',
        model='auto',
        temperature=0.7,
    )
    browser = Browser(cdp_url='http://127.0.0.1:9222')
    agent = Agent(
        task='''Go to https://studio.youtube.com. If not signed in, go to https://mail.google.com first to use the existing Gmail session, then navigate back to YouTube Studio. Once in YouTube Studio, click Create, select Upload videos, upload /home/ocsic/projects/faceless-yt/output/video.mp4, add title "3 Money Saving Tips for Beginners", description "Quick finance tips to help you save more.", tags ["money","saving","finance","shorts"], set visibility to public, and publish.''',
        llm=llm,
        browser=browser,
    )
    await agent.run()

asyncio.run(main())
