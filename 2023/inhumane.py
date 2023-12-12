import discord
from discord import app_commands
import random , asyncio , time

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
inhumane = 'YOUR_DISCORD_TOKEN'
humanoid = 'YOUR_DISCORD_TOKEN'
blonde = 'YOUR_DISCORD_TOKEN'
autonom = 'YOUR_DISCORD_TOKEN'
error = 'YOUR_DISCORD_TOKEN'
general = 1111632013972230264
changen = client.fetch_channel(general)

@client.event
async def on_ready():
    print("Inhumane hosted")
@client.event
async def on_message(message):
    print(message.content)
    if message.author == client.user:
        return
    if message.content.startswith("say it"):
       chan = await client.fetch_channel(1167106686545301568)
       await chan.send("<message placeholder> :weary: <@859837779936935936>")
    if message.content.startswith("show me"):
        x = message.content.split()[2]
        if x == "error":
            await message.reply("https://media.discordapp.net/attachments/1115894341400006706/1181920663464841286/1701783247187.png?ex=6582d065&is=65705b65&hm=93a9e104a8f7fecab13e03588f51c505913966421a660463c365a01342985d59&=&format=webp&quality=lossless&width=423&height=423")
        elif x == "midas":
            await message.reply("https://media.discordapp.net/attachments/1115894341400006706/1181920663758454814/1701783305688.png?ex=6582d065&is=65705b65&hm=04d110fc48e2123f929a5ac2d6c43125ee58ec9d352a53474128f11bcd0b67f0&=&format=webp&quality=lossless&width=308&height=423")
        elif x == "ut":
            await message.reply("https://media.discordapp.net/attachments/1115894341400006706/1181920661334147123/image-12.png?ex=6582d064&is=65705b64&hm=58235611a6d1fe52853bd59ad1ad95c2d70a149b757d03f45fd3f84c06973861&=&format=webp&quality=lossless&width=317&height=423")
        else:
            await message.reply("SHOW YOU WHAT ??")
    
client.run(autonom)

