import os
import json
import openai
from dotenv import load_dotenv

load_dotenv()  # loads .env if present

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_KEY:
    raise RuntimeError(
        "❌ OPENAI_API_KEY not found.\n"
        "Set it using:\n"
        "  setx OPENAI_API_KEY \"sk-...\"\n"
        "Then open a new terminal, or create a .env file with:\n"
        "  OPENAI_API_KEY=sk-..."
    )

openai.api_key = OPENAI_KEY

SESSION_FILE = "data/session.json"

def load_session():
    if os.path.exists(SESSION_FILE):
        return json.load(open(SESSION_FILE))
    return {"name": "User", "memory": []}

def save_session(session):
    os.makedirs("data", exist_ok=True)
    json.dump(session, open(SESSION_FILE, "w"), indent=2)

def chat_with_gpt(user_text):
    session = load_session()
    messages = [
        {"role": "system", "content": f"You are NOVA, a friendly desktop AI assistant. The user's name is {session['name']}."}
    ] + session["memory"][-10:] + [{"role": "user", "content": user_text}]

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.6,
    )

    reply = response.choices[0].message.content
    session["memory"].append({"role": "user", "content": user_text})
    session["memory"].append({"role": "assistant", "content": reply})
    save_session(session)
    return reply

