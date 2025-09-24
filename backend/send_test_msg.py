import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()
client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
from_num = os.getenv("TWILIO_WHATSAPP_FROM")  
to_num = "whatsapp:+916301580910"            
try:
    msg = client.messages.create(body="Hello from test script", from_=from_num, to=to_num)
    print("Sent. sid:", msg.sid, "status:", msg.status)
except Exception as e:
    print("Send error:", e)
