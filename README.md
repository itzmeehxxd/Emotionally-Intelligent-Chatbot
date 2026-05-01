# 🧠 EmpathAI — Emotionally Intelligent Chatbot

A full-stack chatbot that detects your emotions in real-time and responds with empathy, context-awareness, and personalized coping strategies.

---

## 📌 Project Overview

| Property       | Detail                              |
|----------------|-------------------------------------|
| Type           | AI / NLP Chatbot                    |
| Domain         | Emotion AI, Mental Health Tech      |
| Language       | Python + HTML/CSS/JS                |
| Framework      | Flask (API) + Vanilla JS (Frontend) |
| Models Used    | DistilRoBERTa, DistilBERT (HuggingFace) |
| Emotions       | Joy, Sadness, Anger, Fear, Surprise, Disgust, Neutral |

---

## 🏗️ Project Architecture

```
emotion-chatbot/
│
├── chatbot.py          # Core AI engine (emotion detection, responses, memory)
├── app.py              # Flask REST API server
├── requirements.txt    # Python dependencies
│
└── static/
    └── index.html      # Full web UI (single-file, no build step)
```

### Architecture Flow

```
User Input
    │
    ▼
EmotionDetector           ← j-hartmann/emotion-english-distilroberta-base
    │  (7 emotions + scores)
    ▼
SentimentAnalyzer         ← distilbert-base-uncased-finetuned-sst-2-english
    │  (POSITIVE / NEGATIVE)
    ▼
EmotionalResponseGenerator
    │  (selects empathetic opener + follow-up + optional coping tip)
    ▼
ConversationMemory        ← saves to session.json
    │  (tracks history + emotion trends)
    ▼
Flask API (/api/chat)     → JSON response
    │
    ▼
Web Frontend              ← real-time emotion visualizer + chat UI
```

---

## ⚙️ Setup Instructions

### Step 1 — Prerequisites

- Python 3.9 or higher
- VS Code with Python extension installed
- Internet connection (to download models on first run)

### Step 2 — Open Project in VS Code

```bash
code emotion-chatbot
```

### Step 3 — Create Virtual Environment

```bash
# In VS Code terminal (Ctrl + `)
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ First run will download ~600MB of model files from HuggingFace. This is a one-time download.

### Step 5 — Run the App

**Option A: Web UI (recommended)**
```bash
python app.py
```
Then open → [http://localhost:5000](http://localhost:5000)

**Option B: CLI only**
```bash
python chatbot.py
```

---

## 🚀 Features

### 🎭 Real-Time Emotion Detection
- Detects 7 emotions: Joy, Sadness, Anger, Fear, Surprise, Disgust, Neutral
- Shows confidence scores for each emotion
- Tracks emotion trends across the full session

### 💬 Empathetic Responses
- Context-aware responses that match detected emotion
- Varied openers and follow-up questions (no repetitive answers)
- Detects repeated negative emotions and gently prompts deeper conversation

### 💡 Coping Tips
- Suggests evidence-based coping strategies for sadness, anger, and fear
- Only shown when confidence is high (>60%) to avoid false positives

### 🧠 Conversation Memory
- Saves full chat history to `session.json`
- Persists across multiple sessions
- Tracks emotion distribution with live charts in the UI

### 🌐 Beautiful Web Interface
- Dark futuristic UI with smooth animations
- Live emotion sidebar with session statistics
- Quick-start chips for new users

---

## 🔌 API Reference

### POST `/api/chat`
Send a user message and receive an empathetic response.

**Request:**
```json
{ "message": "I'm really stressed about my exams" }
```

**Response:**
```json
{
  "response": "I can hear that you're really frustrated...",
  "emotion": "fear",
  "confidence": 0.7842,
  "sentiment": "NEGATIVE",
  "all_scores": {
    "fear": 0.7842,
    "sadness": 0.1023,
    "anger": 0.0512,
    "neutral": 0.0312,
    "joy": 0.0201,
    "surprise": 0.0065,
    "disgust": 0.0045
  }
}
```

### GET `/api/stats`
Returns session emotion summary and full history.

### POST `/api/clear`
Clears conversation memory.

### GET `/api/health`
Health check endpoint.

---

## 🧩 Module Breakdown

### `chatbot.py`

| Class | Purpose |
|---|---|
| `EmotionDetector` | Runs the 7-class emotion classification model |
| `SentimentAnalyzer` | Runs binary positive/negative sentiment analysis |
| `EmotionalResponseGenerator` | Generates empathetic replies based on detected emotion |
| `ConversationMemory` | Saves and loads chat history with emotion metadata |
| `EmotionalChatbot` | Orchestrates all components into one interface |

### `app.py`

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Serves the web UI |
| `/api/chat` | POST | Core chatbot endpoint |
| `/api/stats` | GET | Returns session statistics |
| `/api/clear` | POST | Resets conversation memory |
| `/api/health` | GET | Health check |

---

## 🔧 Customization

### Change the Response Style
Edit `RESPONSES` in `EmotionalResponseGenerator` in `chatbot.py`.

### Swap to a More Powerful LLM
Replace the `generate()` method in `EmotionalResponseGenerator` with a call to:
- OpenAI GPT-4 API
- Anthropic Claude API
- Local Ollama (Llama 3)

### Add More Emotions
Switch to a model that supports more emotion classes from HuggingFace:
`https://huggingface.co/models?pipeline_tag=text-classification`

---

## 🛠️ VS Code Tips

| Shortcut | Action |
|---|---|
| `` Ctrl+` `` | Open integrated terminal |
| `F5` | Run with debugger |
| `Ctrl+Shift+P` | Command palette |
| `Python: Select Interpreter` | Choose your venv |

**Recommended Extensions:**
- Python (Microsoft)
- Pylance
- REST Client (for testing API)

---

## 📦 Tech Stack

| Layer | Technology |
|---|---|
| Emotion AI | `j-hartmann/emotion-english-distilroberta-base` |
| Sentiment AI | `distilbert-base-uncased-finetuned-sst-2-english` |
| ML Framework | HuggingFace Transformers + PyTorch |
| Backend | Flask + Flask-CORS |
| Frontend | HTML5 + CSS3 + Vanilla JS |
| Memory | JSON file (upgradeable to SQLite/PostgreSQL) |

---

## 🚀 Future Upgrades

- [ ] Replace rule-based responses with GPT-4 / Claude API
- [ ] Add voice input with Web Speech API
- [ ] Add SQLite for persistent multi-session storage
- [ ] Deploy to cloud (Render / Railway / HuggingFace Spaces)
- [ ] Add user authentication for personal emotion journals
- [ ] Export emotion report as PDF

---

## 📄 License

MIT License — Free to use and modify.
