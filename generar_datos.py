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
    
df = pd.DataFrame(ventas)
df.to_csv("ventas.csv", index=False)

    
print(df.head())