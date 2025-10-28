from flask import Flask, request
from flask_cors import CORS
from textblob import TextBlob
import json, os, re

app = Flask(__name__)
CORS(app)

# ---------- MEMORY SECTION ----------
MEMORY_FILE = "memory.json"

# Load memory from file if it exists
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        user_data = json.load(f)
else:
    user_data = {"name": None}


def save_memory():
    """Save user memory to JSON file"""
    with open(MEMORY_FILE, "w") as f:
        json.dump(user_data, f)


# ---------- MAIN ROUTE ----------
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        user_message = request.json.get("message", "").strip()

        # 🧠 Detect name if not already stored
        if user_data["name"] is None:
            match = re.search(r"my name is\s+([A-Za-z]+)", user_message, re.IGNORECASE)
            if match:
                name = match.group(1).capitalize()
                user_data["name"] = name
                save_memory()  # 💾 Save name permanently
                return f"Nice to meet you, {name}! 💛 How are you feeling today?"
            else:
                return "Hey there! 👋 What's your name?"

        # 💬 Analyze mood
        blob = TextBlob(user_message)
        sentiment = blob.sentiment.polarity

        if sentiment > 0.2:
            response = f"😊 I'm glad to hear that, {user_data['name']}! Keep shining!"
        elif sentiment < -0.2:
            response = f"💛 I'm here for you, {user_data['name']}. It’s okay to feel this way — want a calming tip?"
        else:
            response = f"🤔 I understand, {user_data['name']}. Tell me more about what’s on your mind?"

        return response

    return "✅ Flask backend with persistent memory is running!"


if __name__ == "__main__":
    app.run(debug=True)
