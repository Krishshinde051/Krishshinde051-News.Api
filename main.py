import sys
import os
import requests
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

query = "Artificial Intelligence"
api = os.getenv("NEWS_API_KEY")

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-11-15&sortBy=publishedAt&apiKey={api}"

r = requests.get(url)
data = r.json()
articles = data["articles"]

for i, article in enumerate(articles, start=1):
    print(f"{i}. {article.get('title', 'No title')}")
    print(article.get("url", "No url"))
    print("-" * 50)