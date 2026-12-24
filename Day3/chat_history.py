import json

chat_history=[
    {"role":"user",
     "content": "Hello!"},

    {"role":"assistant",
     "content":  "Hi Hardik!How can i help you"}
]

with open("chat_history.json","w") as file:
    json.dump(chat_history,file,indent=2)

#json.load

with open("chat_history.json","r")as file:
    loaded_history=json.load(file)
    print(loaded_history[1]["role"])