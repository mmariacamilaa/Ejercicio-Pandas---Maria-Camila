import pandas as pd

ventas = pd.read_csv("ventas.csv")

clientes = pd.read_excel("clientes.xlsx")

regiones = pd.read_json("regiones.json")

print("VENTAS:")
print(ventas)

print("\nCLIENTES:")
print(clientes)

print("\nREGIONES:")
print(regiones)

tabla = pd.merge(
    ventas,
    clientes,
    on="id_cliente",
    how="inner"
)
tabla = pd.merge(
    tabla,
    regiones,
    on="id_region",
    how="inner"
)

print("\nTABLA ANALITICA COMPLETA:")
print(tabla)

tabla.to_csv("tabla_analitica.csv", index=False)

print("\nTabla analitica creada correctamente.")
