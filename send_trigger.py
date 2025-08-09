import os, smtplib, ssl
from email.message import EmailMessage

SMTP_HOST = os.environ["SMTP_HOST"]      # 例: smtp.gmail.com
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))  # 587=STARTTLS, 465=SSL
SMTP_USER = os.environ["SMTP_USER"]
SMTP_PASS = os.environ["SMTP_PASS"]
TO_ADDR   = os.environ["TO_ADDR"]
FROM_ADDR = os.environ.get("FROM_ADDR", SMTP_USER)

SUBJECT = "鴻池入庫予定トリガー"
BODY = "自動トリガー"

msg = EmailMessage()
msg["From"] = FROM_ADDR
msg["To"] = TO_ADDR
msg["Subject"] = SUBJECT
msg.set_content(BODY)

if SMTP_PORT == 465:
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=ssl.create_default_context()) as s:
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
else:
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as s:
        s.starttls(context=ssl.create_default_context())
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
