import requests

url = "https://api.github.com/search/repositories?q=python"
params = {
    "age": "20s",
    "category": "book"
}

response = requests.get(url, params=params)
data = response.json()

for item in data["items"]:
    print(item["title"], item["rating"])
