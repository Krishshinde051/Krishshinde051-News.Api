import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')

query = "Artificial Intelligence"
api = "3fb8423d16834299bc1ed749b1add196"

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-11-15&sortBy=publishedAt&apiKey={api}"

r = requests.get(url)
data = r.json()
articles = data["articles"]

for i, article in enumerate(articles, start=1):
    print(f"{i}. {article.get('title', 'No title')}")
    print(article.get("url", "No url"))
    print("-" * 50)
