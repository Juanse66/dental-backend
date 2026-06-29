from cavity_scanner import analyze_image
from PIL import Image
import csv

img = Image.open("test.jpg")

findings = analyze_image(img)

with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "toothId",
        "severity",
        "status",
        "brightness",
        "confidence"
    ])

    for f in findings:
        writer.writerow([
            f["toothId"],
            f["severity"],
            f["status"],
            f["brightness"],
            f["confidence"]
        ])

print("CSV created successfully")