import random
import datetime
import pandas as pd

PRODUCTOS = {
    "YERBA" : 1500, 
    "LECHE" : 1000,
    "CHICLES" : 200,
    "AGUA" : 2000,
    "GASEOSA" : 2500,
    "QUESO" : 3000
}

def generar_venta():
    producto = random.choice(list(PRODUCTOS))
    venta = {}
    
    precio = PRODUCTOS[producto]
    fecha = datetime.date(2026, 1, 1) + datetime.timedelta(days=random.randint(0, 364))
    cantidad = random.randint(1,5)
    venta["fecha"] = fecha
    venta["producto"] = producto
    venta["cantidad"] = cantidad
    venta["precio_unitario"] = precio
     
    return venta

ventas = []

for _ in range(300):
    ventas.append(generar_venta())
    
def ensuciar(ventas):
    res = []
    for venta in ventas:
        if random.random() < 0.05:
            venta["cantidad"] = None
        if random.random() < 0.05:
            res.append(venta.copy())
        res.append(venta)
        if random.random() < 0.05:
            venta["producto"] = venta["producto"].lower()  
        if random.random() < 0.05:
            venta["producto"] = " " + venta["producto"] + " "         
    return res

ventas = ensuciar(ventas)
    
df = pd.DataFrame(ventas)
df.to_csv("ventas.csv", index=False)

print(df.isna().sum())
print(df.duplicated().sum())
print(df["producto"].value_counts())
print(df.head())