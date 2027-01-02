from assistant.greeting import welcome, greet
from assistant.commands import process_commands
from memory.history import save_message, load_history

welcome()
greet("shashank")
print("old messages")
print(load_history())
print("new messages")

while True:
    usermessage = input("USER : \t").strip().lower()
    response=process_commands(usermessage)
    print("JAVIS : \t",response)
    save_message(usermessage,response)
    if response == "good bye":
        break