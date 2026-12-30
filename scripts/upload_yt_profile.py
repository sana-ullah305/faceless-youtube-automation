import asyncio
from playwright.async_api import async_playwright

PROFILE = "/home/ocsic/.config/yt-profile"
VIDEO = "/home/ocsic/projects/faceless-yt/output/video.mp4"

async def main():
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=PROFILE,
            headless=False,
            args=["--no-sandbox", "--start-maximized", "--disable-dev-shm-usage"]
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto("https://studio.youtube.com")
        await page.wait_for_timeout(8000)
        print("URL:", page.url)
        print("Title:", await page.title())
        
        if "accounts.google.com" in page.url or "signin" in page.url:
            print("NOT SIGNED IN")
            await context.close()
            return
        
        print("SIGNED IN - proceeding with upload")
        await page.click("ytcp-button#create-button", timeout=10000)
        await page.wait_for_timeout(2000)
        await page.click("text=Upload videos", timeout=10000)
        await page.wait_for_timeout(2000)
        file_input = await page.wait_for_selector("input[type='file']", timeout=30000)
        await file_input.set_input_files(VIDEO)
        print("VIDEO UPLOADED - complete details and publish in browser")
        await page.wait_for_timeout(60000)
        await context.close()

asyncio.run(main())
