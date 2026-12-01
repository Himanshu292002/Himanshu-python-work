import pyttsx3
import pywhatkit
import pyautogui
from datetime import datetime

def speak(text):
    engine=pyttsx3.init()
    voices=engine.getProperty('voices')
    engine.setProperty('voice',voices[0].id)
    engine.setProperty('rate',150)
    engine.setProperty('volume',1)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

speak("Hii i'm your voice assistant")
while True:
    cmd=input("you:")
    if cmd=="hello":
        speak("hello,how are you")
        print("hello,how are you")

    elif cmd=="open google":
        speak("opening google")
        print("opening google")
        a=input("what should i search for you:")
        pywhatkit.search(a)
    
    elif cmd=="open youtube":
        speak("opening youtube")
        print("opening youtube")
        a=input("what should i play for you:")
        pywhatkit.playonyt(a)
    
    elif cmd=="current time":
        current_time=datetime.now().strftime("%H.%M,%S")
        speak(f"the current time is {current_time}")
        print(f"the current time is{current_time}")

    elif cmd=="volume up":
        speak("ok volume up")
        pyautogui.press("volume up")
        
    elif cmd=="volume down":
        speak("ok volume down")
        pyautogui.press("volumedown")

    elif cmd=="volume mute":
        speak("ok volume mute")
        pyautogui.press("volumemute")

    elif cmd=="exit":
        speak("ook by by")
        print("okk by by")
        exit()
    
    