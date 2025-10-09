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
from utils.text_utils import to_surrogate_pair

# Fetch contacts
conn = sqlite3.connect('whatsapp_contacts.db')
c = conn.cursor()
c.execute('SELECT name, message FROM contacts')
rows = c.fetchall()
conn.close()

# Initialize driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://web.whatsapp.com/')
time.sleep(10)

for row in rows:
    target_name = to_surrogate_pair(row[0])
    MSG = to_surrogate_pair(row[1])

    try:
        print(f"Processing contact: {target_name}")

        search_box = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
        )
        search_box.clear()
        for _ in range(50):
            search_box.send_keys(Keys.BACKSPACE)

        time.sleep(2)
        search_box.send_keys(target_name)
        time.sleep(2)
        search_box.send_keys(Keys.ENTER)

        target_element = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, f'//span[@title="{target_name}"]'))
        )

        for attempt in range(5):
            try:
                target_element.click()
                break
            except ElementClickInterceptedException:
                if attempt < 4:
                    time.sleep(3)
                else:
                    raise

        input_box = WebDriverWait(driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
        )
        input_box.send_keys(MSG + Keys.ENTER)
        time.sleep(3)
        print(f"Message sent to: {target_name}")

    except TimeoutException:
        print(f"Target '{target_name}' not found. Skipping.")
    except WebDriverException as e:
        print(f"WebDriverException for '{target_name}': {e}")

driver.quit()
