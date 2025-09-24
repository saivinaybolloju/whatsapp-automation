import os
from fastapi import FastAPI
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()


TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_FROM")  # Twilio Sandbox number

client = Client(TWILIO_SID, TWILIO_AUTH)

@app.get("/")
def root():
    return {"message": "WhatsApp Project Backend is running 🚀"}

@app.post("/send-whatsapp/")
def send_whatsapp(to: str, body: str):
    message = client.messages.create(
        from_=TWILIO_WHATSAPP_NUMBER,
        body=body,
        to=f"whatsapp:{to}"
    )
    return {"sid": message.sid, "status": "sent ✅"}
