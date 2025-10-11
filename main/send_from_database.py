import time
import sqlite3
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager

from utils.text_utils import to_surrogate_pair  # ✅ Correct import assuming run from root with -m

# Connect to SQLite database
conn = sqlite3.connect('whatsapp_contacts.db')
c = conn.cursor()
c.execute('SELECT name, message FROM contacts')
rows = c.fetchall()
conn.close()

# Set up Chrome WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://web.whatsapp.com/')

print("Please scan the QR code on WhatsApp Web...")
time.sleep(15)  # Wait for manual QR scan

# Loop through contacts and send messages
for row in rows:
    target_name = to_surrogate_pair(row[0])
    MSG = to_surrogate_pair(row[1])

    try:
        print(f"Processing contact: {target_name}")

        search_box = WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
        )
        search_box.click()
        search_box.clear()
        search_box.send_keys(Keys.CONTROL, 'a')
        search_box.send_keys(Keys.BACKSPACE)

        search_box.send_keys(target_name)
        time.sleep(2)
        search_box.send_keys(Keys.ENTER)

        input_box = WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
        )

        input_box.send_keys(MSG + Keys.ENTER)
        time.sleep(2)
        print(f"✅ Message sent to: {target_name}")

    except TimeoutException:
        print(f"⚠️ Target '{target_name}' not found. Skipping.")
        continue
    except WebDriverException as e:
        print(f"❌ WebDriverException for '{target_name}': {e}")
        continue

driver.quit()
print("All messages sent! 🚀")
