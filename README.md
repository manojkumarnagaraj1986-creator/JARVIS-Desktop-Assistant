# 🤖 JARVIS — Voice-Controlled AI Desktop Assistant

> *"Just A Rather Very Intelligent System"*  
> A Python-based voice assistant inspired by Tony Stark's AI from Iron Man.

---

## 📸 Demo

```
  ╔══════════════════════════════════════════╗
  ║   J.A.R.V.I.S  —  Voice Assistant        ║
  ║   Just A Rather Very Intelligent System  ║
  ║   100% Free  •  No API Key Required      ║
  ╚══════════════════════════════════════════╝

  Listening for wake word  →  say  'JARVIS' ...
  Wake word detected!
  JARVIS » Yes sir, how can I help you?

  You said: open chrome
  JARVIS » Opening Chrome.
```

---

## ✨ Features

- 🎙️ **Wake Word Detection** — Say *"Jarvis"* to activate
- 🔊 **Text-to-Speech** — JARVIS speaks every response out loud
- 👂 **Voice Command Recognition** — Powered by Google Speech API (free)
- 🖥️ **App Automation** — Open and close 15+ applications by voice
- 🌐 **Web Integration** — Open websites, search Google, play YouTube
- ⏰ **System Utilities** — Time, date, shutdown, restart, and more
- 💰 **100% Free** — No API key or credits required

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| `SpeechRecognition` | Captures and transcribes voice input |
| `pyttsx3` | Text-to-speech engine (offline) |
| `pywhatkit` | YouTube playback & Google search |
| `subprocess` | Launches desktop applications |
| `webbrowser` | Opens websites in default browser |
| `os` | System-level commands |
| `datetime` | Time and date queries |

---

## 📦 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/jarvis-voice-assistant.git
cd jarvis-voice-assistant
```

### 2. Install Dependencies
```bash
pip install SpeechRecognition pyttsx3 pywhatkit
```

### 3. Install PyAudio (for microphone access)

**Windows:**
```bash
pip install pyaudio
```
> If it fails, download the `.whl` file for your Python version from:  
> https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio  
> Then run: `pip install PyAudio‑0.2.11‑cp311‑cp311‑win_amd64.whl`

**Mac:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt install portaudio19-dev
pip install pyaudio
```

---

## ▶️ How to Run

```bash
python jarvis_free.py
```

Then say **"Jarvis"** to wake it up!

---

## 🗣️ Voice Commands

### 🖥️ Open Applications
| Say | Action |
|---|---|
| `"open chrome"` | Opens Google Chrome |
| `"open microsoft edge"` | Opens Microsoft Edge |
| `"open firefox"` | Opens Firefox |
| `"open notepad"` | Opens Notepad |
| `"open calculator"` | Opens Calculator |
| `"open paint"` | Opens MS Paint |
| `"open vs code"` | Opens Visual Studio Code |
| `"open file explorer"` | Opens File Explorer |
| `"open task manager"` | Opens Task Manager |
| `"open cmd"` | Opens Command Prompt |
| `"open settings"` | Opens Windows Settings |
| `"open word"` | Opens Microsoft Word |
| `"open excel"` | Opens Microsoft Excel |
| `"open powerpoint"` | Opens PowerPoint |
| `"open spotify"` | Opens Spotify |

### ❌ Close Applications
| Say | Action |
|---|---|
| `"close chrome"` | Closes Google Chrome |
| `"close notepad"` | Closes Notepad |
| `"close calculator"` | Closes Calculator |
| `"close vs code"` | Closes VS Code |

### 🌐 Web & Search
| Say | Action |
|---|---|
| `"open youtube"` | Opens YouTube |
| `"open google"` | Opens Google |
| `"open instagram"` | Opens Instagram |
| `"open whatsapp"` | Opens WhatsApp Web |
| `"open gmail"` | Opens Gmail |
| `"open github"` | Opens GitHub |
| `"open facebook"` | Opens Facebook |
| `"play Believer"` | Plays song on YouTube |
| `"search python tutorial"` | Searches on Google |

### ⏰ System & Info
| Say | Action |
|---|---|
| `"what is the time"` | Speaks current time |
| `"what is the date"` | Speaks today's date |
| `"what is your name"` | JARVIS introduces itself |
| `"how are you"` | JARVIS status check |
| `"tell me a joke"` | JARVIS cracks a joke |
| `"shutdown"` | Shuts down the PC |
| `"restart"` | Restarts the PC |
| `"sleep"` | Puts PC to sleep |
| `"stop"` | Exits JARVIS |

---

## 🗂️ Project Structure

```
jarvis-voice-assistant/
├── jarvis_free.py      # Main application
└── README.md           # Project documentation
```

---

## ⚙️ How It Works

```
User says "Jarvis"
        │
        ▼
Wake Word Detected
        │
        ▼
Listen for Command
        │
        ▼
Google Speech API transcribes voice → text
        │
        ▼
Command Parser matches intent
        │
        ▼
Execute Action (open app / search / speak)
        │
        ▼
pyttsx3 speaks the response out loud
        │
        ▼
Listen for next command...
```

---

## 🔧 Configuration

You can customize JARVIS in `jarvis_free.py`:

```python
# Change speaking speed (default: 170)
engine.setProperty('rate', 170)

# Change voice: voices[0] = Male, voices[1] = Female (Zira)
engine.setProperty('voice', voices[1].id)

# Add your own easter egg
elif 'who is god' in text:
    speak("Your custom response here!")
```

---

## 🚀 Future Improvements

- [ ] Weather forecast using OpenWeatherMap API
- [ ] News headlines reader
- [ ] Voice-activated reminders and alarms
- [ ] GUI with Iron Man-style HUD using Tkinter
- [ ] ChatGPT / Claude AI integration for smart Q&A
- [ ] WhatsApp message sending by voice

---

## 📋 Requirements

- Python 3.7+
- Windows OS (for full app support)
- Working microphone
- Internet connection (for Google Speech Recognition)

---

## 👨‍💻 Author

**Manojkumar**  
📧 [E-mail](mailto:manojkumarnagaraj1986@gmail.com)  
🔗 [LinkedIn](http://linkedin.com/in/manoj-kumar77/)  
🐙 [GitHub](http://github.com/manojkumarnagaraj1986-creator)

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

*Built with Python 🐍 | Inspired by Iron Man's JARVIS 🦾*
