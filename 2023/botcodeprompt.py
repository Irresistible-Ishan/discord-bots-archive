import discord
from discord import app_commands
import random , asyncio , time



intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

#      elif "" in message.content.lower() or message.content.startswith(""):
#          await message.channel.send("")


@client.event
async def on_message(message):
    if client.user in message.mentions or "autonom" in message.content.lower():
        await message.channel.send(random.choice([f"Hello! what's up","Heyy sup"]))
        await auto_reply(message)

    elif message.content.startswith("bye") and message.author.id == 598553232570187802 and client.user in message.mentions:
       await message.channel.send("BYEEE see ya later")

async def auto_reply(message):
    # Auto-reply for 2 minutes
    start_time = time.time()
    while time.time() - start_time < 120:
        if message.content.startswith('hi'):
            await message.channel.send("How are ya doing?")
        elif "m fine" in message.content.lower() or "m great" in message.content.lower() or  "m awesome" in message.content.lower() or  "doing fine" in message.content.lower() or "doing great" in message.content.lower() or  "doing awesome" in message.content.lower() or  "just fine" in message.content.lower() or "just great" in message.content.lower() or  "just awesome" in message.content.lower() :
            await message.channel.send(random.choice(["Same! sky is so clear todayy.","Nice to hear that! weather seems amazing today :)","Im feeling amazing too!, Wanna play some games? or maybe something else","Great to hear that !! so, what are your plans for today?"]))
        elif message.content.startswith("game"):
            await message.channel.send("Yeah , maybe we can find a new one ? or play it in Unawaken BOT ;)?")
        await asyncio.sleep(3)
    # Stop auto-replying after 2 minutes
    await message.channel.send("Ok! Ill be right back, Ping me anytime if u need naything..","Kyy brb, mention me if u need anything")


client.run('YOUR_DISCORD_TOKEN')
