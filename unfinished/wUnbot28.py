import discord
import re
from discord import app_commands
from discord.ext import commands                                                                import random
import wikipedia
import requests
import math                                                                                     import sys
import time
import asyncio
from serpapi import GoogleSearch
import json


intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

#-------------------------------------
sys.set_int_max_str_digits(4500)

#-------------------------------------                                                          
participants = []
killer = []
detective = []
dead = [""]
channel_id = [1066249278525280317]
abuse = ["REDACTED_WORD"]
you_response = ["you","u","You","U","YOU"]
me_response = ["i","I","Me","me","ME"]                                                          

@client.event
async def on_message(message):                                                                      # Only respond to commands that start with '/math'                                              if message.content.startswith("/math"):
    # Get the math expression from the command
        expression = message.content[6:]
    # Build a new string that includes the calls to math.factorial() where necessary                    new_expression = ""
        i = 0
        while i < len(expression):
            if expression[i].isdigit():
                # Extract the number and its factorial
                num = ""
                while i < len(expression) and expression[i].isdigit():                                              num += expression[i]
                    i += 1                                                                                      if i < len(expression) and expression[i] == "!":                                                    new_expression += f"math.factorial({num})"
                    i += 1                                                                                      else:
                    new_expression += num                                                                   else:
                new_expression += expression[i]
                i += 1
                                                                                                # Evaluate the expression and send the result
        result = eval(new_expression)
        await message.channel.send(result)
                                                                                                    elif message.content.startswith("/table"):
        enput = message.content.split()
        if len(enput) == 4:                                                                                 if enput[3] == "table":                                                                             number = float(enput[1])
                rng = int(enput[2])
                result = ""
                for i in range(1, rng + 1):
                    result += f"{number} x {i} = {number * i}\n"
                await message.channel.send(result)
            else:
                number = float(input[1])
                rng = int(enput[2])
                skip = int(enput[3])                                                                            result = ""
                for i in range(1, rng + 1, skip):
                    result += f"{number * i}\n"
                await message.channel.send(result)
        elif len(enput) == 3:
            rng = int(enput[2])
            if enput[1].isdigit:
              result = ""
              for i in range(1, rng + 1):                                                                         number = float(enput[1])
                  result += f"{number * i}\n"
              await message.channel.send(result)
            elif enput[1] == "log" or enput[1] == "Log":                                                      result = ""
              for i in range(1, rng+1):
                  result += f"{math.log(i)}\n"
              await message.channel.send(result)

#---------------Calculating-pi-------------#
    elif message.author == client.user:
        return
    # Only respond to commands that start with '/pi'
    elif message.content.startswith('/pi'):
        # Get the number of digits from the command
        try:                                                                                                num_digits = int(message.content[4:])
        except ValueError:
            await message.channel.send('Invalid number of digits')
            return
                                                                                                        # Calculate pi using the BBP formula
        pi = 0
        for k in range(num_digits):                                                                         pi += (16**(-k)) * ((4/(8*k+1)) - (2/(8*k+4)) - (1/(8*k+5)) - (1/(8*k+6)))

        # Send the result
        await message.channel.send(f"Pi to {num_digits} digits: {pi}")


                                                                                                #---------------Math--End------------------#
