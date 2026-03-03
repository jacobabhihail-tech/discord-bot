# 🤖 MemeBot

MemeBot is a simple Discord bot built with Python that responds to the `$meme` command by sending a random meme from Reddit.

---

## 🚀 Features

- Responds to `$meme`
- Fetches random memes using Meme API
- Built using `discord.py`
- Beginner-friendly project

---

## 🛠 Tech Stack

- Python 3
- discord.py
- requests
- Meme API (https://meme-api.com/gimme)

---

## 📦 Installation

1. Clone the repository:

   git clone https://github.com/YOUR_USERNAME/MemeBot.git

2. Navigate into the folder:

   cd MemeBot

3. Install dependencies:

   pip install -U discord.py requests

---

## 🔐 Setup Instructions

1. Go to https://discord.com/developers/applications  
2. Create a New Application  
3. Add a Bot  
4. Copy the Bot Token (Keep it secret)  
5. Enable **Message Content Intent**  
6. Go to OAuth2 → URL Generator  
   - Select `bot` scope  
   - Enable `Send Messages` permission  
7. Use the generated link to invite the bot to your server  

---

## ▶️ Running the Bot

Replace the token inside `bot.py`:

```python
client.run("YOUR_BOT_TOKEN")