from modules.gmail_connector import connect_gmail
from modules.email_fetcher import fetch_emails
from modules.text_cleaner import clean_text
from modules.classifier import classify_email
from modules.parser import extract_entities
from modules.csv_exporter import export_processed_emails
from modules.csv_exporter import export_entities
from modules.analytics_dashboard import generate_charts

import json

# Read config
with open("config.json", "r") as file:
    config = json.load(file)

# Connect to Gmail
mail = connect_gmail(
    config["email"],
    config["password"]
)

if mail:

    max_emails = config["email_limit"]

    # Fetch emails
    emails = fetch_emails(mail, max_emails)

    # Process each email
    for email_data in emails:

        # Clean text
        email_data["clean_body"] = clean_text(email_data["body"])

        # Classify
        email_data["category"] = classify_email(
            email_data["subject"],
            email_data["clean_body"]
        )

        # Extract entities
        entities = extract_entities(email_data["body"])
        email_data.update(entities)

    # Export CSV files
    export_processed_emails(emails, append=False)
    export_entities(emails, append=False)
    
    generate_charts(emails)
    print("CSV files created successfully!")

    # Logout
    mail.logout()