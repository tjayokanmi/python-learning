import requests

res = requests.get("https://dog.ceo/api/breeds/image/random", timeout=10)
data = res.json()
print(data["message"])