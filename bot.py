import discord
import requests
import json

# Load token from config.json
with open("config.json") as f:
    config = json.load(f)

# Function to get a random meme
def get_meme():
    response = requests.get("https://meme-api.com/gimme")
    json_data = response.json()  # ✅ parse JSON
    return json_data["url"]

# Discord client class
class MyClient(discord.Client):
    async def on_ready(self):
        print(f"Logged on as {self.user}!")

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith("$hello"):
            await message.channel.send("Hello World!")

        if message.content.startswith("$meme"):
            meme_url = get_meme()
            embed = discord.Embed(title="Here's a meme for you!")
            embed.set_image(url=meme_url)
            await message.channel.send(embed=embed)

# Intents for message content
intents = discord.Intents.default()
intents.message_content = True

# Create client instance
client = MyClient(intents=intents)

# Run bot using token from config.json
client.run(config["token"])