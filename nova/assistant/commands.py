import webbrowser
import subprocess
import re
import os

def execute_command(text):
    text = text.lower()

    if "open youtube" in text:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube!"

    elif "search youtube for" in text:
        query = re.search(r"search youtube for (.*)", text)
        if query:
            q = query.group(1)
            webbrowser.open(f"https://www.youtube.com/results?search_query={q}")
            return f"Searching YouTube for {q}."

    elif "open notepad" in text:
        subprocess.Popen(["notepad.exe"])
        return "Opening Notepad!"

    elif "open calculator" in text:
        subprocess.Popen(["calc.exe"])
        return "Opening Calculator!"

    elif "set reminder" in text:
        return "I'll set a reminder soon — that feature’s coming!"

    elif "exit" in text or "close yourself" in text:
        os._exit(0)

    return None
