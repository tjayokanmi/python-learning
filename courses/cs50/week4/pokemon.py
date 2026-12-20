import requests

res = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu", timeout=10)
pokemon = res.json()
print("Name:", pokemon["name"])
print("Height:", pokemon["height"])
print("Moves:", [m["move"]["name"] for m in pokemon["moves"][:3]])