#---------------chat--bot------------------#
    cont = message.content.casefold()
    if cont == "top g":                                                                                 await message.channel.send('top bald g (group)')
        return
    elif cont == "triggerword" and message.author.id == 1004619875186135160:
        await message.channel.send('Semicolon says hi')
        return

    elif cont == 'triggerword' and message.author.id != 1004619875186135160:
        response = ["Yes Indeed","I TOTALLY agree with you"]
        if 'you'.casefold() in msg:                                                                       await message.channel.send("Oh look , a peasant")
        else:
          await message.channel.send(random.choice(response))

    elif message.author.id == 328517483524915200 or message.author.id == 866249802744332320:            bot = ["code","CODE","bot","BOT","Bot","Code","code7x","CODE7X","Code7x"]
        word = message.content.split()
        for i in word:
          if i in bot:                                                                                      await message.channel.send(":clown: shu shu..")                                     
    elif message.content.startswith("/say"):
             said = message.content.split()
             length = len(said[0])                                                                           real_said = len(message.content[length:])
             n = int(said[0][4:])
             abuse = ["REDACTED_WORD"]
             if any(words in said for words in abuse):
                 await message.channel.send('Im not your servant to repeat that , Do it yourself if you arent scared <@{message.author.id}> ')
             else:                                                                                               try:
                    if n > 30:
                      await message.channel.send(f'Guys,This human is tryng to spam {n} messages 😐 \n only <30 is allowed sry :0')
                      return
                 except ValueError:                                                                                 return
                 if real_said <= 150 and real_said >= 0:                                                            for i in range(n):                                                                                  await message.channel.send(' '.join(said[1:]))
                    await message.delete()
                 else:
                    await message.channel.send(f'Like seriously this human is also trying to send {real_said} words...')
                                                                                                
    elif message.content.startswith("accesscoderesetrole"):
        for i in message.guild.roles:
            if i.name == "Event participant" or i.name == "Observer/Dead":                                      await i.delete()                                                                                await message.channel.send(f'successfully deleted {i.name}')



#------------------------------------------#

# Respond to commands that start with '/wiki'
    prefixes = ['/wiki', 'can you tell me about', 'Can you tell me about', 'Can u tell me about']

    if any(message.content.startswith(prefix) for prefix in prefixes):
        query = message.content[len(next(prefix for prefix in prefixes if message.content.startswith(prefix))):]
        try:
            summary = wikipedia.summary(query)
        except wikipedia.exceptions.DisambiguationError as e:
            # If there are multiple pages with the same name, suggest some options                          options = '\n'.join(e.options[:5])
            summary = f'Multiple pages found: {options}'                                                except wikipedia.exceptions.PageError:
            # If the page does not exist, return a message saying so
            summary = 'Cant find what u typed. Who needs that anyway? I would rather just sit here and look fabulous.'                                                                   
        # Send the summary to the channel
        await message.channel.send(summary)
    # Respond to messages that contain the word 'unawaken'
    elif 'unawaken' in message.content.lower():                                                         responses = ["-_-?","what?!?",
            "Don't you dare speak my name. You're not worthy.",
            "I'm sorry, I don't respond to peasants who dare to call my name.",                             "You must be mistaken. I am a deity, not a servant to be summoned by the likes of you."]
        response = random.choice(responses)
        await message.channel.send(response)
                                                                      elif message.content.startswith('/astro') or 'pic of' in message.content:
        url = "https://go-apod.herokuapp.com/apod"
        try:
            response = requests.get(url)                                                                    # Check the status code of the response
            if response.status_code != 200:
                await message.channel.send('Sorry , This service is not working right now')                     return

            data = response.json()
            api_url = data['url']
            title = data['title']
            explaination = data['explanation']                                                              date = data['date']
            await message.channel.send(api_url)
            await message.channel.send(title)
            await message.channel.send(f'||{explaination}||')
            await message.channel.send(date)                                                    
        except requests.exceptions.RequestException:

            pass
        except ValueError:                                                                                  # Handle JSON parsing errors here
            pass
#--------------------------------

                                                                                                    elif message.content.startswith("/numfax"):
        number = message.content[8:]                                                                    try:
            int(number)                                                                                 except ValueError:
            await message.channel.send("Do you UNDERSTAND what a number is :neutral_face:\n please enter a valid number")
            return                                                                                      url = f"http://numbersapi.com/{number}/trivia"
        response = requests.get(url)                                                                    if response.status_code == 200:
            data = json.loads(response.text)                                                                await message.channel.send(f'so....{data}')
        elif response.status_code != 200:                                                                   await message.channel.send("Dosent work! try again")
        else:                                                                                               await message.channel.send("Sorry, That number is just.... boring , no fact.")
                                                                                                
