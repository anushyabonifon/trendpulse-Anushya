import requests
import time
import json
import os
from datetime import datetime

headers = {"User-Agent": "TrendPulse/1.0"}

categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

def categorize(title):
    t = title.lower()
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in t:
                return category
    return None

url = "https://hacker-news.firebaseio.com/v0/topstories.json"

try:
    response = requests.get(url, headers=headers)
    story_ids = response.json()[:500]
except:
    print("Failed to fetch top stories")
    story_ids = []

results = []
category_counts = {key: 0 for key in categories.keys()}

for category in categories.keys():
    for story_id in story_ids:
        if category_counts[category] >= 25:
            break
        try:
            story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
            res = requests.get(story_url, headers=headers)
            data = res.json()
            if data and "title" in data:
                assigned = categorize(data["title"])
                if assigned == category:
                    item = {
                        "post_id": data.get("id"),
                        "title": data.get("title"),
                        "category": assigned,
                        "score": data.get("score"),
                        "num_comments": data.get("descendants"),
                        "author": data.get("by"),
                        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    results.append(item)
                    category_counts[category] += 1
        except:
            print(f"Failed to fetch story {story_id}")
    time.sleep(2)

os.makedirs("data", exist_ok=True)

filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

with open(filename, "w") as f:
    json.dump(results, f, indent=4)

print(f"Collected {len(results)} stories. Saved to {filename}")