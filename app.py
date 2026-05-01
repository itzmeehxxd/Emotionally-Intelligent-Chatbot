"""
Emotionally Intelligent Chatbot - Flask API Server
===================================================
Run this to expose the chatbot as a REST API for the web frontend.

Usage:
    python app.py
    Then visit: http://localhost:5000
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from chatbot import EmotionalChatbot
import os

app = Flask(__name__, static_folder="static")
CORS(app)

# Initialize chatbot (loads models once at startup)
bot = EmotionalChatbot()


# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    result = bot.chat(user_message)
    return jsonify(result)


@app.route("/api/stats", methods=["GET"])
def stats():
    summary = bot.memory.get_emotion_summary()
    history = [
        {
            "role": h["role"],
            "message": h["message"],
            "emotion": h.get("emotion"),
            "timestamp": h.get("timestamp")
        }
        for h in bot.memory.history
    ]
    return jsonify({"emotion_summary": summary, "history": history})


@app.route("/api/clear", methods=["POST"])
def clear():
    bot.memory.clear()
    return jsonify({"status": "cleared"})


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Chatbot is running!"})


# ─────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    os.makedirs("static", exist_ok=True)
    print("\n🌐 Starting Flask server at http://localhost:5000")
    app.run(debug=True, port=5000)
