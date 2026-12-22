import pandas as pd

df = pd.read_csv("ads_data.csv")

df.columns = df.columns.str.strip()

print("COLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA INFORMATION:")
df.info()

print("\nDATA DESCRIPTION:")
print(df.describe())