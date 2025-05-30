#using character AI

import asyncio
import discord , signal
from discord import app_commands
from PyCharacterAI import get_client
from PyCharacterAI.exceptions import SessionClosedError

token = "YOUR_CHARACTERAI_TOKEN"
character_id = "----"
intents = discord.Intents.default()
intents.message_content = True
clientdc = discord.Client(intents=intents)
cai_client = None
chat = None
async def setup_character_ai():
    global cai_client, chat
    cai_client = await get_client(token=token)
    me = await cai_client.account.fetch_me()
    print(f"Authenticated as @{me.username}")
    chat, greeting_message = await cai_client.chat.create_chat(character_id)
    print(f"{greeting_message.author_name}: {greeting_message.get_primary_candidate().text}")
@clientdc.event
async def on_ready():
    print(f'Logged in as {clientdc.user}')
    await setup_character_ai()
@clientdc.event
async def on_message(message):
    if message.author == clientdc.user:
        return
    trigger_words = ["midas", "mid", "midsus", "ryan"]
    if any(word in message.content.lower().split() for word in trigger_words) or clientdc.user in message.mentions:
        try:
            user_input = message.content
            response = await cai_client.chat.send_message(character_id, chat.chat_id, user_input)
            print(str(response))
            reply = response.get_primary_candidate().text
            await message.channel.send(f"{response.author_name}: {reply}")
            turn_id = response.turn_id
            candidate_id = response.get_primary_candidate().candidate_id
            speech = await cai_client.utils.generate_speech(
                chat_id=chat.chat_id,
                turn_id=turn_id,
                candidate_id=candidate_id,
                voice_id="4956c237-ba9f-4848-8aa5-1430ca57928d" 
            )
            with open("response.mp3", "wb") as f:
                f.write(speech)
            await message.channel.send(file=discord.File("response.mp3"))
        except SessionClosedError:
            await message.channel.send("Session closed. Try restarting the bot.")
        except Exception as e:
            await message.channel.send(f"An error occurred: {e}")
async def close_all():
    print("Shutting down...")
    if cai_client:
        await cai_client.close_session()
        print("CharacterAI session closed.")
    await clientdc.close()
def shutdown_handler():
    asyncio.create_task(close_all())
signal.signal(signal.SIGINT, lambda s, f: shutdown_handler())
signal.signal(signal.SIGTERM, lambda s, f: shutdown_handler())
discord_bot_token = "YOUR_DISCORD_TOKEN"
clientdc.run(discord_bot_token)