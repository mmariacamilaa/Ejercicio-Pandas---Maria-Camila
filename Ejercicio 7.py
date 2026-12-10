import pandas as pd

empleados = pd.read_csv("empleados.csv")
salarios = pd.read_csv("salarios.csv")

print("ARCHIVOS IMPORTADOS CORRECTAMENTE")

empleados = empleados.set_index("id_empleado")
salarios = salarios.set_index("id_empleado")

print("\nEMPLEADOS:")
print(empleados)

print("\nSALARIOS:")
print(salarios)

resultado = empleados.join(salarios)

print("\nRESULTADO DE LA UNION:")
print(resultado)

print("\nVALIDACION DE RESULTADOS")

print("Cantidad de empleados:", len(empleados))
print("Cantidad de salarios:", len(salarios))
print("Cantidad de registros unidos:", len(resultado))

print("\n¿Hay salarios vacíos?")
print(resultado["salario"].isnull().any())

print("\n¿Hay identificadores duplicados?")
print(resultado.index.duplicated().any())

print("\nEJERCICIO 7 FINALIZADO CORRECTAMENTE")
