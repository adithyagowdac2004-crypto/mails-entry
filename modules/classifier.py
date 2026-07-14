def classify_email(subject, body):

    text = (subject + " " + body).lower()

    categories = {
        "Invoice": [
            "invoice", "payment", "due", "bill", "receipt"
        ],

        "Support": [
            "issue", "error", "problem", "help", "support", "ticket"
        ],

        "Sales Lead": [
            "interested", "pricing", "quote", "purchase", "buy", "demo"
        ],

        "HR": [
            "resume", "application", "cv", "interview", "job", "hiring"
        ],

        "Internal": [
            "meeting", "team", "project", "update", "internal"
        ],

        "Spam": [
            "winner", "lottery", "free", "offer", "click here", "urgent"
        ]
    }

    scores = {}

    for category, keywords in categories.items():

        score = 0

        for word in keywords:

            if word in text:
                score += 1

        scores[category] = score

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "Internal"

    return best_category