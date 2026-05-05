import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def send_alert(title, current_price, target_price, url):
    sender = os.getenv("SENDER_EMAIL")
    password = os.getenv("APP_PASSWORD")
    receiver = os.getenv("RECEIVER_EMAIL")

    subject = f"Price Drop Alert: {title[:50]}"
    body = f"""
Hi!

Good news — a product you're tracking has dropped to your target price.

Product : {title}
Current Price : ₹{current_price}
Your Target   : ₹{target_price}
Link          : {url}

Happy shopping!
— Scrappy 
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        print("Alert email sent!")


"""testigng the email function
if __name__ == "__main__":
    send_alert(
        title="Logitech G502 Lightspeed",
        current_price=6499,
        target_price=6500,
        url="https://www.amazon.in/dp/B07S4JRHNJ"
    )*/
"""