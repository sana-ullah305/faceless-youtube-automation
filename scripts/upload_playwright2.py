import asyncio
from playwright.async_api import async_playwright

PROFILE = "/home/ocsic/.config/crush-yt"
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
        
        # Check if signed in
        if "accounts.google.com" in page.url or "signin" in page.url:
            print("NOT SIGNED IN - session cookies may not have carried over")
            await context.close()
            return
        
        # Click Create -> Upload videos
        try:
            await page.click("ytcp-button#create-button", timeout=10000)
            await page.wait_for_timeout(2000)
            await page.click("text=Upload videos", timeout=10000)
            await page.wait_for_timeout(2000)
            file_input = await page.wait_for_selector("input[type='file']", timeout=30000)
            await file_input.set_input_files(VIDEO)
            print("VIDEO FILE SELECTED FOR UPLOAD")
            await page.wait_for_timeout(60000)
            print("Upload in progress - check browser to complete and publish")
        except Exception as e:
            print("Upload step error:", str(e)[:200])
        
        await context.close()

asyncio.run(main())
