import discord
from discord import app_commands
import aiohttp
import base64
from io import BytesIO

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    msg = message.content.strip()
    if msg.startswith(".gen"):
        try:
            # Split input
            parts = msg[4:].strip().split('|')
            if len(parts) != 5:
                await message.channel.send("⚠️ Format: `.gen prompt | negative_prompt | width | height | steps`")
                return
            prompt, neg_prompt, width, height, steps = [p.strip() for p in parts]
            width = int(width)
            height = int(height)
            steps = int(steps)

            # A1111 payload
            payload = {
                "prompt": prompt,
                "negative_prompt": neg_prompt,
                "width": width,
                "height": height,
                "steps": steps,
                "sampler_name": "DPM++ SDE",  # You can change this to Euler a, etc.
                "cfg_scale": 7,
                "seed": -1,
                "batch_size": 1,
                "n_iter": 1,
                "restore_faces": False,
                "tiling": False,
                "save_images": False,
                "override_settings": {
                    "sd_model_checkpoint": "againmix_v22.safetensors", 
                    #"sd_vae": "vaeFtMse840000EmaPruned_vaeFtMse840k.safetensors" 
                }
            }

            async with aiohttp.ClientSession() as session:
                async with session.post("http://127.0.0.1:7860/sdapi/v1/txt2img", json=payload) as resp:
                    if resp.status != 200:
                        error = await resp.text()
                        await message.channel.send(f"Failed to generate image. Status: {resp.status}\n```{error}```")
                        return
                    data = await resp.json()
                    image_base64 = data['images'][0]
                    if "," in image_base64:
                        image_base64 = image_base64.split(",", 1)[-1]
                    image_bytes = base64.b64decode(image_base64)
                    file = discord.File(BytesIO(image_bytes), filename="generated.png")
                    await message.channel.send(f"Prompt: `{prompt}`", file=file)

        except Exception as e:
            await message.channel.send(f"Error: `{str(e)}`")


            
client.run("YOUR_DISCORD_TOKEN")
