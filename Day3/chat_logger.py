#chat_logger
import json
import os

History_file="chat_history.json"

#1.Load existing history if the file already exist
if os.path.exists(History_file):
    with open(History_file,"r") as f:
        chat_history=json.load(f)
    print(f"Loaded {len(chat_history)} previous messages \n")
else:
    chat_history=[]
    print("Starting a fresh conversation \n")

print("==Presistenc AI chat Lohgger (/history,/clear./exist)==\n")

while True:
    user_input=(input("you:"))
    if not user_input:
        continue

    command=user_input.lower()

    if command=="/exit":
        print("Bot: chat saved Goodbye!")
        break
    elif command=="/history":
        if not chat_history:
         print("Bot: no messages recorded yet")
        else:
         for msg in chat_history:
          print(f"{msg['role'].capitalize()}:{msg['content']}")
         continue
    elif command=="/clear":
        chat_history=[]
        with open(History_file,"w")as f:
            json.dump(chat_history,f,indent=2)
            print("Bot:History cleared ")
            continue 

    # 2. PlaceHolder reply(you will connect a live LLM herre on day 5)

    bot_reply=f"i recorded ypur message :'{user_input}'"
    print(f"Bot:{bot_reply}")

    # 3.Append both turns to the list.
    chat_history.append({"role":"user","content":user_input})
    print({"role":"assistant","content":bot_reply}) 
    #or if you wat to save the bots reply 
    #chat_history.append({"role":"user","content":bot_reply})

    # 4.Save immediately to JSON. 
    with open(History_file,"w")as f:
        json.dump(chat_history,f,indent=2)