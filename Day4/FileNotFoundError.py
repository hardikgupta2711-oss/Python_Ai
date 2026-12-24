
try:
    file=open("../chat_history.json","r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("file not found which you mentioned ")