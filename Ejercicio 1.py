import pandas as pd

datos = pd.read_csv("ventas_categoria.csv")

print("DATOS ORIGINALES:")
print(datos)

grupo = datos.groupby("categoria")

print("\nTOTAL VENDIDO POR CATEGORIA:")
print(grupo["total"].sum())

print("\nPROMEDIO DE VENTAS:")
print(grupo["total"].mean())

print("\nVENTA MAXIMA:")
print(grupo["total"].max())

print("\nVENTA MINIMA:")
print(grupo["total"].min())

ordenado = datos.sort_values(
    by="total",
    ascending=False
)
print("\nVENTAS ORDENADAS DE MAYOR A MENOR:")
print(ordenado)
