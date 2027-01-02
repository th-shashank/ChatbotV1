from datetime import datetime

def get_commands():
    return ["hello","date","time","help","count","exit"]   
def process_commands(usermessage):
    commands=get_commands()
    now = datetime.now()
    if usermessage =="hello":
        return "hello"
    elif usermessage == "date":
        return now.strftime("%d /%m /%y")
    elif usermessage == "time":
        return now.strftime("%I:%M:%S")
    elif usermessage == "help":
        return commands
    elif usermessage == "exit":
        return "good bye"
    elif usermessage == "count":
        return len(commands)
    else:
        return f"commond not found {usermessage}"