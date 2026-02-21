import requests

query=input("Enter the topic you want to search for: ")
api="your_api_key_here"

url=f"https://newsapi.org/v2/everything?q={query}&from=2026-01-05&sortBy=publishedAt&apiKey={api}"

r=requests.get(url)
data=r.json()
articles=data['articles']

for index,article in enumerate(articles):
    print(index+1,article['title'],article['url'])
    print("\n******************************\n")
print(url)