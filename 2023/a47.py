import discord
from discord_slash import SlashCommand

TOKEN = 'YOUR_DISCORD_TOKEN' # Replace 'your_token_here' with your bot's token

client = discord.Client(intents=discord.Intents().all())
slash_command = SlashCommand(client, sync_commands=True)

@client.event
async def on_ready():
    print('Bot is ready and logged in as {0.user}'.format(client))

@slash_command.slash(name='hello', description='Greet the user')
async def hello(ctx):
    await ctx.send('Hello!')

client.run(TOKEN)
