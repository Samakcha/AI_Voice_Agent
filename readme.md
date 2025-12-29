# 🎙️ AI Voice Agent (Python)

An interactive **AI-powered voice agent** built in Python that listens to the user through a microphone, understands speech, generates intelligent responses using OpenAI models, and speaks back in a cheerful, natural voice.

This project demonstrates a complete **speech → reasoning → speech** pipeline and is part of my **Agentic AI learning journey**.

---

## ✨ Features

- 🎤 **Speech-to-Text (STT)** using microphone input
- 🧠 **LLM-powered conversation** using OpenAI Chat Completions
- 🔊 **Text-to-Speech (TTS)** with streaming audio playback
- 😊 Cheerful, expressive AI voice responses
- 🔁 Continuous real-time conversation loop
- 🔐 Secure environment variable handling with `.env`

---

## 🛠️ Tech Stack

- **Python**
- **OpenAI API**
  - Chat Completions (`gpt-4.1-mini`)
  - Text-to-Speech (`gpt-4o-mini-tts`)
- **SpeechRecognition** (Google STT)
- **dotenv** (environment variables)
- **AsyncIO** (for streaming TTS playback)

---

# Run the following commands to set up and start the voice agent:

# Clone the repository
git clone https://github.com/Samakcha/AI_Voice_Agent.git
cd AI_Voice_Agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the voice agent
python main.py

