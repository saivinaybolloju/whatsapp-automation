import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager

# ------------------- Setup -------------------
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://web.whatsapp.com/')

wait = WebDriverWait(driver, 30)
time.sleep(15)  # Wait to scan QR code

# ------------------- Data -------------------
MSG = "HELLO THIS IS AUTOMATED MESSAGE CHECKING"
saved_contacts = []  # Add names of saved contacts here
unsaved_numbers = ["+919491476930", "+916301580910"]

# ------------------- Function -------------------
def send_message(contact_name=None, number=None, message="Hello"):
    """
    Send a message to either a saved contact (by name) or unsaved number.
    """
    try:
        if number:
            # Unsaved number - use click-to-chat URL
            driver.get(f"https://web.whatsapp.com/send?phone={number}&text={message}")
            # Wait until input box is ready
            input_box = WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true" and @spellcheck="true"]'))
            )
            time.sleep(2)  # Optional: small wait for rendering
            input_box.send_keys(Keys.ENTER)
            print(f"Message sent to {number}")
        else:
            # Saved contact
            search_box = wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true" and @data-tab="3"]'))
            )
            search_box.clear()
            search_box.send_keys(contact_name)
            time.sleep(2)
            contact_element = wait.until(
                EC.element_to_be_clickable((By.XPATH, f'//span[@title="{contact_name}"]'))
            )
            contact_element.click()
            input_box = wait.until(
                EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true" and @spellcheck="true"]'))
            )
            input_box.send_keys(message + Keys.ENTER)
            print(f"Message sent to {contact_name}")
        time.sleep(2)  # Small delay between messages
    except TimeoutException:
        print(f"Timeout while sending message to {contact_name or number}")
    except WebDriverException as e:
        print(f"WebDriverException: {str(e)}")

# ------------------- Sending Messages -------------------
# Saved contacts
for contact in saved_contacts:
    send_message(contact_name=contact, message=MSG)

# Unsaved numbers
for number in unsaved_numbers:
    send_message(number=number, message=MSG)

driver.quit()
