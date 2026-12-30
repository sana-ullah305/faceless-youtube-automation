import time, os, sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

PROFILE = "/home/ocsic/.config/yt-profile"
VIDEO = "/home/ocsic/projects/faceless-yt/output/video.mp4"

opts = Options()
opts.add_argument(f"--user-data-dir={PROFILE}")
opts.add_argument("--no-first-run")
opts.add_argument("--no-default-browser-check")
opts.add_argument("--no-sandbox")
opts.add_argument("--disable-dev-shm-usage")
opts.add_argument("--start-maximized")
driver = webdriver.Chrome(options=opts)
wait = WebDriverWait(driver, 30)

driver.get("https://studio.youtube.com")
print("Opened YouTube Studio. Waiting for page load...")
time.sleep(8)

# Click Create button
create_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//ytcp-button[contains(@id,'create-button')]")))
create_btn.click()
time.sleep(2)

# Click Upload videos
upload_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//ytcp-mention-text//div[contains(text(),'Upload videos')]")))
upload_btn.click()
time.sleep(2)

# Upload file
file_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
file_input.send_keys(VIDEO)
print("File upload started...")

# Wait for upload to complete
time.sleep(10)
print("Upload initiated. Check browser to complete title/tags/publish.")
time.sleep(30)
driver.quit()
