# 🛡️ VoxAI — Voice Intelligence Suite

> A multi-module AI-powered voice analysis platform built with Streamlit & Google Gemini

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📌 What is VoxAI?

VoxAI is a voice-first AI application that combines **5 powerful voice modules** behind a secure voice-authenticated dashboard. Record your voice, and let AI do the rest — detect stress, identify baby cries, spot AI-generated audio, change your voice, or authenticate via voice lock.

---

## 🚀 Live Demo

👉 **[Click to Try VoxAI](https://your-app-name.streamlit.app)** *(replace with your Streamlit Cloud link after deploy)*

---

## 🧩 Modules

| Module | Description | Tech |
|---|---|---|
| 🛡️ **Voice Lock** | Voice-based authentication gate. Say the passphrase to unlock the dashboard | SpeechRecognition |
| 🔍 **AI Voice Detector** | Detects whether an audio clip is human or AI-generated | Librosa + Gemini |
| 👶 **Baby Cry Analyzer** | Classifies baby cry type (hunger, pain, discomfort, etc.) + generates lullaby | Gemini Audio API |
| 🧘 **Stress Detector** | Analyzes voice stress levels + provides personalized solutions | Librosa + Gemini |
| 🎙️ **Voice Changer** | Real-time voice effects: pitch shift, echo, robot, and more | Librosa + Pydub |

---

## 🖥️ Screenshots

> *(Add screenshots here after deploy — drag and drop images into GitHub)*

---

## ⚙️ Tech Stack

- **Frontend:** Streamlit with custom HTML/CSS animations
- **AI:** Google Gemini (`gemini-2.0-flash` via `google-genai`)
- **Audio Processing:** Librosa, SoundFile, PyDub, SpeechRecognition
- **Language:** Python 3.10+

---

## 🔧 Local Setup

### 1. Clone the repo
```bash
git clone https://github.com/your-username/voxai.git
cd voxai
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your Gemini API Key

Create `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "your-gemini-api-key-here"
VOICE_PASS = "hello chitti unlock"
```

> Get your free Gemini API key at: https://aistudio.google.com/app/apikey

### 4. Run the app
```bash
streamlit run main.py
```

Open `http://localhost:8501` in your browser.

---

## 🌐 Deploy on Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **"New app"** → Select your repo → Main file: `main.py`
4. Under **"Advanced settings" → Secrets**, paste:
```toml
GEMINI_API_KEY = "your-gemini-api-key-here"
VOICE_PASS = "hello chitti unlock"
```
5. Click **Deploy** 🚀

---

## 📁 Project Structure

```
voxai/
├── main.py                    # Entry point — navigation
├── requirements.txt           # All dependencies
├── .streamlit/
│   └── config.toml            # Dark theme config
├── pages/
│   └── dashboard.py           # Main dashboard
├── voice_lock/                # 🛡️ Voice authentication
│   ├── app.py
│   └── ui_design.py
├── ai_voice_detector/         # 🔍 AI vs Human audio
│   ├── app.py
│   └── detector.py
├── baby_cry/                  # 👶 Cry analysis
│   ├── app.py
│   └── model_logic.py
├── stress_detector/           # 🧘 Stress analysis
│   ├── app.py
│   ├── analyzer.py
│   ├── questions.py
│   └── solutions.py
└── voice_changer/             # 🎙️ Voice effects
    ├── voice_app.py
    └── effects.py
```

---

## 🤝 Contributing

Pull requests welcome! For major changes, please open an issue first.

---

## 📄 License

MIT License — free to use and modify.

---

> Built with ❤️ using Streamlit + Google Gemini
