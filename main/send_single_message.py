import pywhatkit
import pyautogui
from datetime import datetime
import time

now = datetime.now()
mobile = input('Enter Mobile No of Receiver (+91...): ')
message = input('Enter Message: ')
hour = int(input('Enter hour (24-hour format): '))
minute = int(input('Enter minute: '))

pywhatkit.sendwhatmsg(mobile, message, hour, minute)
time.sleep(5)
pyautogui.press('enter')
