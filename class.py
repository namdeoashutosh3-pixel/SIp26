from urllib.request import urlopen
import json

with urlopen('https://api.github.com/') as response:
    print(response.geturl())
    print(response.status)

url = "https://pokeapi.co/api/v2/pokemon/pikachu"

try:
    with urlopen(url, timeout=10) as response:
        if response.status == 200:
            data = json.loads(response.read().decode("utf-8"))
            print("Name:", data["name"])
            print("Height:", data["height"])
            print("weight:", data["weight"])
        else:
            print("request failed")
except Exception:
    print("request failed")
