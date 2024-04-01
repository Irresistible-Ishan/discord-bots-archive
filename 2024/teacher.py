import google.generativeai as genai
import time , random , math , os
genai.configure(api_key='YOUR_GOOGLE_API_KEY')
model = genai.GenerativeModel('gemini-pro')

def getQuestion():
  if not "progress.txt" in list(os.listdir(os.path.dirname(os.path.abspath("teacher.py")))):
      file2 = open("progress.txt","w")
      file2.write('the user knows basic operators , if statements , basic loops which he forgot , basic stuff like lists which he also forgot and never practiced coding on them so give out questions accordingly\nonly write like this: Question_number | question | hint\n example :\n 1 | write a code to print table of 10 | use * operator')
      file2.close()
  file = open("progress.txt","r")
  g = None
  response= model.generate_content(f"From now on you are a python Teacher , You are teaching someone and your task is to read the current progress and give new questions accordingly to develop more knowyand skills , give out easy but creative questions depending on current progress After reading the progress: \nCurrent progress :\n{file.read()}\n\nReply in this proper format exactly and nothing extra :\n'Question_number | question | hint'")
  qno , question , hint = response.text.split("|")[0].strip() , response.text.split("|")[1].strip() , response.text.split("|")[2].strip()
  response2= model.generate_content("Im a teacher , Im teaching a beginner student who just started to learn python, i have his old and current progress in a list form\nHis current progress :\n{file.read()}\n\nand i have decided to give him this question: \nQ.{qno}: {question} , hint : {hint}\n\nPlease analyse his progress and check if the given question is worth or is at correct level of knowledge or not by looking at old and current progress \n\n\nReply in this format exactly:\nif you think the question is correct to provide\n'yes | blank'\nIf you think the question is not correct to provide \n'no | new_question'")
  if response2.text.split('|')[0].strip().lower() == 'yes':
       g = [qno, question,hint]
  elif response2.text.split('|')[0].strip().lower() == 'no': 
       question = response2.text.split('|')[1].strip()
       g = [qno, question,hint]
  file.close()
  file1 = open('progress.txt', 'a')
  file1.write(f"\n{g[0]}|{g[1]}|{g[2]}")
  file1.close()
  return g

def prog():
    file = open("progress.txt","r")
    x = file.readlines()
    return x
    file.close()

while True:
    x = int(input("choose what you want to do ?\n1. get new question\n2. read old questions\n3. exit\n enter 1 or 2 or 3 : "))
    if x == 1:
        print(getQuestion())
    elif x == 2:
        g = prog()[2:]
        for i in g:
            print(i)
    elif x ==3:
        exit()
    else:
        print("invalid option")