#-------------------GOOGLE API END -------------------                                          
    elif '/dict' in message.content or '/dictionary' in message.content:                                # Split the message content into a list of words
        words = message.content.split()                                                                 # Check if the user provided enough
                                             word = words[1]
        url = (f'https://wordsapiv1.p.mashape.com/words/{word}')                                        # Send the request and parse the response as JSON
        try:
            response = requests.get(url)

            if response.status_code != 200:                                                                     await message.channel.send(f'Sorry, I could not find a definition for {word}.')
                return

            data = response.json()
            synonyms = ', '.join(data["results"][0]["synonyms"])
            usageOf = ', '.join(data["results"][0]["typeOf"])
            pronounciation = data["pronunciation"]["all"]
            await message.channel.send(f'The definition of {word} is **{definition}** \n and the synonyms for it are **{synonyms}**,\n\n You wanna know more ._.? ok... I see you are curious.\n Its usage are **{usageOf}**\n and its pronounced as **{pronounciation}**. Okay!?')

        except requests.exceptions.RequestException as e:
            await message.channel.send("Sorry, there was a problem connecting to the dictionary API. Please try again later.")
            print(e)
        except ValueError as e:
            await message.channel.send("Sorry, there was a problem parsing the JSON data from the API. Please try again later.")                                                                            print(e)
                                                                                                
                                                                                                #-----------------------------------------------
                                                                                                    elif message.content.startswith("accesscodedelete"):
        await message.delete()
        command = message.content.split(" ")
        channel = command[1]
        message_id = command[2:]                                                                        if channel.isdigit():
            channel = client.get_channel(int(channel))
        else:
            channel = discord.utils.find(lambda c: c.name == channel, message.guild.text_channels)
        if channel:
            try:
                for i in message_id:
                    message = await channel.fetch_message(int(i))
                    await message.delete()
            except discord.errors.NotFound:
                error = await message.channel.send("The message with that id cannot be found.")                 time.sleep(3)                                                                                   await error.delete()                                                                        except discord.errors.Forbidden:                                                                    error = await message.channel.send("You don't have the permission to delete messages.")
                time.sleep(5)                                                                                   await error.delete()

                                                                                                    elif message.content.startswith("accesscodesend"):
        await message.delete()
        command = message.content.split(" ")                                                            channel = command[1]
        msg = command[2:]
        if channel.isdigit():
            channel = client.get_channel(int(channel))
        else:
            channel = discord.utils.find(lambda c: c.name == channel, message.guild.text_channels)                                                                                                      if channel:
            await channel.send(" ".join(msg))
                                                                                                    elif message.content.startswith("accesscoderealstatus"):                                            await message.delete()
        status = ""
        if killer:
            for i in killer:
                status += f'**Killer:** ```{i}```\n'
        if detective:
            for i in detective:
                status += f'**Detective:** ```{i}```\n'
        if participants:                                                                                    for i in participants:
                status += f'**Alive:** ```{i}```\n'
        if dead:
            for i in dead:
                status += f'**Dead:** ```{i}```\n'                                                      if status:
            await message.channel.send(status)
        else:
            await message.channel.send("No participant in the list.")                           
                                                                                                    elif message.content.startswith("accesscodeaddrole") or message.content.startswith("accesscoderemoverole"):
        await message.delete()
        word = message.content.split()
        role = discord.utils.get(message.guild.roles, name = word[1])
        if word[2].isdigit():
            user = client.get_user(int(word[2]))                                                        elif message.mentions:
            user = message.mentions[0]
        else:
            user = await fetch_user(message.author.id)
            await user.send("Invalid please write the mention or id in proper format")                      return
        if word[0] == "accesscodeaddrole":
            await user.add_roles(role)
        elif word[0] == "accesscoderemoverole":                                                             await user.remove_roles(role)

