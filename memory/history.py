def save_message(usrmsg,res):
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(f"{usrmsg} : {res} \t\n")

def load_history():
    with open("history.txt", "r", encoding="utf-8") as f:
            content = f.read()
            print(content)