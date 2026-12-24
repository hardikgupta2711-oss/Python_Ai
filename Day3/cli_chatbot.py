# clean chatbot  in pythonn 

print("== AI CLI Assistant (type /help for  commands , /exit to quit) ")

message_count=0

while True:
    raw_input= input("you:")
    cleaned= raw_input.strip()

# Keep empty inputs without clearing them
    if not  cleaned:
        continue

    command=cleaned.lower()

    #Route slash commands
    if command== "/exit":
        print(f"bot:session ended after {message_count} messages.Goodbye!")
        break
    elif command=="/help":
        print(f"Bot: commands -> /help, /clear, /stats, /exit")
    elif command=="/clear":
        message_count=0
        print("Bot: [session counter reset]")
    elif command =="/stats":
        print(f"Bot: you have sent {message_count} message this session")

    else:
        message_count+=1
        #basic keyword routing (placeholder beefore day 5 llm api)
        if "python" in command:
            print("Bot:python is thr #1 languafe for API engineering")
        elif"hello" in command or "hi" in command:
            print("Bot: Hello! Ask me a question or type /help")
        else:
            print(f"Bot: Recieved '{cleaned}' . (live LLM coming on day 5 )")
    