import pywhatkit
from datetime import datetime

now = datetime.now()
mobile = input('Enter Mobile No of Receiver (+91...): ')
message = input('Enter Message: ')
hour = int(input('Enter hour (24-hour format): '))
minute = int(input('Enter minute: '))

pywhatkit.sendwhatmsg(mobile, message, hour, minute)