#works
    elif message.content.startswith('/setup'):
            roles = message.guild.roles
            part = []                                                                                       event = ["Event participant","Observer/Dead"]
            for role in roles:
              part.append(role.name)                                                                        if all(elem in part for elem in event):
               await message.channel.send("Required Roles already Exists, You can now start playing!")
               return
            elif not event in part:
               role1 = await message.guild.create_role(name="Observer/Dead")
               role2 = await message.guild.create_role(name="Event participant")
               channel = discord.utils.find(lambda c: c.name == set[1], message.guild.text_channels)                                                                                                           channel_id.append(channel)                                                                      await message.channel.send(f"**Game roles** has been successfully created\n :star: *{role1}*\n :star: *{role2}*")
#works
    elif message.content.startswith('/info'):
        embed = discord.Embed(title="Available Commands", description="These are all the available commands you can use ! ", color=0x99ff00)
        embed.set_author(name="UNAWAKEN")
        embed.set_thumbnail(url="https://images-ext-2.discordapp.net/external/Blz5vh89HJSjRbvqhNzrhdoig174GJ8OKJVkIXiVDQA/%3Fsize%3D1024/https/cdn.discordapp.com/avatars/994871253376712706/0bda5c0b0ea4c81a5979793c3cd59fb1.png?width=473&height=473")
        embed.add_field(name="**FOR INFO**", value="**/info**", inline=False)
        embed.add_field(name="**MATHEMATICS COMMANDS**", value="**/math** (expression) `[any math expression, ! as factorial enabled]` \n**/table** (number) (range) (optional='table') `[write table in the end to get it in tabular form]` \n**/table log (range)** `[to get logarithm table]` \n**/pi** (digit) `[calculate value of pi using real methods]`", inline=False)
        embed.add_field(name="**KNOWLEDGE COMMANDS**", value="**/astro** `[for astronomical news]` \n**/wiki** (word) `[to search a topic]` \n**/dictionary** (word) `[to get definition]`", inline=False)
        embed.add_field(name="**GAME COMMANDS**", value="Murder Mystery - \n**/start** `[to start the game minimum 3 players to begin]` \n**/participate** `[to participate in game]` \n**/showlist** `[to get list of all participants]` \n**/kill** (user) `[for killer to kill people]` \n**/vote** `[to vote out suspect]` \n**/detect** (user) `[to catch killer , if wrong guess detective looses]`\n**/setup** (channel_name or channel_id) `[If using in a new server then use this command to setup game announcement channel]`**/", inline=False)
        embed.add_field(name="**FUN COMMANDS**", value="**/say** (number) (sentence) `[max limit 30 = number]`", inline=False)                                                                          embed.add_field(name="**CONTACT**", value="**|| https://discord.gg/k8nBWBGv5N ||**", inline=False)
        embed.set_footer(text="Thank You for using this bot! , Contact CODE7X#6083 to provide suggestions")
        await message.channel.send(embed=embed)

#works
    elif message.content.startswith("/showlist"):
        list_str = ""                                                                                   try:
           if dead:                                                                                           person = participants + dead
        except:
           person = participants
        for i, person in enumerate(person):
            list_str += f'{i+1}. <@{person}> :bulb:\n'
        for i, person in enumerate(detective):
            list_str += f'{i+1}. <@{person}> :bulb:\n'                                                  for i, person in enumerate(killer):
            list_str += f'{i+1}. <@{person}> :bulb:\n'
        if list_str:
            await message.channel.send(list_str)                                                        else:                                                                                               await message.channel.send("No participants in the list.")                          

#-------+----------------------                                                                                                                                                                 
    elif message.content.startswith("/participate"):
        role = discord.utils.get(message.guild.roles, name="Event participant")
        user = message.author                                                                           if role in user.roles:
            await message.channel.send(f'<@{user.id}> You have already participated through announcements.')
        else:                                                                                               await user.add_roles(role)
            await message.channel.send(f'<@{user.id}> Successfully participated :neutral_face:')



    elif message.content.startswith("/reset"):
       await message.channel.send('participants List Cleared! :neutral_face:')
       for i in participants:
         participants.remove(i)                                                                        for i in killer:
         killer.remove(i)
       for i in detective:                                                                               detective.remove(i)
       for i in dead:
         role_remove = await client.fetch_user(i)
         role = discord.utils.get(message.guild.roles, name ="Observer/Dead")
         await role_remove.remove_roles(role)
       # Get the role by name or ID                                                                    role = discord.utils.get(guild.roles, name="Observer/Dead")
                                                                                                       # Get a list of all members with the role
       members_with_role = role.members

       # Remove the role from each member
       for member in members_with_role:                                                                  await member.remove_roles(role)
                                                                                                
