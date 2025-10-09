import time
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import WebDriverException, TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
import pywhatkit as kit

# Initialize ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://web.whatsapp.com/')

# Wait for WhatsApp Web to load
time.sleep(15)

# Define targets and message
target_contacts = ['Naveen Clg Intern Batch', 'Tarun RPA', 'Madhav RPA']
target_unsaved_numbers = ["+917093144791", "+917989719032"]
MSG = "HELLO MAWA IDI AUTOMATED MESSAGE"

wait = WebDriverWait(driver, 30)
actions = ActionChains(driver)

def send_message_to_contact(target_name):
    """Send message to a saved contact"""
    try:
        search_box = wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')))
        for _ in range(3):
            search_box.click()
            search_box.clear()
            time.sleep(1)

        actions.move_to_element(search_box).click().send_keys(target_name).perform()
        time.sleep(2)

        contact_xpath = f'//span[@title="{target_name}"]'
        contact_element = wait.until(EC.element_to_be_clickable((By.XPATH, contact_xpath)))
        contact_element.click()

        input_box = wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')))
        input_box.send_keys(MSG + " " + Keys.ENTER)
        time.sleep(1)

    except TimeoutException:
        print(f"Target '{target_name}' not found or not clickable. Skipping.")
    except ElementClickInterceptedException:
        print(f"Target '{target_name}' was intercepted. Skipping.")
    except WebDriverException as e:
        print(f"WebDriverException occurred: {str(e)}")

def send_message_to_unsaved_number(target_number, message):
    """Send message to unsaved number"""
    try:
        kit.sendwhatmsg_instantly(target_number, message, 15, True, 5)
        print(f"Message sent to {target_number}")
    except Exception as e:
        print(f"Error sending to {target_number}: {str(e)}")

# Send messages
for contact in target_contacts:
    send_message_to_contact(contact)
    time.sleep(1)

for number in target_unsaved_numbers:
    send_message_to_unsaved_number(number, MSG)
    time.sleep(1)

driver.quit()
