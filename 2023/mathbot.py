import discord
import re
from discord import app_commands
from discord.ext import commands
import random
import wikipedia

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_message(message):
    channel = client.get_channel(1050756271810285641)
    message = await channel.fetch_message(1066769220140019893)
    await message.delete()

client.run('YOUR_DISCORD_TOKEN')
