import asyncio, sys, os
from playwright.async_api import async_playwright

PROFILE = "/home/ocsic/.config/yt-profile"
VIDEO = "/home/ocsic/projects/faceless-yt/output/video.mp4"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=PROFILE,
            headless=False,
            args=["--no-sandbox", "--start-maximized"]
        )
        page = browser.pages[0] if browser.pages else await browser.new_page()
        await page.goto("https://studio.youtube.com")
        await page.wait_for_timeout(8000)
        
        # Check if signed in
        if "accounts.google.com" in page.url or "signin" in page.url:
            print("NOT SIGNED IN. Log in manually in the browser window, then run this script again.")
            await browser.close()
            return
        
        # Click Create
        await page.click("ytcp-button#create-button", timeout=10000)
        await page.wait_for_timeout(2000)
        # Click Upload videos
        await page.click("text=Upload videos", timeout=10000)
        await page.wait_for_timeout(2000)
        # Set file input
        file_input = await page.wait_for_selector("input[type='file']", timeout=30000)
        await file_input.set_input_files(VIDEO)
        print("VIDEO UPLOADED. Complete title/description/tags and click Publish in the browser.")
        await page.wait_for_timeout(60000)
        await browser.close()

asyncio.run(main())
