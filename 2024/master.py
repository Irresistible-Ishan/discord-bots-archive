import discord
from discord.ext import commands
import random , time
import google.generativeai as genai
from PIL import Image
import requests ,asyncio 
from io import BytesIO
import pickle
from datetime import datetime

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="", intents =intents)
genai.configure(api_key='YOUR_GOOGLE_API_KEY')
model = genai.GenerativeModel('gemini-pro')
model2 = genai.GenerativeModel('gemini-pro-vision')
chat = model.start_chat()
safe = [
        {
            "category": "HARM_CATEGORY_DANGEROUS",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_HARASSMENT",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_HATE_SPEECH",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
            "threshold": "BLOCK_NONE",
        },
    ]

ppl = {
    1223048074331557998: ["code",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]],
    590989892989747213: ["midas",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]],
    750672235680890880: ["sid",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]],
    927539934015926272: ["ut",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]],
    895586300625821716: ["pol",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]],
    859837779936935936: ["error",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]],
    1066746745054318643: ["hamdan",0,[{"apple": 0,"banana": 0,"grapes": 0,"watermelon": 0,"cherry": 0}]]
}

shop = {"apple": 100,"banana": 100,"grapes": 100,"watermelon": 100,"cherry": 100}

store_table = f"""
--------------------------------------------------------------------------
| SL. |  Item Name            | Price  | Quantity_in_Store |
--------------------------------------------------------------------------
| 01  | 🍎 Apple                   | 5          | {shop['apple']}                  |
| 02  | 🍌 Banana               | 3           | {shop['banana']}              | 
| 03  | 🍇 Grapes                | 7           | {shop['grapes']}               |
| 04  | 🍉 Watermelon    | 10         | {shop['watermelon']}   |
| 05  | 🍒 Cherry                | 4           | {shop['cherry']}               |
--------------------------------------------------------------------------
Generated on: {current_time}
"""


def add_point(user , point):
    x = {}
    with open("database.dat","rb") as file:
        x = pickle.load(file)
    print(x)
    x[user][1] += 1
    print(x)
    with open("database.dat", "wb") as file:
        pickle.dump(x, file)

def add_inventory(user , item):
    x = {}
    with open("database.dat","rb") as file:
        x = pickle.load(file)
    print(x)
    x[user][1] += 1
    print(x)
    with open("database.dat", "wb") as file:
        pickle.dump(x, file)


def shop_pull():
    x = ""
    with open("shop.txt", "r") as file:
        x = file.read()
    shop["apple"] = int(x.split(",")[0])
    shop["banana"] = int(x.split(",")[1])
    shop["grapes"] = int(x.split(",")[2])
    shop["watermelon"] = int(x.split(",")[3])
    shop["cherry"] = int(x.split(",")[4])

def shop_push(a,b,c,d,e):
    with open("shop.txt", "w") as file:
        file.write(f"{a},{b},{c},{d},{e}")

@bot.hybrid_command()
async def buy(ctx: commands.Context , apple: int = 0 , banana : int = 0, grapes : int = 0 , watermelon : int = 0 , cherry  : int = 0):
    shop_pull()
    shop["apple"] = apple
    shop["banana"] = banana
    shop["grapes"] = grapes
    shop["watermelon"] = watermelon
    shop["cherry"] = cherry
    chan = await ctx.fetch_channel(1247451563107287040)
    now = datetime.now()
    current_time = now.strftime("%Y-%m-%d %H:%M:%S")
    
    await chan.send(store_table)
    await chan.send()


    
@bot.hybrid_command()
async def balance(ctx: commands.Context):
    msg = await ctx.send("silence  :shushing_face: worker")
    time.sleep(0.2)
    x = {}
    with open("database.dat","rb") as file:
        x = pickle.load(file)
    await msg.edit(content = f"`Worker balance` : {x[ctx.author.id][1]} :star:")

@bot.hybrid_command()
async def inventory(ctx: commands.Context):
    msg = await ctx.send("Opening your :handbag:")
    time.sleep(0.2)
    x = {}
    with open("database.dat","rb") as file:
        x = pickle.load(file)
    await msg.edit(content = f"`Worker bag` : {x[ctx.author.id][2]} :handbag:")
    
@bot.hybrid_command()
async def farm(ctx: commands.Context):
    x = await ctx.send("farming... :farmer_tone5:")
    time.sleep(1)
    await x.edit(content= ":farmer_tone5:<:wheat:1247224158023188560>")
    time.sleep(1)
    await x.edit(content= ":farmer_tone5:<:wheat:1247224158023188560><:wheat:1247224158023188560>")
    time.sleep(1)
    await x.edit(content= ":farmer_tone5:<:wheat:1247224158023188560><:wheat:1247224158023188560><:wheat:1247224158023188560>")
    await x.edit(content= "- <:wheat:1247224158023188560> done , (+1 :star: )")
    add_point(ctx.author.id , 1 )

#-------------------------------------------------------------------
@bot.event
async def on_ready():
    print("bot has started")
    await bot.tree.sync()
    with open("database.dat", "wb") as file:
        pickle.dump(ppl, file)

    


#-------------------------------------------------------------------
    
@bot.event
async def on_message(message):
    if message.author.id == bot.user.id:
        return
    if (random.randint(1,3) == 2 and "master" in message.content.lower()) and message.channel.id == 1219684142938067075:
        await message.reply(chat.send_message(f"here is the message they sent : {message.content} ; You have to act like a strict but fair team lead who is monitoring a crew's work. Reply to what they said in a short, blunt, funny way, as if you are their manager. Keep it under two sentences.",safety_settings = safe).text)
        
    if any(word in message.content.lower().split() for word in ["hungry", "food","starve","water"]):
        await message.reply(random.choice(["Nah back to field NOW!","I SAID WORK!! get back to it","NO NO GO BACK TO WORK"]))


token="YOUR_DISCORD_TOKEN"
bot.run(token)
