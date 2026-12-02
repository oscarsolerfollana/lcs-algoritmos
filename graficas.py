# Dibuja las gráficas de tiempo y memoria a partir de resultados.csv
import csv
import matplotlib.pyplot as plt

NOMBRES = {"A_recursiva": "A. Recursiva", "B_hirschberg": "B. Hirschberg", "C_dinamica": "C. Dinámica"}
COLORES = {"A_recursiva": "#C0392B", "B_hirschberg": "#2E86C1", "C_dinamica": "#27AE60"}

# leemos el csv: para cada versión, una lista de n, de tiempos y de memorias
datos = {}
for v in NOMBRES:
    datos[v] = {"n": [], "tiempo": [], "memoria": []}

f = open("resultados.csv")
for fila in csv.DictReader(f):
    if fila["memoria_kib"] == "":   # la recursiva que no terminó
        continue
    v = fila["version"]
    datos[v]["n"].append(int(fila["n"]))
    datos[v]["tiempo"].append(float(fila["tiempo_s"]))
    datos[v]["memoria"].append(float(fila["memoria_kib"]) / 1024)  # pasamos a MiB
f.close()


def grafica(clave, titulo, eje_y, fichero, desde, hasta, log=False):
    plt.figure(figsize=(5, 3.4), dpi=150)
    for v in NOMBRES:
        xs = []
        ys = []
        for i in range(len(datos[v]["n"])):
            n = datos[v]["n"][i]
            if n >= desde and n <= hasta:
                xs.append(n)
                ys.append(datos[v][clave][i])
        if len(xs) > 0:
            plt.plot(xs, ys, marker="o", label=NOMBRES[v], color=COLORES[v])
    if log:
        plt.yscale("log")
    plt.title(titulo, fontsize=10)
    plt.xlabel("Longitud de cada cadena (n)")
    plt.ylabel(eje_y)
    plt.grid(alpha=0.3)
    plt.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig(fichero)
    plt.close()


# en la serie pequeña uso escala logarítmica porque la recursiva se dispara
grafica("tiempo", "Tiempo de CPU, cadenas pequeñas", "segundos (escala log)", "tiempo_pequenas.png", 0, 18, log=True)
grafica("tiempo", "Tiempo de CPU, cadenas grandes", "segundos", "tiempo_grandes.png", 250, 2000)
grafica("memoria", "Memoria máxima, cadenas grandes", "MiB", "memoria_grandes.png", 250, 2000)
print("Graficas guardadas: tiempo_pequenas.png, tiempo_grandes.png, memoria_grandes.png")
