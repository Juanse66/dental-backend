import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results.csv")

# Confidence chart
plt.figure(figsize=(6,4))
plt.bar(df["toothId"], df["confidence"])

plt.title("Confidence by Tooth")
plt.xlabel("Tooth")
plt.ylabel("Confidence")

plt.savefig("confidence_chart.png")

print("Chart saved")
