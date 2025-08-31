import speech_recognition as sr
import pyttsx3
from my_agent import aiProcess
from utils.speech import speak



# Initialize Speech Recognition, Text-to-Speech, and API Keys
recognizer = sr.Recognizer()
engine = pyttsx3.init()



if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=1)
            word = recognizer.recognize_google(audio)
            print(f"You said: {word}")

            if word.lower() == "jarvis":
                speak("Yes?")
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    print(f"You said: {command}")
                    
                    output = aiProcess(command)
                    speak(output)
        
        except sr.UnknownValueError:
            print("Could not understand the audio, please try again.")
            speak("Please say it again.")
        except sr.WaitTimeoutError:
            print("Listening timed out. No voice detected.")
        except sr.RequestError:
            print("Could not request results from Google Speech API")
            speak("There was an issue with speech recognition. Please check your internet.")
        except Exception as e:
            print(f"Error: {e}")
