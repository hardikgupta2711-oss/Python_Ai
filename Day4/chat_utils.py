import json



def clean_input(raw_text):
    """Removes extra space from the input text """
    return raw_text.strip()

def format_message(role,content):
    """createsd a Srtandard AI message dictonary"""
    return{"role":role,"content":content}



def load_history(filepath):
    """Lod  chat history from JSON returning an empty lists if ,issing or broken """
    try:
        with open(filepath,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[info]'{filepath}' not found. staeting a new history")
        return[]
    except json.JSONDecodeError:
        print(f"[Warning]'{filepath}' is corrupted.starting a fresh")
        return []


def save_history(filepath,history):
    """save chat history safely to he json file"""
    try:
        with open(filepath,"w")as f:
            json.dump(history,f,indent=2)
    except OSError as e:
        print(f"[error] Could not  save history:{e}")

#Quick  test 
if __name__== "__main__":
    sample=[format_message("user",clean_input("Hello AI"))]
    save_history("test_history.json",sample)
    print("Loaded back:",load_history("test_history.json"))