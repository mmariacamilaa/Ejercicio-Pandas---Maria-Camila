import pandas as pd

ventas = pd.read_csv("registro_ventas.csv")

clientes = pd.read_excel("registro_clientes.xlsx")
clientes = clientes.rename(columns={
    "id_clientes": "codigo_cliente",
    "nombre": "nombre_cliente"
})

clientes.columns = clientes.columns.str.strip().str.lower()

print("Columnas encontradas:", clientes.columns.tolist())

articulos = pd.read_csv("catalogo_articulos.csv")
articulos = articulos.rename(columns={
    "id_producto": "codigo_articulo",
    "producto": "articulo"
})

zonas = pd.read_json("zonas_comerciales.json")

print("TODOS LOS ARCHIVOS FUERON IMPORTADOS CORRECTAMENTE")

ventas = ventas.drop_duplicates()
clientes = clientes.drop_duplicates()
articulos = articulos.drop_duplicates()
zonas = zonas.drop_duplicates()

clientes["nombre_cliente"] = clientes["nombre_cliente"].astype(str).str.strip()
clientes["ciudad"] = clientes["ciudad"].str.strip()

articulos["articulo"] = articulos["articulo"].str.strip()
articulos["categoria"] = articulos["categoria"].str.strip()

zonas["nombre_zona"] = zonas["nombre_zona"].str.strip()

ventas["cantidad"] = pd.to_numeric(
    ventas["cantidad"], errors="coerce"
)

ventas["precio_unitario"] = pd.to_numeric(
    ventas["precio_unitario"], errors="coerce"
)

ventas = ventas.dropna(
    subset=[
        "codigo_venta",
        "codigo_cliente",
        "codigo_articulo",
        "codigo_zona",
        "cantidad",
        "precio_unitario"
    ]
)

ventas["total"] = (
    ventas["cantidad"] * ventas["precio_unitario"]
)

print("\nDATOS LIMPIOS:")
print(ventas)

tabla = pd.merge(
    ventas,
    clientes,
    on="codigo_cliente",
    how="inner"
)

tabla = pd.merge(
    tabla,
    articulos,
    on="codigo_articulo",
    how="inner"
)

tabla = pd.merge(
    tabla,
    zonas,
    on="codigo_zona",
    how="inner"
)

print("\nTABLA GENERAL INTEGRADA:")
print(tabla)

ventas_region = tabla.groupby(
    "nombre_zona"
)["total"].sum()

print("\nVENTAS POR REGION:")
print(ventas_region)

ventas_articulo = tabla.groupby(
    "articulo"
)["total"].sum()

print("\nVENTAS POR PRODUCTO:")
print(ventas_articulo)

ticket_cliente = tabla.groupby(
    ["codigo_cliente", "nombre_cliente"]
)["total"].mean()

print("\nTICKET PROMEDIO POR CLIENTE:")
print(ticket_cliente)

tabla.to_csv("reporte_general_2025.csv", index=False)

ventas_region.to_csv("reporte_ventas_region.csv")

ventas_articulo.to_csv("reporte_ventas_articulos.csv")

ticket_cliente.to_csv("reporte_ticket_clientes.csv")

print("\nTODOS LOS REPORTES FUERON CREADOS CORRECTAMENTE")
