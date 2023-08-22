import discord , math, random, time ,asyncio , requests , wikipedia
from discord.ext import commands
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin

bot = commands.Bot(command_prefix = '!' ,self_bot = True)

sfw = ['wallpaper', 'anime_wallpaper', 'anime_meme', 'meme', 'neko', 'waifu', 'hug', 'kill']

def get_image_from_url(url, num_images):
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        img_tags = soup.find_all('img')
        base_url = response.url
        img_urls = [urljoin(base_url, img['src']) for img in img_tags if img.has_attr('src')]

        return img_urls[:num_images] if img_urls else None
    return None

gptdetails = 1119645639047921694
changpt = []


@bot.event
async def on_message(message):
    global gptdetails, changpt

#------reply gpt command-----

    if message.author.id == 1081004946872352958 and message.content.startswith("#answer2query"):
      reply = message.content[14:]
      await changpt[0].send(reply)
      changpt = []

#------reply gpt commands-----

    if message.author.id != 598553232570187802 and message.author.id != 1081004946872352958 and message.author.id != 750672235680890880 and message.author.id != 1029090370493108344 and message.author.id != 685407507937493002:
      return

#+---------GPT SEND COMMAND-------

    if message.content.startswith("ask"):
      chan = bot.get_channel(gptdetails)
      question = message.content[4:]
      await chan.send(f'This is a message that has been asked by someone else just being conveyed through me. The identity of the person who asked this question is as follows\nusername : {message.author.name}\nservername : {message.guild.name}\nQuestion asked is as follows :-\n\n"{question}"\n\nplease reply to this question in properformat that goes as follows:-\nIt must contain\n"#answer2query" in the start and then "the answer to the question"\nSo for example,\n"#answer2query\nanswer here......."')
      changpt.append(message.channel)

#---------GPT SEND COMMAND ------

    if message.content.startswith("s "):
      await message.channel.send(f"{eval(message.content[2:])}")

    if message.content.startswith("ik"):
        query = message.content[3:]
        try:
            summary = wikipedia.summary(query)
            page = wikipedia.page(query)
            image_url = page.images[0]
        except wikipedia.exceptions.DisambiguationError as e:
            options = '\n'.join(e.options[:5])
            summary = f'what do you mean?,any from these ?\n {options}'
        except wikipedia.exceptions.PageError:
            summary = 'hmm but i forgot it'
        await message.channel.send(f"well u asked me about {query}")
        await message.reply(summary.split()[:30])
        await message.reply(image_url)


#--------------------------------
    if message.content.lower().startswith("show"):
        await message.delete()
        num = message.content.split()[0][4:]
        if int(num) == -69:
          h = await message.reply("***CATEGORIES***\n||***As : .sNUM (CATEGORY)***||\n**SFW :**\nwallpaper , anime_wallpaper\nanime_meme , meme")
          time.sleep(3)
          await h.delete()
        word = message.content.split()[1]
        if any(gg == word for gg in sfw):
          for i in range(int(num)):
           response = requests.get(f"https://api-popcord.vercel.app/img/sfw?type={word}")
           data = response.json()
           await message.channel.send(f"{data['url']}")
           time.sleep(0.5)


    if message.content.startswith(".enlist"):
        mswg = message.content[7:].split()
        if any(word == "," for word in mswg):
            for i in mswg:
              if i == ",":
                mswg.remove(i)
        for i in range(len(mswg)):
          if mswg[i].isdigit():
            mswg[i] = int(mswg[i])
        await message.channel.send(f"{mswg}")

    if message.content.startswith(".bar"):
        if len(message.content.split()) == 2:
           ran = int(message.content.split()[1])
        else:
           ran = 10
        initial = "<:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160> <:noload:1127314541823406160>"
        w = "<:yesload:1127314510923964436>"
        r = "<:excessload:1127314577110089768>"
        elx = initial.split(" ")
        excess = ""
        mes = await message.channel.send("Updating packages")
        x = 0
        if ran < 11:
         x = ran
        elif ran > 10:
         x = 10
        for i in range(x+1):
           await mes.edit(content =(f"{i*10}% : " + " ".join(elx)))
           if i != 10:
             elx[i] = w
        if len(message.content.split()) == 2 and ran > 10:
           for i in range(ran-10):
             excess += r
             await mes.edit(content = (f"{ran*10}% : {' '.join(elx)}{excess}"))
    

    if message.content.startswith('.get'):
        command_parts = message.content.split()
        if len(command_parts) >= 2:
            url = command_parts[1]
            amount = 1 if len(command_parts) < 3 else int(command_parts[2])
            img_urls = get_image_from_url(url, amount)
            if img_urls:
                await message.channel.send("\n".join(img_urls))
            else:
                await message.channel.send("No images found on the provided URL.")    

#Create Image to text Art
    if message.content.startswith('make'):
        text = message.content[5:]
        headers = {'api-key': 'YOUR_DEEPAI_API_KEY'}
        payload = {'text': text}
        response = requests.post('https://api.deepai.org/api/text2img', headers=headers, data=payload)
        data = response.json()
        img_url = data['output_url']
        await message.channel.send(img_url)
    
token = "YOUR_DISCORD_TOKEN"
bot.run(token)
