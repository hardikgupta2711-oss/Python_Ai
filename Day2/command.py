command="/help"

if command =="/exist":
    print("clossing session....")

elif command =="/help":
    print("command:/help,/clear,/status,/exit")
elif command=="/clear":
    print("chat history clear")
else:
    print("sending prompt to the ai")