import requests

url = "http://127.0.0.1:5000/api/plan"

payload = {
    "findings": [
        {"toothId": "16", "severity": "severe", "status": "progressing"},
        {"toothId": "26", "severity": "moderate", "status": "new"},
        {"toothId": "36", "severity": "early", "status": "new"},
        {"toothId": "46", "severity": "none", "status": "none"},
    ],
    "overallRisk": "high"
}

response = requests.post(url, json=payload)

print(response.json())