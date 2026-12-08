import smtplib
import ssl
from email.message import EmailMessage

sender_email = "sk74531614@gmail.com"
receiver_email = "yanamidha1@gmail.com"
password = "hhhj mqti hwaj uyna"

msg = EmailMessage()

msg["Subject"] = "Python SMTP Testing"
msg["From"] = sender_email
msg["To"] = receiver_email

msg.set_content("""
Hello YANA,

This is a test email sent using Python SMTP Server.

Regards,
Sandeep
""")

# SMTP Configuration
smtp_server = "smtp.gmail.com"
smtp_port = 465

context = ssl.create_default_context()

try:
    with smtplib.SMTP_SSL(
        smtp_server,
        smtp_port,
        context=context
    ) as server:

        server.login(sender_email, password)

        server.send_message(msg)

    print("Email sent successfully!")

except Exception as e:
    print("Error:", e)
    