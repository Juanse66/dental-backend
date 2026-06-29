import requests

url = "http://127.0.0.1:5000/api/cdcp"

for income in [55000, 75000, 95000]:

    payload = {
        "totalCAD": 950,
        "adjustedFamilyIncome": income,
        "patientAge": 30
    }

    response = requests.post(url, json=payload)

    data = response.json()

    print(f"\n--- Income: ${income:,} ---")
    print(f"Coverage: {data['coveragePercent']}%")
    print(f"CDCP pays: ${data['cdcpPaysCAD']}")
    print(f"Patient pays: ${data['patientPaysCAD']}")