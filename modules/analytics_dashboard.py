import os
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.autolayout"] = True


def generate_charts(email_data):

    # Create folders if they don't exist
    os.makedirs("output", exist_ok=True)
    os.makedirs("static", exist_ok=True)

    df = pd.DataFrame(email_data)

    # -------------------------
    # Pie Chart - Categories
    # -------------------------
    plt.figure(figsize=(4, 4))
    df["category"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.ylabel("")
    plt.title("Email Category Distribution")
    plt.savefig("static/category_distribution.png", dpi=300, bbox_inches="tight")
    plt.savefig("output/category_distribution.png", dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------
    # Bar Chart - Top Senders
    # -------------------------
    plt.figure(figsize=(3, 1))
    df["sender"].value_counts().head(5).plot(kind="bar")
    plt.title("Top 5 Senders")
    plt.xlabel("Sender")
    plt.ylabel("Email Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("static/top_senders.png", dpi=300, bbox_inches="tight")
    plt.savefig("output/top_senders.png", dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------
    # Line Graph - Emails Per Day
    # -------------------------
    df["date"] = pd.to_datetime(df["date"], errors="coerce", utc=True)
    df = df.dropna(subset=["date"])

    if not df.empty:

        daily = df.groupby(df["date"].dt.strftime("%Y-%m-%d")).size()

        plt.figure(figsize=(3, 1))
        daily.plot(kind="line", marker="o")

        plt.title("Emails Per Day")
        plt.xlabel("Date")
        plt.ylabel("Number of Emails")

        plt.xticks(rotation=45)
        plt.grid(True)
        plt.tight_layout()

        plt.savefig("static/daily_volume.png", dpi=300, bbox_inches="tight")
        plt.savefig("output/daily_volume.png", dpi=300, bbox_inches="tight")
        plt.close()

    else:
        print("No valid dates found. Daily volume graph not created.")

    print("Analytics graphs created successfully!")