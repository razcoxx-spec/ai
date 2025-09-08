import json
from datetime import datetime
import os

LOG_FILE = "logs/chat_history.json"

def log_message(user_msg, bot_reply, sentiment):
    os.makedirs("logs", exist_ok=True)
    
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user_message": user_msg,
        "bot_response": bot_reply,
        "sentiment": sentiment
    }

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    data.append(entry)

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
