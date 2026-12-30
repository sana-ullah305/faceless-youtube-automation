#!/usr/bin/env python3
"""
Deterministic YouTube upload using Playwright with ocsic's Profile 4 (Gmail signed in).
"""
import asyncio, sys
from playwright.async_api import async_playwright

USER_DATA_DIR = "/home/ocsic/.config/chromium"
PROFILE_DIR = "Profile 4"
VIDEO = "/home/ocsic/projects/faceless-yt/output/video.mp4"

async def main():
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            args=[
                "--no-sandbox",
                "--start-maximized",
                "--disable-dev-shm-usage",
                f"--profile-directory={PROFILE_DIR}",
            ]
        )
        page = context.pages[0] if context.pages else await context.new_page()
        
        # Step 1: Go to YouTube
        print("Navigating to YouTube...")
        await page.goto("https://www.youtube.com")
        await page.wait_for_timeout(5000)
        print(f"URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        # Step 2: Try to access YouTube Studio via profile menu
        try:
            profile_btn = await page.wait_for_selector(
                "button[aria-label*='account'], #avatar-button, [aria-label='YouTube account'], #avatar-btn",
                timeout=5000
            )
            await profile_btn.click()
            await page.wait_for_timeout(2000)
            print("Clicked profile menu")
        except Exception as e:
            print(f"Could not click profile: {e}")
        
        # Step 3: Look for YouTube Studio link or Create button
        try:
            studio_link = await page.wait_for_selector(
                "text=YouTube Studio, a[href*='studio.youtube.com'], ytcp-button#create-button",
                timeout=5000
            )
            await studio_link.click()
            await page.wait_for_timeout(5000)
            print(f"Navigated to: {page.url}")
        except Exception as e:
            print(f"Could not find Studio link: {e}")
            await page.goto("https://studio.youtube.com")
            await page.wait_for_timeout(5000)
            print(f"Direct nav to: {page.url}")
        
        # Step 4: Check state
        if "studio.youtube.com" in page.url:
            print("IN YOUTUBE STUDIO")
            try:
                create_btn = await page.wait_for_selector("ytcp-button#create-button, [aria-label='Create']", timeout=10000)
                await create_btn.click()
                await page.wait_for_timeout(2000)
                print("Clicked Create")
                
                upload_btn = await page.wait_for_selector("text=Upload videos", timeout=10000)
                await upload_btn.click()
                await page.wait_for_timeout(2000)
                print("Clicked Upload videos")
                
                file_input = await page.wait_for_selector("input[type='file']", timeout=30000)
                await file_input.set_input_files(VIDEO)
                print("VIDEO FILE SELECTED FOR UPLOAD")
                await page.wait_for_timeout(60000)
                print("Upload in progress - check browser to complete and publish")
            except Exception as e:
                print(f"Studio upload error: {e}")
        elif "accounts.google.com" in page.url:
            print("STILL NEEDS GOOGLE SIGN-IN - manual step required")
        else:
            print(f"Current URL: {page.url}")
        
        await page.wait_for_timeout(30000)
        await context.close()

asyncio.run(main())
