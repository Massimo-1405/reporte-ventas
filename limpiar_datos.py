import pandas as pd

df = pd.read_csv("ventas.csv")
df["producto"] = df["producto"].str.strip().str.upper()
cant_filas = len(df)
df = df.drop_duplicates()

print(df["producto"].value_counts())
print(cant_filas - len(df))