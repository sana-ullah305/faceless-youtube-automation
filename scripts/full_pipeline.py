#!/usr/bin/env python3
"""
Automate YouTube channel creation + upload using Playwright with Profile 4.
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
        
        # Go to YouTube Studio
        print("Navigating to YouTube Studio...")
        await page.goto("https://studio.youtube.com")
        await page.wait_for_timeout(8000)
        print(f"URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        # If redirected to sign-in or channel creation
        if "accounts.google.com" in page.url:
            print("Redirected to Google sign-in")
            await page.wait_for_timeout(30000)
            print(f"After wait URL: {page.url}")
        
        # Check for channel creation elements
        print("Looking for channel creation or upload elements...")
        
        # Try to find Create button (if channel exists)
        try:
            create_btn = await page.wait_for_selector("ytcp-button#create-button, [aria-label='Create']", timeout=5000)
            await create_btn.click()
            await page.wait_for_timeout(2000)
            print("Clicked Create button")
            
            upload_btn = await page.wait_for_selector("text=Upload videos", timeout=5000)
            await upload_btn.click()
            await page.wait_for_timeout(2000)
            print("Clicked Upload videos")
            
            file_input = await page.wait_for_selector("input[type='file']", timeout=10000)
            await file_input.set_input_files(VIDEO)
            print("VIDEO FILE SELECTED - upload started")
            await page.wait_for_timeout(60000)
            print("Upload complete - please publish in browser")
        except Exception as e:
            print(f"Studio flow error: {e}")
            # Maybe channel needs to be created first
            print("Trying to find channel creation form...")
            try:
                # Look for any input field
                inputs = await page.query_selector_all("input[type='text'], input[type='textarea']")
                print(f"Found {len(inputs)} text inputs")
                for inp in inputs:
                    placeholder = await inp.get_attribute("placeholder")
                    print(f"  Input placeholder: {placeholder}")
            except Exception as e2:
                print(f"Error finding inputs: {e2}")
        
        await page.wait_for_timeout(30000)
        await context.close()

asyncio.run(main())
