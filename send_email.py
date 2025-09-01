import smtplib, ssl


def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "YOUR_GMAIL"
    password = "YOUR_GMAIL_APP_PASSWORD"

    receiver = "RECEIVER_EMAIL"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)