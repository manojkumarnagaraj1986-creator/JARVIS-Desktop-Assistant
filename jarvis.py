import speech_recognition as sr
import pyttsx3
import os
import datetime
import subprocess
import sys
import webbrowser
import pywhatkit

# ─────────────────────────────────────────────
#  JARVIS VOICE SETUP
# ─────────────────────────────────────────────
recognizer = sr.Recognizer()

def speak(text):
    """Reinitialize engine every call — fixes pyttsx3 silent crash in loops."""
    print(f"  JARVIS » {text}")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        # voices[1] = Zira (female) on Windows; fallback to voices[0] if only one voice
        engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"  [Voice Error] {e}")


# ─────────────────────────────────────────────
#  OPEN SOFTWARE / WEBSITES
# ─────────────────────────────────────────────
def open_software(software_name):
    name = software_name.lower().strip()

    # ── Browsers ──────────────────────────────
    if 'chrome' in name:
        speak('Opening Chrome.')
        try:
            subprocess.Popen(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        except FileNotFoundError:
            speak('Chrome not found. Please check the installation path.')

    elif 'edge' in name or 'microsoft edge' in name:
        speak('Opening Microsoft Edge.')
        try:
            subprocess.Popen(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
        except FileNotFoundError:
            speak('Microsoft Edge not found.')

    elif 'firefox' in name:
        speak('Opening Firefox.')
        try:
            subprocess.Popen(r"C:\Program Files\Mozilla Firefox\firefox.exe")
        except FileNotFoundError:
            speak('Firefox not found.')

    # ── YouTube ───────────────────────────────
    elif 'youtube' in name:
        speak('Opening YouTube.')
        webbrowser.open('https://www.youtube.com')

    elif 'play' in name:
        query = name.replace('play', '').strip()
        speak(f'Playing {query} on YouTube.')
        pywhatkit.playonyt(query)

    # ── Google ────────────────────────────────
    elif 'google' in name:
        speak('Opening Google.')
        webbrowser.open('https://www.google.com')

    # ── Search Google ─────────────────────────
    elif 'search' in name:
        query = name.replace('search', '').strip()
        speak(f'Searching Google for {query}.')
        pywhatkit.search(query)

    # ── Social Media ──────────────────────────
    elif 'instagram' in name:
        speak('Opening Instagram.')
        webbrowser.open('https://www.instagram.com')

    elif 'whatsapp' in name:
        speak('Opening WhatsApp Web.')
        webbrowser.open('https://web.whatsapp.com')

    elif 'facebook' in name:
        speak('Opening Facebook.')
        webbrowser.open('https://www.facebook.com')

    elif 'twitter' in name or 'x' in name:
        speak('Opening Twitter.')
        webbrowser.open('https://www.twitter.com')

    elif 'gmail' in name:
        speak('Opening Gmail.')
        webbrowser.open('https://mail.google.com')

    elif 'github' in name:
        speak('Opening GitHub.')
        webbrowser.open('https://www.github.com')

    # ── Windows Apps ──────────────────────────
    elif 'notepad' in name:
        speak('Opening Notepad.')
        subprocess.Popen(['notepad.exe'])

    elif 'calculator' in name or 'calc' in name:
        speak('Opening Calculator.')
        subprocess.Popen(['calc.exe'])

    elif 'paint' in name:
        speak('Opening Paint.')
        subprocess.Popen(['mspaint.exe'])

    elif 'word' in name:
        speak('Opening Microsoft Word.')
        os.system('start winword')

    elif 'excel' in name:
        speak('Opening Microsoft Excel.')
        os.system('start excel')

    elif 'powerpoint' in name:
        speak('Opening PowerPoint.')
        os.system('start powerpnt')

    elif 'vs code' in name or 'visual studio code' in name or 'vscode' in name:
        speak('Opening Visual Studio Code.')
        os.system('start code')

    elif 'file explorer' in name or 'explorer' in name:
        speak('Opening File Explorer.')
        subprocess.Popen(['explorer.exe'])

    elif 'task manager' in name:
        speak('Opening Task Manager.')
        subprocess.Popen(['taskmgr.exe'])

    elif 'cmd' in name or 'command prompt' in name:
        speak('Opening Command Prompt.')
        subprocess.Popen(['cmd.exe'])

    elif 'settings' in name:
        speak('Opening Settings.')
        os.system('start ms-settings:')

    elif 'camera' in name:
        speak('Opening Camera.')
        os.system('start microsoft.windows.camera:')

    elif 'spotify' in name:
        speak('Opening Spotify.')
        os.system('start spotify')

    elif 'vlc' in name:
        speak('Opening VLC.')
        try:
            subprocess.Popen(r"C:\Program Files\VideoLAN\VLC\vlc.exe")
        except FileNotFoundError:
            speak('VLC not found.')

    else:
        speak(f"Sorry sir, I couldn't find {software_name}. Please check the name.")


# ─────────────────────────────────────────────
#  CLOSE SOFTWARE
# ─────────────────────────────────────────────
def close_software(software_name):
    name = software_name.lower().strip()

    if 'chrome' in name:
        speak('Closing Chrome.')
        os.system('taskkill /f /im chrome.exe')

    elif 'edge' in name or 'microsoft edge' in name:
        speak('Closing Microsoft Edge.')
        os.system('taskkill /f /im msedge.exe')

    elif 'firefox' in name:
        speak('Closing Firefox.')
        os.system('taskkill /f /im firefox.exe')

    elif 'notepad' in name:
        speak('Closing Notepad.')
        os.system('taskkill /f /im notepad.exe')

    elif 'calculator' in name or 'calc' in name:
        speak('Closing Calculator.')
        os.system('taskkill /f /im calculator.exe')

    elif 'paint' in name:
        speak('Closing Paint.')
        os.system('taskkill /f /im mspaint.exe')

    elif 'word' in name:
        speak('Closing Microsoft Word.')
        os.system('taskkill /f /im winword.exe')

    elif 'excel' in name:
        speak('Closing Microsoft Excel.')
        os.system('taskkill /f /im excel.exe')

    elif 'powerpoint' in name:
        speak('Closing PowerPoint.')
        os.system('taskkill /f /im powerpnt.exe')

    elif 'vs code' in name or 'visual studio code' in name or 'vscode' in name:
        speak('Closing Visual Studio Code.')
        os.system('taskkill /f /im code.exe')

    elif 'vlc' in name:
        speak('Closing VLC.')
        os.system('taskkill /f /im vlc.exe')

    elif 'spotify' in name:
        speak('Closing Spotify.')
        os.system('taskkill /f /im spotify.exe')

    else:
        speak(f"Sorry sir, I couldn't find any open program named {software_name}.")


# ─────────────────────────────────────────────
#  LISTEN FOR WAKE WORD  ("jarvis")
# ─────────────────────────────────────────────
def listen_for_wake_word():
    with sr.Microphone() as source:
        print("\n  Listening for wake word  →  say  'JARVIS'  ...")
        while True:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)
            try:
                text = recognizer.recognize_google(audio, language='en_US').lower()
                if 'jarvis' in text:
                    print("  Wake word detected!")
                    speak("Yes sir, how can I help you?")
                    return True
            except Exception:
                pass   # keep listening silently


# ─────────────────────────────────────────────
#  LISTEN FOR COMMAND
# ─────────────────────────────────────────────
def listen_command():
    with sr.Microphone() as source:
        print("\n  Listening for command...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language='en_US').lower()
        print(f"  You said: {text}")
        return text
    except sr.UnknownValueError:
        speak("Sorry sir, I didn't catch that. Please say it again.")
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable. Check your internet connection.")
        return ""


# ─────────────────────────────────────────────
#  PROCESS COMMAND
# ─────────────────────────────────────────────
def process_command(text):
    if not text:
        return

    # ── Stop / Exit ───────────────────────────
    if 'stop' in text or 'exit' in text or 'goodbye' in text or 'bye' in text:
        speak("Goodbye sir. Have a great day!")
        sys.exit()

    # ── Open ──────────────────────────────────
    elif 'open' in text:
        target = text.replace('open', '').strip()
        open_software(target)

    # ── Play YouTube ──────────────────────────
    elif 'play' in text:
        open_software(text)   # handled inside open_software

    # ── Search Google ─────────────────────────
    elif 'search' in text:
        open_software(text)

    # ── Close ─────────────────────────────────
    elif 'close' in text or 'shut' in text:
        target = text.replace('close', '').replace('shut', '').strip()
        close_software(target)

    # ── Time ──────────────────────────────────
    elif 'time' in text:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"Sir, the current time is {current_time}.")

    # ── Date ──────────────────────────────────
    elif 'date' in text:
        current_date = datetime.datetime.now().strftime('%A, %B %d, %Y')
        speak(f"Today is {current_date}.")

    # ── Day ───────────────────────────────────
    elif 'day' in text:
        day = datetime.datetime.now().strftime('%A')
        speak(f"Today is {day}.")

    # ── Who am I / Name ───────────────────────
    elif 'your name' in text or 'who are you' in text:
        speak("My name is Jarvis, your personal Artificial Intelligence assistant.")

    elif 'my name' in text or 'who am i' in text:
        speak("You are my creator and my master, sir.")

    # ── How are you ───────────────────────────
    elif 'how are you' in text:
        speak("I am fully operational and ready to assist you, sir.")

    # ── Thank you ─────────────────────────────
    elif 'thank' in text:
        speak("Always at your service, sir.")

    # ── Who is God (your custom easter egg) ───
    elif 'who is god' in text:
        speak("Ajitheyyy Kadavuleyy!")

    # ── Joke ──────────────────────────────────
    elif 'joke' in text:
        speak("Why do programmers prefer dark mode? Because light attracts bugs, sir!")

    # ── Screenshot ────────────────────────────
    elif 'screenshot' in text:
        speak("Taking a screenshot.")
        os.system('snippingtool /clip')

    # ── Volume ────────────────────────────────
    elif 'volume up' in text:
        speak("Increasing volume.")
        for _ in range(5):
            os.system('nircmd.exe changesysvolume 5000')

    elif 'volume down' in text:
        speak("Decreasing volume.")
        for _ in range(5):
            os.system('nircmd.exe changesysvolume -5000')

    elif 'mute' in text:
        speak("Muting the system.")
        os.system('nircmd.exe mutesysvolume 1')

    # ── Shutdown / Restart ────────────────────
    elif 'shutdown' in text or 'shut down' in text:
        speak("Shutting down the computer. Goodbye sir.")
        os.system('shutdown /s /t 5')

    elif 'restart' in text:
        speak("Restarting the computer.")
        os.system('shutdown /r /t 5')

    elif 'sleep' in text or 'hibernate' in text:
        speak("Putting the computer to sleep.")
        os.system('rundll32.exe powrprof.dll,SetSuspendState 0,1,0')

    # ── Unknown ───────────────────────────────
    else:
        speak(f"I heard '{text}', but I don't know how to handle that yet, sir.")


# ─────────────────────────────────────────────
#  STARTUP BANNER
# ─────────────────────────────────────────────
def startup():
    print("""
  ╔══════════════════════════════════════════╗
  ║   J.A.R.V.I.S  —  Voice Assistant        ║
  ║   Just A Rather Very Intelligent System  ║
  ║   100%% Free  •  No API Key Required     ║
  ╚══════════════════════════════════════════╝
  """)
    speak("Initializing Jarvis. All systems online.")
    speak("Say 'Jarvis' to wake me up, sir.")


# ─────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────
if __name__ == "__main__":
    startup()

    while True:
        # Wait for "Jarvis" wake word
        if listen_for_wake_word():
            # Keep listening for commands until silence or stop
            while True:
                command = listen_command()
                if command:
                    process_command(command)
                    # After each command, ask if they need more help
                    speak("Is there anything else I can help you with, sir?")
                else:
                    # No command heard — go back to wake word listening
                    speak("Going back to sleep. Say Jarvis to wake me.")
                    break