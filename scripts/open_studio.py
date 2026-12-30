import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

PROFILE = "/home/ocsic/.config/yt-profile"
opts = Options()
opts.add_argument(f"--user-data-dir={PROFILE}")
opts.add_argument("--no-first-run")
opts.add_argument("--no-default-browser-check")
driver = webdriver.Chrome(options=opts)
driver.get("https://studio.youtube.com")
print("YouTube Studio opened. Complete upload manually or extend this script.")
time.sleep(60)
driver.quit()
