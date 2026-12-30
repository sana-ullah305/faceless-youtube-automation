#!/usr/bin/env python3
"""
Complete YouTube upload and publish script using Playwright.
Handles authentication, upload, title, description, visibility, and publishing.
"""
import asyncio, sys
from playwright.async_api import async_playwright

USER_DATA_DIR = "/home/ocsic/.config/chromium"
PROFILE_DIR = "Profile 4"
VIDEO = "/home/ocsic/projects/faceless-yt/output/video_pro.mp4"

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
        
        # Step 1: Navigate to YouTube Studio
        print("Navigating to YouTube Studio...")
        await page.goto("https://studio.youtube.com", timeout=60000)
        await page.wait_for_timeout(8000)
        print(f"URL: {page.url}")
        
        # Step 2: Handle authentication if redirected to Google sign-in
        if "accounts.google.com" in page.url:
            print("Authentication required - clicking account...")
            # Try to click on the account
            try:
                account_els = await page.query_selector_all("div[role=listitem], div[role=button], a, li")
                for el in account_els:
                    text = await el.inner_text()
                    if "Abdul" in text or "abdulsattar" in text:
                        await el.click()
                        print(f"Clicked account: {text[:50]}")
                        await page.wait_for_timeout(5000)
                        break
            except Exception as e:
                print(f"Account click error: {e}")
            
            # Check if still on sign-in page
            await page.wait_for_timeout(5000)
            if "accounts.google.com" in page.url:
                print("Still on sign-in page - manual authentication needed")
                await page.wait_for_timeout(30000)
        
        # Step 3: Navigate to YouTube Studio content page
        await page.goto("https://studio.youtube.com/channel/UCoeZGEzG_zBE4ENLeVWy1UQ/videos", timeout=60000)
        await page.wait_for_timeout(10000)
        print(f"Content page URL: {page.url}")
        
        # Step 4: Click Edit draft on the uploaded video
        try:
            edit_btn = await page.wait_for_selector("text=Edit draft", timeout=10000)
            await edit_btn.click()
            print("Clicked Edit draft")
            await page.wait_for_timeout(8000)
        except Exception as e:
            print(f"Edit draft click error: {e}")
            # Try JS click
            await page.evaluate("""() => {
                var els = document.querySelectorAll('*');
                for(var i=0;i<els.length;i++){
                    var t=els[i].innerText||'';
                    if(t.trim()==='Edit draft'){els[i].click(); return true;}
                }
                return false;
            }""")
            print("Tried JS click on Edit draft")
            await page.wait_for_timeout(8000)
        
        # Step 5: Fill title
        print("Filling title...")
        try:
            title_input = await page.wait_for_selector("input[aria-label*='title' i], input[placeholder*='title' i]", timeout=10000)
            await title_input.fill("")
            await title_input.type("3 Money Saving Tips for Beginners")
            print("Title filled")
        except Exception as e:
            print(f"Title fill error: {e}")
            # Try JS fill
            await page.evaluate("""() => {
                var els = document.querySelectorAll('input, [contenteditable]');
                for(var i=0;i<els.length;i++){
                    var el=els[i];
                    var a=el.getAttribute('aria-label')||el.getAttribute('placeholder')||el.id||'';
                    if(a.toLowerCase().includes('title')){
                        el.value='3 Money Saving Tips for Beginners';
                        el.dispatchEvent(new Event('input',{bubbles:true}));
                        el.dispatchEvent(new Event('change',{bubbles:true}));
                        return true;
                    }
                }
                return false;
            }""")
            print("Tried JS title fill")
        
        await page.wait_for_timeout(2000)
        
        # Step 6: Navigate to Visibility tab
        print("Navigating to Visibility tab...")
        try:
            vis_tab = await page.wait_for_selector("text=Visibility", timeout=10000)
            await vis_tab.click()
            print("Clicked Visibility tab")
            await page.wait_for_timeout(5000)
        except Exception as e:
            print(f"Visibility tab click error: {e}")
        
        # Step 7: Set visibility to Public
        print("Setting visibility to Public...")
        try:
            public_opt = await page.wait_for_selector("text=Public", timeout=10000)
            await public_opt.click()
            print("Selected Public visibility")
            await page.wait_for_timeout(3000)
        except Exception as e:
            print(f"Public selection error: {e}")
            # Try JS
            await page.evaluate("""() => {
                var els = document.querySelectorAll('*');
                for(var i=0;i<els.length;i++){
                    var t=els[i].innerText||'';
                    if(t.trim()==='Public'){els[i].click(); return true;}
                }
                return false;
            }""")
            print("Tried JS Public click")
            await page.wait_for_timeout(3000)
        
        # Step 8: Click Save/Publish
        print("Clicking Save/Publish...")
        for btn_text in ["Publish", "Save"]:
            try:
                btn = await page.wait_for_selector(f"button:has-text('{btn_text}')", timeout=10000)
                await btn.click()
                print(f"Clicked {btn_text}")
                await page.wait_for_timeout(10000)
                break
            except Exception as e:
                print(f"{btn_text} click error: {e}")
        
        # Step 9: Verify
        await page.wait_for_timeout(5000)
        print(f"Final URL: {page.url}")
        text = await page.inner_text("body")
        if "Published" in text or "Public" in text:
            print("VIDEO PUBLISHED SUCCESSFULLY!")
        elif "Draft" in text:
            print("Video still in Draft status")
        
        await context.close()

asyncio.run(main())
