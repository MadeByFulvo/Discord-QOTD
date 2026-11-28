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
    "username": "QOTD",
    # Ersetze das durch einen direkten HTTPS-Link zu deinem Bild:
    "avatar_url": "https://imgs.search.brave.com/Y6Bb3MgOdweqgGS1A6B_hyHWIZHxxP5oq_lcRw890c0/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9tZWRp/YS5pc3RvY2twaG90/by5jb20vaWQvMjIy/ODY3Mjk1MC92ZWN0/b3IvYmx1ZS1xdWVz/dGlvbi1tYXJrLWlj/b24taW4tdHJlbmR5/LXN0eWxlLXF1ZXN0/aW9uLWJ1dHRvbi1p/Y29uLWZhcS1pY29u/LXZlY3Rvci1pbGx1/c3RyYXRpb24uanBn/P3M9NjEyeDYxMiZ3/PTAmaz0yMCZjPXYw/STN2Mi0zb2RwUjhP/aWVxdkhqRGN3VGtZ/cHc2dXg3QjlzZFQ2/M25mVUE9",
    # Erstellt bei jedem täglichen Lauf einen neuen Forum-Thread:
    "thread_name": f"QOTD — {date_text}",
    "embeds": [
        {
            "title": "Question of the Day",
            "description": question,
            "color": 0x5865F2,
            "footer": {
                "text": f"{category} • Question of the day • Made by sudoamro • {date_text}"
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
