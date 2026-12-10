import pandas as pd

datos = pd.read_csv("ventas_detalladas.csv")

print("DATOS ORIGINALES:")
print(datos)

grupo = datos.groupby("categoria")

resultado = grupo.agg({
    "total": "sum",
    "precio": "mean",
    "cantidad": "sum"
})

print("\nRESULTADOS POR CATEGORIA:")
print(resultado)
