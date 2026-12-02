# Experimentos: tiempo de CPU y memoria máxima de las tres versiones.
# Guarda los resultados en resultados.csv y los muestra por pantalla.
import csv
import random
import time
import tracemalloc

from lcs import lcs_recursiva, lcs_hirschberg, lcs_dinamica, TiempoAgotado

ALFABETO = "ACGT"     # cadenas tipo ADN
SEMILLA = 2025        # para que los resultados se puedan repetir
LIMITE_A = 60         # segundos como máximo para la versión recursiva

# serie pequeña: la pueden hacer las tres versiones
SERIE_PEQUENA = [8, 10, 12, 14, 16, 18]
# serie grande: solo Hirschberg y dinámica (la recursiva no termina)
SERIE_GRANDE = [250, 500, 1000, 1500, 2000]

VERSIONES = ["A_recursiva", "B_hirschberg", "C_dinamica"]


def cadena_aleatoria(n):
    cadena = ""
    for i in range(n):
        cadena = cadena + random.choice(ALFABETO)
    return cadena


def ejecutar(version, a, b):
    if version == "A_recursiva":
        return lcs_recursiva(a, b, LIMITE_A)
    elif version == "B_hirschberg":
        return lcs_hirschberg(a, b)
    else:
        return lcs_dinamica(a, b)


# ejecuta 3 veces y devuelve la mediana del tiempo
def medir_tiempo(version, a, b):
    tiempos = []
    for i in range(3):
        inicio = time.process_time()
        resultado = ejecutar(version, a, b)
        tiempos.append(time.process_time() - inicio)
    tiempos.sort()
    return tiempos[1], resultado


# la memoria se mide en una ejecución aparte porque tracemalloc hace el programa más lento
def medir_memoria(version, a, b):
    tracemalloc.start()
    ejecutar(version, a, b)
    actual, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return pico / 1024  # en KiB


def main():
    random.seed(SEMILLA)
    tamanos = SERIE_PEQUENA + SERIE_GRANDE

    filas = []
    print("n, version, longitud LCS, tiempo (s), memoria (KiB)")
    for n in tamanos:
        a = cadena_aleatoria(n)
        b = cadena_aleatoria(n)
        for version in VERSIONES:
            # la recursiva solo la probamos con las cadenas pequeñas
            if version == "A_recursiva" and n not in SERIE_PEQUENA:
                continue
            try:
                t, res = medir_tiempo(version, a, b)
                mem = medir_memoria(version, a, b)
                fila = [n, version, len(res), round(t, 6), round(mem, 1)]
            except TiempoAgotado:
                fila = [n, version, "", ">" + str(LIMITE_A), ""]
            filas.append(fila)
            print(fila)

    # newline="" evita que salgan líneas en blanco en el csv (pasa en Windows)
    f = open("resultados.csv", "w", newline="")
    escritor = csv.writer(f)
    escritor.writerow(["n", "version", "longitud_lcs", "tiempo_s", "memoria_kib"])
    for fila in filas:
        escritor.writerow(fila)
    f.close()
    print("Resultados guardados en resultados.csv")


main()
