import requests

response = requests.get("https://api.github.com/search/repositories?q=python")

data = response.json()

print(data)