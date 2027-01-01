import os
import re
import urllib.request
import json

# Load comma-separated blocked words from GitHub Secret
raw_words = os.environ.get("BLOCKED_WORDS", "")
BLOCKED_WORDS = {w.strip().lower() for w in raw_words.split(",") if w.strip()}

def fetch_clean_joke():
    url = "https://icanhazdadjoke.com"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "GitHub-Readme-Joke-Updater"
        }
    )
    
    for _ in range(25):
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode("utf-8"))
        joke = data["joke"].strip().replace("\n", " ")
        
        words_in_joke = set(re.findall(r"\b[\w-]+\b", joke.lower()))
        if not words_in_joke.intersection(BLOCKED_WORDS):
            return joke
            
    raise RuntimeError("Could not find a clean joke after 25 attempts.")

clean_joke = fetch_clean_joke()
joke_text = f"{clean_joke} (Source: [icanhazdadjoke](https://icanhazdadjoke.com))"

with open("README.md", "r", encoding="utf-8") as file:
    readme = file.read()

updated_readme = re.sub(
    r"<!-- JOKE_START -->.*?<!-- JOKE_END -->",
    f"<!-- JOKE_START -->\n{joke_text}\n<!-- JOKE_END -->",
    readme,
    flags=re.DOTALL
)

with open("README.md", "w", encoding="utf-8") as file:
    file.write(updated_readme)
