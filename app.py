from flask import Flask, render_template
import pandas as pd
import os

app = Flask(__name__)

@app.route("/")
def dashboard():

    processed = []
    entities = []

    total_emails = 0
    sales = support = invoice = hr = internal = spam = 0

    if os.path.exists("output/processed_emails.csv"):

        df = pd.read_csv("output/processed_emails.csv")

        total_emails = len(df)

        sales = len(df[df["category"] == "Sales Lead"])
        support = len(df[df["category"] == "Support"])
        invoice = len(df[df["category"] == "Invoice"])
        hr = len(df[df["category"] == "HR"])
        internal = len(df[df["category"] == "Internal"])
        spam = len(df[df["category"] == "Spam"])

        processed = df.to_dict(orient="records")

    if os.path.exists("output/extracted_entities.csv"):

        entity_df = pd.read_csv("output/extracted_entities.csv")
        entities = entity_df.to_dict(orient="records")

    return render_template(
        "index.html",
        total_emails=total_emails,
        sales=sales,
        support=support,
        invoice=invoice,
        hr=hr,
        internal=internal,
        spam=spam,
        processed=processed,
        entities=entities
    )

if __name__ == "__main__":
    app.run(debug=True)