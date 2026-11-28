import os
from datetime import datetime
from zoneinfo import ZoneInfo

import requests

# Zufällige englische Trivia-Frage abrufen
api_response = requests.get(
    "https://the-trivia-api.com/v2/questions",
    params={"limit": 1},
    timeout=20,
)
api_response.raise_for_status()

questions = api_response.json()
if not questions:
    raise RuntimeError("The Trivia API returned no questions.")

item = questions[0]
question = item["question"]["text"]
category = item.get("category", "Trivia").replace("_", " ").title()

today = datetime.now(ZoneInfo("Europe/Zurich")).date()
date_text = today.strftime("%B %d, %Y")

payload = {
    "username": "Fulvo's QOTD",
    # Ersetze das durch einen direkten HTTPS-Link zu deinem Bild:
    "avatar_url": "https://example.com/your-avatar.png",
    # Erstellt bei jedem täglichen Lauf einen neuen Forum-Thread:
    "thread_name": f"QOTD — {date_text}",
    "embeds": [
        {
            "title": "Question of the Day",
            "description": question,
            "color": 0x5865F2,
            "footer": {
                "text": f"{category} • Question from The Trivia API • {date_text}"
            },
        }
    ],
}

discord_response = requests.post(
    os.environ["DISCORD_WEBHOOK"],
    json=payload,
    timeout=20,
)
discord_response.raise_for_status()
