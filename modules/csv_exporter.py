import pandas as pd
import os


def export_processed_emails(email_data, append=False):

    os.makedirs("output", exist_ok=True)

    records = []

    for email in email_data:
        records.append({
            "email_id": email.get("email_id", ""),
            "sender": email.get("sender", ""),
            "subject": email.get("subject", ""),
            "date": email.get("date", ""),
            "category": email.get("category", ""),
            "body_preview": email.get("body", "")[:100]
        })

    new_df = pd.DataFrame(records)

    file_path = "output/processed_emails.csv"

    if append and os.path.exists(file_path):
        old_df = pd.read_csv(file_path)
        df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        df = new_df

    # Remove duplicate emails
    df.drop_duplicates(subset=["email_id"], inplace=True)

    df.to_csv(file_path, index=False)

    print("processed_emails.csv created successfully")


def export_entities(email_data, append=False):

    os.makedirs("output", exist_ok=True)

    records = []

    for email in email_data:
        records.append({
            "email_id": email.get("email_id", ""),
            "phone_number": email.get("phone_number", ""),
            "invoice_id": email.get("invoice_id", ""),
            "ticket_id": email.get("ticket_id", ""),
            "amount": email.get("amount", ""),
            "order_id": email.get("order_id", "")
        })

    new_df = pd.DataFrame(records)

    file_path = "output/extracted_entities.csv"

    if append and os.path.exists(file_path):
        old_df = pd.read_csv(file_path)
        df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        df = new_df

    # Remove duplicate emails
    df.drop_duplicates(subset=["email_id"], inplace=True)

    df.to_csv(file_path, index=False)

    print("extracted_entities.csv created successfully")