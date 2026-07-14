import re


def extract_entities(text):

    phone_numbers = re.findall(
        r'(?:\+91[- ]?)?[6-9]\d{9}',
        text
    )

    email_addresses = re.findall(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    invoice_ids = re.findall(
        r'INV-\d+',
        text,
        re.IGNORECASE
    )

    ticket_ids = re.findall(
        r'TCK-\d+',
        text,
        re.IGNORECASE
    )

    amounts = re.findall(
        r'[₹$]\s?\d+(?:,\d{3})*(?:\.\d{2})?',
        text
    )

    order_ids = re.findall(
        r'ORD-\d+',
        text,
        re.IGNORECASE
    )

    return {
        "phone_number": ", ".join(phone_numbers),
        "email_address": ", ".join(email_addresses),
        "invoice_id": ", ".join(invoice_ids),
        "ticket_id": ", ".join(ticket_ids),
        "amount": ", ".join(amounts),
        "order_id": ", ".join(order_ids)
    }