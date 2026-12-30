#!/usr/bin/env python3
"""
Use undetected-chromedriver to access YouTube Studio with Profile 4.
"""
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time

options = uc.ChromeOptions()
options.add_argument("--user-data-dir=/home/ocsic/.config/chromium")
options.add_argument("--profile-directory=Profile 4")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--start-maximized")

driver = uc.Chrome(options=options, headless=False)
driver.get("https://studio.youtube.com")
time.sleep(10)
print("URL:", driver.current_url)
print("Title:", driver.title)
driver.quit()
