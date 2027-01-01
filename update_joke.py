import re
import urllib.request
import json

# Fetch a random dad joke
url = "https://icanhazdadjoke.com"
req = urllib.request.Request(
    url, 
    headers={
        'Accept': 'application/json',
        'User-Agent': 'GitHub-Readme-Joke-Updater'
    }
)
response = urllib.request.urlopen(req)
data = json.loads(response.read().decode('utf-8'))

clean_joke = data['joke'].strip().replace('\n', ' ')
joke_text = f"{clean_joke} (Source: [icanhazdadjoke](https://icanhazdadjoke.com))"

# Read the current README
with open("README.md", "r", encoding="utf-8") as file:
    readme = file.read()

# Replace content between the markers
updated_readme = re.sub(
    r"<!-- JOKE_START -->.*?<!-- JOKE_END -->",
    f"<!-- JOKE_START -->\n{joke_text}\n<!-- JOKE_END -->",
    readme,
    flags=re.DOTALL
)

# Write the updated README
with open("README.md", "w", encoding="utf-8") as file:
    file.write(updated_readme)
