import requests
import json

url = "http://127.0.0.1:5000/api/pricing"

payload = {
    "estimatedBaseCostCAD": 950
}

response = requests.post(url, json=payload)

print(json.dumps(response.json(), indent=2))