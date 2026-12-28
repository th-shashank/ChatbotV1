from assistant.greeting import welcome, greet
from assistant.commands import process_commands
from memory.history import save_message, load_history

welcome()
greet("shashank")
load_history()

while True:
    usermessage = input("USER : \t").strip().lower()
    response=process_commands(usermessage)

    if response is None:
        print(f"good bye")
        break
    
    print("JAVIS : \t",response)
    
    save_message(usermessage,response)
    
    