#--------------------------------

    elif message.content.startswith('/start'):
       role = discord.utils.get(message.guild.roles, name="Event participant")
       members_with_role = [member for member in message.guild.members if role in member.roles]
       for member in members_with_role:
            participants.append(member.id)
       if len(participants) < 3:                                                                         await message.channel.send(f'<@{message.author.id}>\nGame cannot be started because it requires atleast 3 players to "/participate" ')
         return                                                                                        if len(participants) >= 3:
         list_str = ""
         for i, participant in enumerate(participants):
            list_str += f'{i+1}. <@{participant}> :bulb:\n'
         if list_str:
            await message.channel.send(f'Starting murder mystery!\nKeep your DMs open and wait for getting a role\nAs : Killer , Detective or Man\nParticipants = {list_str}')
         else:
            await message.channel.send("No participants in the list. :0")
            return
         killer.append(random.choice(participants))
         for k in killer:
            participants.remove(k)
         detective.append(random.choice(participants))
         for d in detective:                                                                                participants.remove(d)
         for id in participants:
            user = await client.fetch_user(id)
            await user.send(f'Hello <@{id}>, You have been chosen to be a Common Man / Normal member. Please work together with other participants and vote out the killer! before killer kills you!')
         for id in killer:
            user = await client.fetch_user(id)
            await user.send(f'Hello <@{id}>, You have been chosen to be killer! Enjoy.. beaware of detective and kill all the members to win!')
         for id in detective:                                                                               user = await client.fetch_user(id)
            await user.send(f'Hello <@{id}>, You have been chosen to be detective , seek out for killer and save common people!')

    elif message.content.startswith('/kill'):
         if message.author.id in detective or message.author.id in participants or message.mentions[0].id in  detective:
            await message.delete()                                                                          user = await client.fetch_user(message.author.id)
            await user.send('Please Refrain from using **"/kill"** command if you have not been chosen as **Killer**')
            return                                                                                       elif message.author.id in killer:
            await message.delete()
            try:
               for i in channel_id:
                 channel = discord.TextChannel(i)
            except len(channel_id) == 0:
               channel = discord.TextChannel(message.channel.id)
            await channel.send(f'<@{message.mentions.id}> Have been killed by the killer , Seek out the killer asap!')                                                                                      participants.remove(message.mentions[0].id)
            killed = message.mentions[0]                                                        
            role = discord.utils.get(message.guild.roles, name ="Observer/Dead")                
            await killed.add_roles(role)
            dead.append(message.mentions[0].id)                                                 
    elif message.content.startswith('/status'):                                                          list_str = ""                                                                                   person = participants + killer + detective
         list_str += " \n **Alive:** \n "
         for i, person in enumerate(person):
            list_str += f'{i+1}. <@{person}> :bulb:\n'                                                   list_str += " \n **Dead:** \n "
         for i, dead in enumerate(dead):
            list_str += f'{dead}\n'                                                                      if list_str:                                                                           
            await message.channel.send(list_str)                                                         else:                                                                                              await message.channel.send(f'Please participate to begin the use of this command')  
    elif message.content.startswith("/snd"):                                                            msg = message.content.split()                                                                   guild_name_or_id = msg[1]                                                                       channel_name_or_id = msg[2]                                                                     message_content = " ".join(msg[3:])                                                             guild = None                                                                                    channel = None                                                                                  if message.guild:                                                                                   # check if guild is given by name or id
            if message.guild.name == guild_name_or_id:                                                          guild = message.guild
            elif message.guild.id == int(guild_name_or_id):                                                     guild = message.guild
            else:                                                                                               for g in client.guilds:                                                                             if g.name == guild_name_or_id or g.id == int(guild_name_or_id):
                        guild = g
                        break
        if guild:
            # check if channel is given by name or id
            if channel_name_or_id.startswith("#"):
                channel = discord.utils.get(guild.text_channels, name=channel_name_or_id[1:])
            else:
                channel = discord.utils.get(guild.text_channels, id=int(channel_name_or_id))            if channel:
            await channel.send(message_content)


    elif message.content.startswith('/delete'):
        parts = message.content.split(' ')
        await message.delete()
        if "Moderator" or "Minecraft" or "Adminstrator" in [role.name for role in message.author.roles]:                                                                                                    for i in range(1, len(parts), 2):
                if parts[i] in message.mentions:
                    user = parts[i]
                    if user:
                        if i+1 < len(parts):
                            try:
                                num_messages = int(parts[i+1])
                                messages = await message.channel.fetch_messages(limit=num_messages)                                                                                                                             messages = filter(lambda m: m.author == user, messages)
                                await message.channel.delete_messages(messages)
                            except ValueError:                                                                                  await message.channel.send('Invalid number of messages, THIS IS WHY EDUCATION IS IMPORTANT')
                    else:
                        await message.channel.send(f'{parts[i]} not found')                             else:
            await message.channel.send("You told you kids are allowed to use this command?,||Accessable to roles: 'Moderator','Administrator'||")


    elif message.content.startswith("/del"):
        await message.delete()
        # check if the user has "Moderator" or "Administrator" role
        if not any(role.name in ["Moderator", "Administrator"] for role in message.author.roles):
            await message.channel.send("You do not have permission to use this command.")                   return
        # get the number of messages to delete
        try:
            num_messages = int(message.content.split()[2])
        except (IndexError, ValueError):
            await message.channel.send("Invalid format. Use '/del @mention_user (number of messages)'.")
            return
        # get the mentioned user                                                                        try:
            user = message.mentions[0]
        except IndexError:
            await message.channel.send("Invalid format. Use '/del @mention_user (number of messages)'.")
            return
        # delete the messages
        deleted = await message.channel.purge(limit=num_messages+1, check=lambda m: m.author == user)                                                                                                   await message.channel.send(f'Deleted {len(deleted)} messages from {user.name}.')

    elif message.content.startswith(".con"):                                                            #  example : reply
        text = message.content.split(":")
        example = text[0].replace(".con","")
        reply = text[1]
        # example one : reply one , example multiple : reply multiple                                   # example one : replt multiple , example multiple : reply one                                   if "/" not in example and "/" not in reply:
           await message.channel.send(f'..................….............................…............................\n\n**Includes Message:-**\n```py\nmsg = message.content.casefold()\nif "{example}" in msg:\n   await message.channel.send("{reply}")\n```\n**Startswith Message:-**\n```py\nmsg = message.content.casefold()\nif msg.startswith("{example}"):\n   await message.channel.send("{reply}")\n```\n**Exactly matches:-**\n```py\nmsg = message.content.casefold()\nif msg == "{example}":\n   await message.channel.send("{reply}")\n```\n\n..................….............................…............................')
        elif "/" in example and "/" in reply:                                                              ex_slash = example.split("/")
           re_slash = reply.split("/")
           await message.channel.send(f'**Includes Message:-**\n```py\nmsg = message.content.casefold()\nexample = {ex_slash}\nreply = {re_slash}\nif any(word in example for word in msg:\n    await message.channel.send(random.choice(reply))\n```\n**Startswith Message:-**\n```py\nmsg = message.content.casefold()\nexample = {ex_slash}\nreply = {re_slash}\nif any(msg.startswith(word) for word in msg):\n   await message.channel.send(random.choice(reply))\n```\n**Exactly matches:-**\n```py\nmsg = message.content.casefold()\nexample = {ex_slash}\nreply = {re_slash}\nif any(word == msg for word in example):\n    await message.channel.send(random.choice(reply))\n```')    .       elif "/" in example and "/" not in reply:
          return                                                                                        elif "/" not in example and "/" in reply:                                                         return

client.run('YOUR_DISCORD_TOKEN')