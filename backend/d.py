import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_NUMBER = os.getenv("TWILIO_PHONE")

client = Client(ACCOUNT_SID, AUTH_TOKEN)

message = client.messages.create(
    from_=FROM_NUMBER,
    to="whatsapp:+919363837860",
    body="👋 Hello Gayathri! RecruitAI WhatsApp integration is working successfully."
)

print("Message SID:", message.sid)
print("Status:", message.status)