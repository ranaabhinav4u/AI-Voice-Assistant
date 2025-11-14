import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import sys
import subprocess

# Initialize the speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speed percent (can be adjusted)

def speak(text):
    """Make the assistant speak the given text."""
    engine.say(text)
    engine.runAndWait()

def wishMe():
    """Greet the user based on the time of day."""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am your AI assistant. How can I help you today?")

def takeCommand():
    """Listen for voice input and return recognized text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1  # Wait time for pause in speech
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-US')
        print(f"You said: {query}")
    except sr.UnknownValueError:
        speak("Sorry, I didn't get that. Could you please repeat?")
        return "None"
    except sr.RequestError:
        speak("Sorry, my speech service is down.")
        return "None"
    return query.lower()

def openWebsite(site_name):
    """Open common websites based on site name."""
    urls = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "facebook": "https://www.facebook.com",
        "twitter": "https://www.twitter.com",
        "wikipedia": "https://www.wikipedia.org",
    }
    url = urls.get(site_name)
    if url:
        webbrowser.open(url)
        speak(f"Opening {site_name}")
    else:
        speak(f"Sorry, I don't know the site {site_name}")

def fetchWikipediaSummary(topic):
    """Fetch and read Wikipedia summary."""
    speak(f"Searching Wikipedia for {topic}")
    try:
        summary = wikipedia.summary(topic, sentences=2)
        speak("According to Wikipedia")
        print(summary)
        speak(summary)
    except wikipedia.exceptions.DisambiguationError as e:
        speak("There are multiple results for your query. Please be more specific.")
    except wikipedia.exceptions.PageError:
        speak("Sorry, I could not find any results for that.")
    except Exception:
        speak("An error occurred while fetching the information.")

def getTime():
    """Tell the current time."""
    strTime = datetime.datetime.now().strftime("%H:%M:%S")
    speak(f"The time is {strTime}")

def systemCommand(command):
    """Run system commands like shutdown or restart."""
    if "shutdown" in command:
        speak("Shutting down the computer in 1 minute. Save your work!")
        # Windows shutdown command (adjust for other OS)
        subprocess.call("shutdown /s /t 60", shell=True)
    elif "restart" in command:
        speak("Restarting the computer in 1 minute.")
        subprocess.call("shutdown /r /t 60", shell=True)
    else:
        speak("Sorry, I can't perform that system command.")

def writeNote():
    """Allow user to write a note using voice input."""
    speak("What should I write in the note?")
    note = takeCommand()
    if note == "None":
        return
    with open("notes.txt", "a") as f:
        f.write(f"{datetime.datetime.now()}: {note}\n")
    speak("Note saved!")

def readNotes():
    """Read out saved notes."""
    try:
        with open("notes.txt", "r") as f:
            notes = f.read()
        if notes:
            speak("Here are your notes.")
            print(notes)
            speak(notes)
        else:
            speak("You have no notes saved.")
    except FileNotFoundError:
        speak("No notes found.")

def main():
    wishMe()

    while True:
        query = takeCommand()
        if query == "none":
            continue

        # Basic commands
        if "open" in query:
            # Example: "open google"
            site = query.replace("open ", "").strip()
            openWebsite(site)

        elif "wikipedia" in query:
            # Example: "search wikipedia for Albert Einstein"
            topic = query.replace("wikipedia", "").replace("search", "").strip()
            if not topic:
                speak("Tell me what to search on Wikipedia.")
                topic = takeCommand()
            fetchWikipediaSummary(topic)

        elif "time" in query:
            getTime()

        elif "shutdown" in query or "restart" in query:
            systemCommand(query)

        elif "write note" in query or "take note" in query or "write a note" in query:
            writeNote()

        elif "read notes" in query or "show notes" in query:
            readNotes()

        elif "quit" in query or "exit" in query or "stop" in query:
            speak("Goodbye! Have a nice day!")
            sys.exit()

        else:
            # Fallback small talk or unknown commands
            if "how are you" in query:
                speak("I am fine, thank you. How can I assist you today?")
            elif "your name" in query:
                speak("I am your AI assistant.")
            else:
                speak("Sorry, I didn't understand that command. Please try again.")

if __name__ == "__main__":
    main()
