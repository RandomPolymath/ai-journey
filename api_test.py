import json
import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1")
print("Status:", response.status_code)

data = response.json()
print(data["name"], "-", data["email"])
print(data["address"]["city"])
print(data["company"]["name"])

print(json.dumps(data, indent=2))