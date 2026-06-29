import pandas as pd

df = pd.read_csv("results.csv")

print()
print("----- ANALYSIS REPORT -----")
print()

print("Teeth analyzed:", len(df))

print(
    "Average confidence:",
    round(df["confidence"].mean() * 100, 1),
    "%"
)

print()

print("Severity distribution:")

print(df["severity"].value_counts())