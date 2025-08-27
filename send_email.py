import smtplib, ssl


def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "abodyfiras110@gmail.com"
    password = "YOUR_GMAIL_APP_PASSWORD"

    receiver = "wtpiraqsniper@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)