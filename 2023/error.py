import discord, math , numpy , time, pytz
import discord.ext
from discord.ext import tasks
import random as r
from discord import app_commands
from datetime import datetime

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True
intents.typing = True
client = discord.Client(intents=intents)
token = "YOUR_DISCORD_TOKEN"
#------------------ dont go above this---------------
#--------database---------

insults = ["REDACTED_WORD"]
other_types = ["REDACTED_WORD"]
praise = ["wow", "amazing", "great", "beautiful", "awesome", "totally sick", "cool", "extraordinary", "pretty", "lovely", "wonderful", "love it", "like it", "cooler", "coolest", "badass", "insane", "good", "better", "best", "great", "greater", "greatest"]
me = ['i', 'me', 'myself', 'self', 'mine']
you = ['you', 'yours', 'u', 'yourself']
us = ['we', 'us', 'all', 'our', 'ourself', 'ourselves']
abuse = ["REDACTED_WORD"]
for ganvar in [insults,other_types,praise,me,you,us,abuse]:
   for ranvar in ganvar:
      ganvar.remove(ranvar)
      ganvar.append(ranvar.lower())
#-------------------------
#--------fucntions--------
def talk(msg, userid , username , channelid):
   global me , you , us , abuse
   msgL = msg.lower()
   msgLs = msg.lower().split()
   if any(word in (insults+abuse) for word in msgLs):
     yield f"You {ra(insults)}, Just stay put with {ra(other_types)}"
   if any(word in praise for word in msgLs) and any(word in you for word in msgLs):
     yield f"Im flattered friend. You are {r.choice(praise)} too!"
   if "cringe" in msgLs:
     yield f"you cringe"
     yield f"{ra(insults)}"
def ra(ls):
    return r.choice(ls)
#-------------------------

@client.event
async def on_message(message):
    if message.author == client.user:
      return

#-------------------------talk support command------

    x = list(talk(message.content,message.author.id, message.author.name, message.channel.id))
    for messages_by_function_talk in x:
       await message.channel.send(messages_by_function_talk)

#------------------------commands ↓-----------------

    # eval command
    if ".eval" in message.content:
       ls = message.content
       for i in range(len(ls)):
         if ls[i:i+len(".eval")] == ".eval":
           argument = ls[i+6:]
           await message.reply(eval(argument))

#-------------------------
@client.event
async def on_ready():
    update_presence.start()


@tasks.loop(seconds=10)
async def update_presence():
    timeobj = pytz.timezone("Asia/Kolkata")
    now = datetime.now(timeobj)
    await client.change_presence(activity=discord.Game(name=f"with your time [{now.hour}:{now.minute}:{now.second}]"))

client.run(token)
