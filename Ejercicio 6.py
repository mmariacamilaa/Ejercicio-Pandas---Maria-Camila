import pandas as pd

productos = pd.read_csv("productos.csv")
inventario = pd.read_csv("inventario.csv")

print("PRODUCTOS:")
print(productos)

print("\nINVENTARIO:")
print(inventario)

union_izquierda = pd.merge(
    productos,
    inventario,
    left_on="id_producto",
    right_on="cod_producto",
    how="left"
)

print("\nUNION LEFT:")
print(union_izquierda)

union_derecha = pd.merge(
    productos,
    inventario,
    left_on="id_producto",
    right_on="cod_producto",
    how="right"
)

print("\nUNION RIGHT:")
print(union_derecha)

verificacion = pd.merge(
    productos,
    inventario,
    left_on="id_producto",
    right_on="cod_producto",
    how="outer",
    indicator=True
)

print("\nVERIFICACION DE CONSISTENCIA:")
print(verificacion)

print("\nREGISTROS SIN COINCIDENCIA:")
print(verificacion[verificacion["_merge"] != "both"])
