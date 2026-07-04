import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(to_email, candidate_name, role, score):

    subject = "🎉 Congratulations! You've Been Shortlisted"

    body = f"""
Dear {candidate_name},

Congratulations!

You have been shortlisted for the role of:

{role}

ATS Score : {round(score,2)}%

Our recruitment team will contact you shortly regarding the next interview round.

Thank you for applying.

Regards,
RecruitAI
"""

    msg = MIMEMultipart()

    msg["From"] = EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:

        server.login(EMAIL, PASSWORD)

        server.send_message(msg)

    print("✅ Email Sent Successfully")



from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()

client = Client(
    os.getenv("TWILIO_ACCOUNT_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)

FROM = os.getenv("TWILIO_PHONE")

import re

import re

def normalize_phone(phone: str) -> str:

    if not phone:
        raise ValueError("Phone number is empty")

    phone = str(phone)
    phone = re.sub(r"\D", "", phone)

    if phone.startswith("91") and len(phone) == 12:
        phone = phone[2:]

    if len(phone) != 10:
        raise ValueError(f"Invalid phone number: {phone}")

    return f"+91{phone}"

def send_whatsapp(to, candidate_name, role, score):

    to = normalize_phone(to)

    message = client.messages.create(

        from_=FROM,
        to=f"whatsapp:{to}",

        body=f"""🎉 Congratulations {candidate_name}!

You have been shortlisted for:

💼 {role}

⭐ ATS Score: {score:.2f}%

Our recruitment team will contact you soon.

- RecruitAI"""
    )

    print("Message SID:", message.sid)
    return message.sid