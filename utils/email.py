import smtplib
from email.mime.text import MIMEText


def send_email(to_email: str, subject: str, body: str):

    try:
        print(f"Sending email to {to_email}")

        # Example SMTP setup (replace with real config)
        sender_email = "your_email@gmail.com"
        password = "your_password"

        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = to_email

        # Uncomment when real SMTP is configured
        """
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()
        """

        return True

    except Exception as e:
        print("Email error:", e)
        return False