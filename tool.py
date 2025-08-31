import webbrowser
from agents import  function_tool
import utils.musicLibrary as musicLibrary
import requests



@function_tool
def processCommand(c: str) -> str:
  
    """
    Tool to process user commands like opening websites, playing music, or fetching news.
    """
    
    newsapi = ""
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
        return "Opening Google..."
    
    elif "play song" in c.lower():
        webbrowser.open("https://www.youtube.com/watch?v=JVtKEX90SZ0")
        return "Playing a song on YouTube."
    
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
        return "Opening YouTube..."
    
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
        return "Opening LinkedIn..."
    
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
            return f"Playing {song} from your library."
        else:
            return "Song not found in the library."
    
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=pk&apiKey={newsapi}")
        if r.status_code == 200:
            articles = r.json().get('articles', [])
            headlines = [article['title'] for article in articles[:5]]
            return "Here are the top news headlines: " + " | ".join(headlines)
        else:
            return "I couldn't fetch the news at the moment."
    
    else:
        return f"No matching command found for: {c}"
