import pandas as pd

datos = pd.read_csv("ventas_fechas.csv")

print("DATOS ORIGINALES:")
print(datos)

datos["fecha"] = pd.to_datetime(datos["fecha"])

datos["año"] = datos["fecha"].dt.year
datos["mes"] = datos["fecha"].dt.month

print("\nDATOS CON AÑO Y MES:")
print(datos)

grupo = datos.groupby(["año", "mes"])

total_mensual = grupo["total"].sum()

print("\nTOTAL DE VENTAS POR MES:")
print(total_mensual)
