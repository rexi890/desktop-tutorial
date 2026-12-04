from time import perf_counter
import csv

def buscar_secuencial(lista, objetivo):
    for indice, elemento in enumerate(lista):
        if elemento == objetivo:
            return indice
    return -1

tamanos = [10000, 20000, 30000, 40000, 50000,
           60000, 70000, 80000, 90000, 100000]

repeticiones = 50
resultados = []

for n in tamanos:
    datos = list(range(n))
    objetivo = n - 1

    inicio = perf_counter()
    for _ in range(repeticiones):
        buscar_secuencial(datos, objetivo)
    fin = perf_counter()

    tiempo_promedio_ms = (fin - inicio) * 1000 / repeticiones
    resultados.append([n, tiempo_promedio_ms])

with open("datos_busqueda_lineal.csv", "w", newline="") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["cantidad_elementos", "tiempo_promedio_ms"])
    escritor.writerows(resultados)

for n, tiempo in resultados:
    print(f"{n} elementos: {tiempo:.4f} ms por búsqueda")

print("\nSe guardaron los datos en datos_busqueda_lineal.csv")
