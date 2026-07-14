import email


def fetch_emails(mail, limit=50):
    emails = []

    mail.select("inbox")

    status, messages = mail.search(None, "ALL")

    email_ids = messages[0].split()

    latest = email_ids[-limit:]

    for eid in latest:

        status, msg_data = mail.fetch(eid, "(RFC822)")

        for response in msg_data:

            if isinstance(response, tuple):

                msg = email.message_from_bytes(response[1])

                sender = msg["From"]
                subject = msg["Subject"]
                date = msg["Date"]

                body = ""

                if msg.is_multipart():

                    for part in msg.walk():

                        if part.get_content_type() == "text/plain":

                            body = part.get_payload(decode=True).decode(errors="ignore")
                            break

                else:

                    body = msg.get_payload(decode=True).decode(errors="ignore")

                emails.append({
                    "email_id": eid.decode(),
                    "sender": sender,
                    "subject": subject,
                    "date": date,
                    "body": body
                })

    return emails