import pandas as pd

matematicas = pd.read_csv("notas_matematicas.csv")
estadistica = pd.read_csv("notas_estadistica.csv")

print("NOTAS DE MATEMATICAS:")
print(matematicas)

print("\nNOTAS DE ESTADISTICA:")
print(estadistica)

matematicas = matematicas.set_index("id_estudiante")
estadistica = estadistica.set_index("id_estudiante")

tabla_academica = pd.concat(
    [matematicas, estadistica],
    axis=1
)

print("\nTABLA ACADEMICA CONSOLIDADA:")
print(tabla_academica)

tabla_academica.to_csv("tabla_academica.csv")

print("\nTabla academica creada correctamente.")
