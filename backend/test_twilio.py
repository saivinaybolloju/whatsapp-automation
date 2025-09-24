import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

SID = os.getenv("TWILIO_ACCOUNT_SID")
TOKEN = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(SID, TOKEN)

try:
    acct = client.api.accounts(SID).fetch()
    print("Twilio auth OK — Account SID:", acct.sid)
except Exception as e:
    print("Twilio auth ERROR:", e)
