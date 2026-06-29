import requests

url = "http://127.0.0.1:5000/api/scan"

with open("test.jpg", "rb") as f:
    response = requests.post(url, files={"image": f})

print(response.json())