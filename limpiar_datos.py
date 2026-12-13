import pandas as pd

df = pd.read_csv("ventas.csv")
filas_inicio = len(df)

df["producto"] = df["producto"].str.strip().str.upper()
df = df.drop_duplicates()

vacios = df["cantidad"].isna().sum()
print(f"Cantidades vacías: {vacios}")

df = df.dropna(subset=["cantidad"])   # <- acá va el dropna

df["cantidad"] = df["cantidad"].astype(int)

print(df.isna().sum())
print(len(df))
print(f"Filas eliminadas en total: {filas_inicio - len(df)}")