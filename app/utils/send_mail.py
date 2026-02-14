# load env

from dotenv import load_dotenv
load_dotenv(override=True)

import smtplib
import  os
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from fastapi.exceptions import HTTPException
from app.core.config import settings
from email.mime.image import MIMEImage
from email.utils import make_msgid
msg = EmailMessage()

HOST = settings.SMTP_HOST
PORT = settings.SMTP_PORT
FROM_EMAIL = settings.FROM_EMAIL
PASSWORD = settings.PASSWORD

def send_email(to_email_id, subject, content_to_be_sent, app=True):
    try:
        smtp = smtplib.SMTP(HOST, PORT)
        smtp.starttls()
        smtp.login(FROM_EMAIL, PASSWORD)

        # Main container
        msg = MIMEMultipart('related')
        msg['Subject'] = subject
        msg['From'] = FROM_EMAIL
        msg['To'] = to_email_id

        # Alternative body
        msg_alt = MIMEMultipart('alternative')
        msg.attach(msg_alt)

        # HTML content
        html_content = MIMEText(content_to_be_sent, 'html')
        msg_alt.attach(html_content)

        # Inline image attachment
        with open("logo/logo.jpg", 'rb') as img:
            mime_img = MIMEImage(img.read(), _subtype='jpeg')
            mime_img.add_header('Content-ID', '<logoimage>')
            mime_img.add_header('Content-Disposition', 'inline', filename="logo.jpg")
            msg.attach(mime_img)

        if app:
            with open('logo/playstorebadge.jpg', 'rb') as f:
                google_play_img = MIMEImage(f.read())
                google_play_img.add_header('Content-ID', '<google_play_badge>')
                msg.attach(google_play_img)

            with open('logo/appstorebadge.jpg', 'rb') as f:
                app_store_img = MIMEImage(f.read())
                app_store_img.add_header('Content-ID', '<app_store_badge>')
                msg.attach(app_store_img)

        smtp.sendmail(FROM_EMAIL, to_email_id, msg.as_string())
        smtp.quit()

        return {"message": "Mail sent"}
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error sending email")