# Subsecuencia común más larga (LCS) de dos cadenas.
# Tres versiones: recursiva directa, Hirschberg (divide y vencerás) y programación dinámica.
# Las tres devuelven la subsecuencia (no solo su longitud).

import time


# Error que lanzamos cuando la versión recursiva tarda demasiado
class TiempoAgotado(Exception):
    pass


# ---------------------------------------------------------------
# Versión A: recursiva directa, sin memorización
# ---------------------------------------------------------------
def lcs_recursiva(a, b, limite_segundos=None):
    fin = None
    if limite_segundos is not None:
        fin = time.process_time() + limite_segundos
    return recursiva(a, b, 0, 0, fin)


# i y j son las posiciones desde las que miramos cada cadena
def recursiva(a, b, i, j, fin):
    if fin is not None and time.process_time() > fin:
        raise TiempoAgotado()

    if i == len(a) or j == len(b):
        return ""

    if a[i] == b[j]:
        return a[i] + recursiva(a, b, i + 1, j + 1, fin)

    # si no coinciden, probamos a saltar un carácter de cada cadena
    # y nos quedamos con la opción más larga
    opcion1 = recursiva(a, b, i + 1, j, fin)
    opcion2 = recursiva(a, b, i, j + 1, fin)
    if len(opcion1) >= len(opcion2):
        return opcion1
    else:
        return opcion2


# ---------------------------------------------------------------
# Versión C: programación dinámica tabular
# ---------------------------------------------------------------
def lcs_dinamica(a, b):
    n = len(a)
    m = len(b)

    # tabla[i][j] = longitud de la LCS de a[:i] y b[:j]
    tabla = []
    for i in range(n + 1):
        tabla.append([0] * (m + 1))

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                tabla[i][j] = tabla[i - 1][j - 1] + 1
            elif tabla[i - 1][j] >= tabla[i][j - 1]:
                tabla[i][j] = tabla[i - 1][j]
            else:
                tabla[i][j] = tabla[i][j - 1]

    # reconstrucción: recorremos la tabla desde la esquina hacia atrás
    resultado = ""
    i = n
    j = m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            resultado = a[i - 1] + resultado
            i = i - 1
            j = j - 1
        elif tabla[i - 1][j] >= tabla[i][j - 1]:
            i = i - 1
        else:
            j = j - 1
    return resultado


# ---------------------------------------------------------------
# Versión B: divide y vencerás de Hirschberg
# ---------------------------------------------------------------

# Calcula solo la última fila de la tabla de la programación dinámica,
# guardando únicamente dos filas en memoria.
# fila[j] = longitud de la LCS de a completa y b[:j]
def ultima_fila(a, b):
    anterior = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        actual = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                actual[j] = anterior[j - 1] + 1
            elif anterior[j] >= actual[j - 1]:
                actual[j] = anterior[j]
            else:
                actual[j] = actual[j - 1]
        anterior = actual
    return anterior


def lcs_hirschberg(a, b):
    # casos base
    if len(a) == 0 or len(b) == 0:
        return ""
    if len(a) == 1:
        if a in b:
            return a
        else:
            return ""

    # partimos a por la mitad
    mitad = len(a) // 2
    a_izq = a[:mitad]
    a_der = a[mitad:]

    izquierda = ultima_fila(a_izq, b)
    # la parte derecha se calcula con las dos cadenas al revés
    derecha = ultima_fila(a_der[::-1], b[::-1])

    # buscamos por dónde cortar b para que la suma sea la máxima
    mejor = -1
    corte = 0
    for k in range(len(b) + 1):
        suma = izquierda[k] + derecha[len(b) - k]
        if suma > mejor:
            mejor = suma
            corte = k

    # resolvemos las dos mitades por separado y juntamos
    return lcs_hirschberg(a_izq, b[:corte]) + lcs_hirschberg(a_der, b[corte:])


# Comprueba que s aparece dentro de cadena en el mismo orden
# (no hace falta que las letras estén seguidas)
def es_subsecuencia(s, cadena):
    pos = 0
    for c in cadena:
        if pos < len(s) and s[pos] == c:
            pos = pos + 1
    return pos == len(s)


if __name__ == "__main__":
    x = "ABCBDAB"
    y = "BDCABA"
    print("A (recursiva):", lcs_recursiva(x, y))
    print("B (Hirschberg):", lcs_hirschberg(x, y))
    print("C (dinamica):", lcs_dinamica(x, y))
