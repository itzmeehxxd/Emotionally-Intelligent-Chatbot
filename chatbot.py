"""
Emotionally Intelligent Chatbot - Core Engine
=============================================
Detects user emotions and responds with empathy and context-awareness.
"""

from transformers import pipeline
from datetime import datetime
import json
import os

# ─────────────────────────────────────────────
# 1. EMOTION DETECTOR
# ─────────────────────────────────────────────

class EmotionDetector:
    def __init__(self):
        print("🔄 Loading emotion detection model...")
        self.classifier = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            return_all_scores=True
        )
        print("✅ Emotion model loaded!")

    def detect(self, text: str) -> dict:
        """Returns dominant emotion and all scores."""
        results = self.classifier(text)[0]
        sorted_results = sorted(results, key=lambda x: x['score'], reverse=True)
        return {
            "dominant": sorted_results[0]['label'],
            "confidence": sorted_results[0]['score'],
            "all_scores": {r['label']: round(r['score'], 4) for r in sorted_results}
        }


# ─────────────────────────────────────────────
# 2. SENTIMENT ANALYZER
# ─────────────────────────────────────────────

class SentimentAnalyzer:
    def __init__(self):
        print("🔄 Loading sentiment model...")
        self.analyzer = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
        print("✅ Sentiment model loaded!")

    def analyze(self, text: str) -> dict:
        result = self.analyzer(text)[0]
        return {
            "sentiment": result['label'],
            "score": round(result['score'], 4)
        }


# ─────────────────────────────────────────────
# 3. RESPONSE GENERATOR
# ─────────────────────────────────────────────

class EmotionalResponseGenerator:
    """
    Rule-based empathetic response system.
    Can be upgraded to use an LLM (GPT/Llama) for more dynamic responses.
    """

    RESPONSES = {
        "joy": {
            "openers": [
                "That's wonderful to hear! 😊",
                "I love that energy! 🎉",
                "You sound really happy — that's great!",
            ],
            "follow_ups": [
                "What's been making things so positive for you lately?",
                "Tell me more about what's going on!",
                "Is there something specific that brightened your day?",
            ]
        },
        "sadness": {
            "openers": [
                "I'm really sorry you're feeling this way. 💙",
                "It sounds like things are tough right now.",
                "I hear you, and I'm here for you.",
            ],
            "follow_ups": [
                "Would you like to talk about what's going on?",
                "Sometimes sharing helps — I'm listening.",
                "You don't have to go through this alone.",
            ]
        },
        "anger": {
            "openers": [
                "I can hear that you're really frustrated. 😤",
                "That sounds genuinely infuriating.",
                "I understand why you'd feel that way.",
            ],
            "follow_ups": [
                "What happened? Tell me the full story.",
                "Would it help to vent about it?",
                "What do you think would make this better?",
            ]
        },
        "fear": {
            "openers": [
                "It's okay to feel scared — that's very human. 🤝",
                "Your feelings are valid. Fear can be overwhelming.",
                "I'm here with you. Take a breath.",
            ],
            "follow_ups": [
                "What's worrying you the most right now?",
                "Is there something specific that triggered this feeling?",
                "Would it help to talk through what's scaring you?",
            ]
        },
        "surprise": {
            "openers": [
                "Oh wow, that sounds unexpected! 😮",
                "Life is full of surprises, isn't it?",
                "That must have caught you off guard!",
            ],
            "follow_ups": [
                "Was it a good surprise or a bad one?",
                "How did that make you feel in the moment?",
                "Tell me more — I'm curious!",
            ]
        },
        "disgust": {
            "openers": [
                "That does sound really unpleasant. 😟",
                "I completely understand that reaction.",
                "Ugh, that would bother most people.",
            ],
            "follow_ups": [
                "What specifically bothered you about it?",
                "Has this happened before, or is it new?",
                "Is there anything that could make the situation better?",
            ]
        },
        "neutral": {
            "openers": [
                "Thanks for sharing that with me.",
                "Interesting! Tell me more.",
                "I see what you mean.",
            ],
            "follow_ups": [
                "How are you feeling overall today?",
                "Is there anything specific on your mind?",
                "What would you like to talk about?",
            ]
        }
    }

    COPING_TIPS = {
        "sadness": [
            "💡 Tip: Try writing down three things you're grateful for today.",
            "💡 Tip: A short walk outside can sometimes lift your mood.",
            "💡 Tip: Reaching out to a friend or loved one can help.",
        ],
        "anger": [
            "💡 Tip: Try the 4-7-8 breathing technique to calm down.",
            "💡 Tip: Write down your frustrations — it can release tension.",
            "💡 Tip: Taking a short break before responding can help.",
        ],
        "fear": [
            "💡 Tip: Break the worry into smaller, manageable steps.",
            "💡 Tip: Grounding exercise: Name 5 things you can see right now.",
            "💡 Tip: Talking to someone you trust can ease anxiety.",
        ],
    }

    def __init__(self):
        import random
        self.random = random

    def generate(self, user_message: str, emotion: str, confidence: float, history: list) -> str:
        emotion = emotion.lower()
        responses = self.RESPONSES.get(emotion, self.RESPONSES["neutral"])

        opener = self.random.choice(responses["openers"])
        follow_up = self.random.choice(responses["follow_ups"])

        response = f"{opener}\n\n{follow_up}"

        # Add coping tip for negative emotions with high confidence
        if emotion in self.COPING_TIPS and confidence > 0.6:
            tip = self.random.choice(self.COPING_TIPS[emotion])
            response += f"\n\n{tip}"

        # Add context-awareness from history
        if len(history) > 2:
            prev_emotions = [h.get("emotion") for h in history[-3:] if h.get("role") == "user"]
            if prev_emotions.count(emotion) >= 2:
                response += f"\n\n🔄 I've noticed you've been feeling {emotion} for a while. It might help to talk more deeply about this."

        return response


