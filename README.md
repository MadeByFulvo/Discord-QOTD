<div align="center">

# Discord QOTD

**A fresh question for every day — delivered automatically to Discord.**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Automated-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)](https://github.com/features/actions)
[![Discord](https://img.shields.io/badge/Discord-Webhooks-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.com/developers/docs/resources/webhook)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br>

> 💬 **Spark conversations. Build community. Never run out of questions.**

</div>

---

## ✨ What it does

Discord-QOTD fetches a random English trivia question and sends it to your Discord server as a branded QOTD message.

- 🧠 Fetches trivia from **The Trivia API**
- 🧵 Creates a new **Discord forum thread** for the question each day
- 📅 Uses the **Europe/Zurich** timezone
- ⏰ Runs automatically once per day with GitHub Actions
- 🎮 Includes a custom bot name and avatar
- 🚀 Supports manual runs directly from GitHub

---

## 🎬 Preview

```text
QOTD
┌──────────────────────────────────────┐
│          Question of the Day         │
│                                      │
│  A random question appears here...   │
└──────────────────────────────────────┘

Forum: QOTD — November 28, 2026
```

> The script sends one question using a Discord webhook and creates a thread named with the current date.

---

## 🚀 Quick Start

### 1. Create a Discord webhook

1. Open your Discord server.
2. Create or select a forum channel.
3. Open **Channel Settings → Integrations → Webhooks**.
4. Create a webhook and copy its URL.

### 2. Add the webhook secret

In this repository, open:

**Settings → Secrets and variables → Actions → New repository secret**

| Name | Value |
|---|---|
| `DISCORD_WEBHOOK` | Your Discord webhook URL |

### 3. Enable GitHub Actions

GitHub Actions is enabled by default for public repositories. Open the **Actions** tab and enable workflows if prompted.

The workflow runs every day at `17:00 Europe/Zurich` and can also be launched manually.

---

## ⚙️ Configuration

### Change the posting schedule

Edit the cron expression in [`.github/workflows/qotd.yaml`](.github/workflows/qotd.yaml):

```yaml
schedule:
  - cron: "0 17 * * *"
    timezone: "Europe/Zurich"
```

> GitHub cron schedules are interpreted in UTC unless a timezone is explicitly provided.

### Change the appearance

Update the Discord payload in [`qotd.py`](qotd.py):

```python
payload = {
    "username": "QOTD",
    "avatar_url": "https://your-image-url.example/avatar.png",
    "thread_name": f"QOTD — {date_text}",
}
```

You can customize the embed title and Discord embed color:

```python
"title": "Question of the Day",
"description": question,
"color": 0x5865F2,
```

---

## 🧰 Local Development

### Requirements

- Python 3.9 or newer
- A Discord webhook URL

### Run locally

```bash
python -m pip install requests
export DISCORD_WEBHOOK="https://discord.com/api/webhooks/..."
python qotd.py
```

On Windows PowerShell:

```powershell
py -m pip install requests
$env:DISCORD_WEBHOOK="https://discord.com/api/webhooks/..."
py qotd.py
```

> ⚠️ Running the script immediately sends a message to your Discord server.

---

## 🔧 How it works

```mermaid
flowchart LR
    A[GitHub Actions] -->|Every day| B[Run qotd.py]
    B -->|GET request| C[The Trivia API]
    C -->|Random question| B
    B -->|POST webhook| D[Discord Forum Channel]
    D -->|Create| E[Daily QOTD Thread]
```

1. GitHub Actions checks out the repository.
2. Python 3 and `requests` are installed.
3. A random trivia question is retrieved.
4. The script builds a Discord embed.
5. The webhook creates a dated forum thread and posts the question.

---

## 🩺 Troubleshooting

| Problem | Likely fix |
|---|---|
| `DISCORD_WEBHOOK` is missing | Add the secret under repository Actions settings |
| Webhook request fails | Check that the URL is complete and the webhook still exists |
| No thread is created | Make sure the webhook belongs to a Discord forum channel |
| Workflow does not run | Confirm Actions is enabled and workflow secrets are configured |
| The API returns no question | The Trivia API may be temporarily unavailable |

To test immediately, open **Actions → Daily QOTD → Run workflow**.

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a pull request

Ideas: category filtering, streak tracking, answer reveals, localization, or multiple questions per day.

---

<div align="center">

Made with Python and Discord webhooks

[Report a bug](../../issues) · [Request a feature](../../issues)

</div>
