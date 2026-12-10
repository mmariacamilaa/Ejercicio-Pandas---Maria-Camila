import pandas as pd

datos = pd.read_excel("ventas_vendedores.xlsx")

print("DATOS ORIGINALES:")
print(datos)

grupo = datos.groupby("zona")

print("\nTOTAL VENDIDO POR ZONA:")
print(grupo["total"].sum())

print("\nPROMEDIO DE VENTAS POR ZONA:")
print(grupo["total"].mean())

print("\nCANTIDAD DE VENTAS POR ZONA:")
print(grupo["total"].count())
