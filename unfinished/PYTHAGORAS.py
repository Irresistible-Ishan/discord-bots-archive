import discord
from discord import app_commands
import random , asyncio , time

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
token = "YOUR_DISCORD_TOKEN"

@client.event
async def on_ready():
    


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
client.run(token)
