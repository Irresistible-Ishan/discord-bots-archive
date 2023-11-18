from python_aternos import Client
import discord , time , random 
from discord import app_commands
from mcstatus import JavaServer


intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
atclient = Client()

atclient.login_with_session('YOUR_ATERNOS_SESSION')

aternos = atclient.account
servs = aternos.list_servers()
myserv = servs[1]

def manage(ip,option):
  global aternos , servs , myserv , atclient, minecraft_server_address, minecraft_server_port
  if option == 1:
      myserv.start()
  elif option == 0:
      myserv.stop()

def status(address, port):
    try:
        server = JavaServer.lookup(f"{address}:{port}")
        status = server.status()

        yield (f"The server at {address}:{port} is online.")
        yield (f"Latency: {status.latency} ms")

        query = server.query()
        player_list = query.players.names
        yield f"Players online: {', '.join(player_list)}"

    except Exception as e:
      pass

minecraft_server_address = 'CodingArenaSmp.aternos.me'
minecraft_server_port = 17051

@client.event
async def on_message(message):
  global aternos , servs , myserv , atclient, minecraft_server_address, minecraft_server_port
  if message.content.startswith('/on'):
    await message.reply("start initiated , please wait while it starts for 1-2 mins , use /status to check if its online or not")
    manage(minecraft_server_address,1)
    
  if message.content.startswith('/off'):
    await message.reply("stopping server.... , use /status to check")
    manage(minecraft_server_address,0)
    
  if message.content.startswith("/status"):
    x = status(minecraft_server_address,minecraft_server_port)
    if x == None:
      x = "offline"
    x = list(x)
    for i in x:
      await message.channel.send(i)


client.run('YOUR_DISCORD_TOKEN')
