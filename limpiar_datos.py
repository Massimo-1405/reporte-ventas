import pandas as pd

df = pd.read_csv("ventas.csv")
df["producto"] = df["producto"].str.strip().str.upper()

print(df["producto"].value_counts())