import pandas as pd

clientes = pd.read_csv("clientes.csv")
compras = pd.read_csv("compras.csv")

print("DATOS DE CLIENTES:")
print(clientes)

print("\nDATOS DE COMPRAS:")
print(compras)

tabla = pd.merge(
    clientes,
    compras,
    on="id_cliente",
    how="inner"
)

print("\nTABLA CONSOLIDADA:")
print(tabla)

tabla.to_csv("tabla_consolidada.csv", index=False)

print("\nArchivo consolidado creado correctamente.")