# ─────────────────────────────────────────────
# 4. CONVERSATION MEMORY
# ─────────────────────────────────────────────

class ConversationMemory:
    def __init__(self, session_file="session.json"):
        self.session_file = session_file
        self.history = []
        self.load()

    def add(self, role: str, message: str, emotion: str = None, sentiment: str = None):
        entry = {
            "role": role,
            "message": message,
            "emotion": emotion,
            "sentiment": sentiment,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.append(entry)
        self.save()

    def save(self):
        with open(self.session_file, "w") as f:
            json.dump(self.history, f, indent=2)

    def load(self):
        if os.path.exists(self.session_file):
            with open(self.session_file, "r") as f:
                self.history = json.load(f)

    def get_emotion_summary(self) -> dict:
        emotions = [h["emotion"] for h in self.history if h.get("emotion") and h["role"] == "user"]
        if not emotions:
            return {}
        from collections import Counter
        return dict(Counter(emotions))

    def clear(self):
        self.history = []
        if os.path.exists(self.session_file):
            os.remove(self.session_file)


# ─────────────────────────────────────────────
# 5. MAIN CHATBOT CLASS
# ─────────────────────────────────────────────

class EmotionalChatbot:
    def __init__(self):
        print("\n🤖 Initializing Emotionally Intelligent Chatbot...")
        self.emotion_detector = EmotionDetector()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.response_generator = EmotionalResponseGenerator()
        self.memory = ConversationMemory()
        print("\n✅ Chatbot ready! Type 'quit' to exit, 'stats' to see emotion summary.\n")

    def chat(self, user_message: str) -> dict:
        """Process user input and return empathetic response."""
        # Detect emotion and sentiment
        emotion_data = self.emotion_detector.detect(user_message)
        sentiment_data = self.sentiment_analyzer.analyze(user_message)

        dominant_emotion = emotion_data["dominant"]
        confidence = emotion_data["confidence"]

        # Generate empathetic response
        response = self.response_generator.generate(
            user_message,
            dominant_emotion,
            confidence,
            self.memory.history
        )

        # Save to memory
        self.memory.add("user", user_message, dominant_emotion, sentiment_data["sentiment"])
        self.memory.add("bot", response)

        return {
            "response": response,
            "emotion": dominant_emotion,
            "confidence": confidence,
            "sentiment": sentiment_data["sentiment"],
            "all_scores": emotion_data["all_scores"]
        }

    def get_stats(self) -> str:
        summary = self.memory.get_emotion_summary()
        if not summary:
            return "No conversation history yet."
        result = "\n📊 Your Emotion Journey This Session:\n"
        result += "─" * 35 + "\n"
        total = sum(summary.values())
        for emotion, count in sorted(summary.items(), key=lambda x: x[1], reverse=True):
            pct = (count / total) * 100
            bar = "█" * int(pct / 5)
            result += f"  {emotion:<12} {bar:<20} {pct:.1f}%\n"
        return result


# ─────────────────────────────────────────────
# 6. CLI INTERFACE
# ─────────────────────────────────────────────

def run_cli():
    bot = EmotionalChatbot()
    print("=" * 55)
    print("  💬 EMOTIONALLY INTELLIGENT CHATBOT")
    print("  Commands: 'quit', 'stats', 'clear'")
    print("=" * 55)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGoodbye! Take care. 💙")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("\nGoodbye! Take care. 💙")
            break
        elif user_input.lower() == "stats":
            print(bot.get_stats())
            continue
        elif user_input.lower() == "clear":
            bot.memory.clear()
            print("🗑️  Conversation history cleared.")
            continue

        result = bot.chat(user_input)

        emotion_bar = f"[{result['emotion'].upper()} | {result['confidence']*100:.1f}% | {result['sentiment']}]"
        print(f"\n  🎭 {emotion_bar}")
        print(f"\nBot: {result['response']}")
        print("─" * 55)


if __name__ == "__main__":
    run_cli()
