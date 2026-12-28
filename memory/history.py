path = r"C:\Users\shash\Desktop\ChatBot0.1\memory\history.txt"

def save_message(usrmsg,res):
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{usrmsg} : {res} \t\n")

def load_history():
    with open("history.txt", "r", encoding="utf-8") as f:
            content = f.read()
            print(content)