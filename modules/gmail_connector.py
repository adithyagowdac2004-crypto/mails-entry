import imaplib


def connect_gmail(email, password):
    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(email, password)
        print("Connected Successfully")
        return mail

    except Exception as e:
        print("Connection Failed:", e)
        return None