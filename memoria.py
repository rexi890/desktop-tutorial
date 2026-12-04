import csv
import tracemalloc

tamanos = [10000, 20000, 30000, 40000, 50000,
           60000, 70000, 80000, 90000, 100000]

resultados = []

for n in tamanos:
    tracemalloc.start()
    datos = list(range(n))
    memoria_actual, memoria_pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    resultados.append([n, memoria_actual / 1024, memoria_pico / 1024])
    del datos

with open("datos_memoria_lineal.csv", "w", newline="") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([
        "cantidad_elementos",
        "memoria_actual_kb",
        "memoria_pico_kb"
    ])
    escritor.writerows(resultados)

for n, actual, pico in resultados:
    print(f"{n} elementos: {actual:.2f} KB usados, {pico:.2f} KB pico")

print("\nSe guardaron los datos en datos_memoria_lineal.csv")