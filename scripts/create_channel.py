#!/usr/bin/env python3
"""
Automate YouTube channel creation using Playwright with Profile 4.
"""
import asyncio, sys
from playwright.async_api import async_playwright

USER_DATA_DIR = "/home/ocsic/.config/chromium"
PROFILE_DIR = "Profile 4"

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
        
        # Go to YouTube channel creation
        await page.goto("https://www.youtube.com/create_channel")
        await page.wait_for_timeout(8000)
        print(f"URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        # Try to find channel name input
        try:
            name_input = await page.wait_for_selector("input[name='channelName'], input[aria-label*='name'], input[type='text']", timeout=10000)
            await name_input.fill("MoneyTips Daily")
            print("Filled channel name")
        except Exception as e:
            print(f"Could not find name input: {e}")
        
        # Try to find and click create button
        try:
            create_btn = await page.wait_for_selector("button:has-text('Create'), button:has-text('Next'), button[type='submit']", timeout=10000)
            await create_btn.click()
            print("Clicked create button")
            await page.wait_for_timeout(5000)
            print(f"After creation URL: {page.url}")
        except Exception as e:
            print(f"Could not click create: {e}")
        
        await page.wait_for_timeout(10000)
        print(f"Final URL: {page.url}")
        await context.close()

asyncio.run(main())
