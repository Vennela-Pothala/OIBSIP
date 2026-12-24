
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
def speak(text):
    print("Assistant:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text.lower()
        except sr.UnknownValueError:
            speak("Sorry, I could not understand.")
            return ""
        except sr.RequestError:
            speak("Speech recognition service is unavailable.")
            return ""
def run_assistant():
    speak("Hello! I am your voice assistant.")
    command = listen()
    if "hello" in command:
        speak("Hello! How can I help you?")
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)
    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)
    elif "search" in command:
        topic = command.replace("search", "").strip()
        if topic:
            speak("Searching for " + topic)
            webbrowser.open(
                "https://www.google.com/search?q=" +
                topic.replace(" ", "+")
            )
        else:
            speak("Please tell me what you want to search.")
    else:
        speak("Sorry, I don't know that command.")
run_assistant()
