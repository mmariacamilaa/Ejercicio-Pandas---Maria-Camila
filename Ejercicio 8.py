import pandas as pd

enero = pd.read_csv("ventas_enero.csv")
febrero = pd.read_csv("ventas_febrero.csv")
marzo = pd.read_csv("ventas_marzo.csv")

print("VENTAS DE ENERO:")
print(enero)

print("\nVENTAS DE FEBRERO:")
print(febrero)

print("\nVENTAS DE MARZO:")
print(marzo)

ventas_trimestre = pd.concat(
    [enero, febrero, marzo],
    ignore_index=True
)

print("\nDATASET TRIMESTRAL:")
print(ventas_trimestre)

print("\nTOTAL VENDIDO EN EL TRIMESTRE:")
print(ventas_trimestre["total"].sum())

ventas_trimestre.to_csv(
    "ventas_trimestrales.csv",
    index=False
)

print("\nDataset trimestral creado correctamente.")
