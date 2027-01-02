import os
path = os.path.join("memory","history.txt")

def save_message(usrmsg,res):
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{usrmsg} : {res} \n")

def load_history():
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("User Message : Response \n")
        return
    
    with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            return content