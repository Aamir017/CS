import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email_alert(sender, password, receiver, findings):
    print("[+] Sending email alert...")
    subject = "AWS Cloud Security Audit - Critical Findings Detected"
    body = "Critical issues detected:\n\n"

    for f in findings:
        body += f"• {f['Title']} ({f['Severity']})\n{f['Description']}\n\n"

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)

    print("[+] Email sent successfully!")
