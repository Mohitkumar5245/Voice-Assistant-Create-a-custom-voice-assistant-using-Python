import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import sys
import pyaudio  # Required for microphone input

# Initialize the speech engine
engine = pyttsx3.init('sapi5')  # Works for Windows; use 'nsss' for macOS
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Change index for different voices

def speak(audio):
    """Convert text to speech."""
    engine.say(audio)
    engine.runAndWait()

def wish_me():
    """Greet the user based on the current time."""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 17:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am Jarvis. Please tell me how may I help you.")

def take_command():
    """Listen for voice input and return it as text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        recognizer.pause_threshold = 1
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("Listening timed out. Please speak again.")
            return "none"

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
        return query
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return "none"
    except sr.RequestError:
        print("Network error. Please check your connection.")
        return "none"
if __name__ == "__main__":

    wish_me()
    while True:
        query = take_command().lower()

        if query == "none":
            continue

        # Wikipedia Search
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.DisambiguationError:
                speak("There are multiple results. Please be more specific.")
            except wikipedia.exceptions.PageError:
                speak("Sorry, I couldn't find anything on Wikipedia.")

        # Open YouTube
        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        # Open Google
        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # Open Notepad
        elif "open notepad" in query:
            speak("Opening Notepad")
            os.system("notepad")

        # Open Stack Overflow
        elif "open stack overflow" in query:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")

        # Tell the Time
        elif "the time" in query:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {current_time}")

        # Open Visual Studio Code
        elif "open vs code" in query:
            code_path = r"D:\Visual Studio Code APP\Microsoft VS Code\Code.exe"  # Update path
            if os.path.exists(code_path):
                speak("Opening Visual Studio Code")
                os.startfile(code_path)
            else:
                speak("Sorry, I can't find Visual Studio Code at the specified path.")

        # Exit the Assistant
        elif any(word in query for word in ['exit', 'quit', 'stop']):
            speak("Goodbye, sir.")
            sys.exit()