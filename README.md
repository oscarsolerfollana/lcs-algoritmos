# LCS: recursiva, Hirschberg y programación dinámica

Actividad 1 de algoritmia. Tres formas de calcular la subsecuencia común más larga (LCS) de dos cadenas y una comparación de su tiempo y memoria.

## Ficheros

| Fichero | Qué hace |
|---|---|
| `lcs.py` | Las tres versiones: `lcs_recursiva` (A), `lcs_hirschberg` (B) y `lcs_dinamica` (C) |
| `test_lcs.py` | Pruebas: las tres versiones tienen que dar la misma longitud y una subsecuencia válida |
| `experimentos.py` | Genera las parejas de cadenas, mide tiempo de CPU y memoria máxima y crea `resultados.csv` |
| `graficas.py` | Dibuja las gráficas a partir de `resultados.csv` |
| `Makefile` | Lo ejecuta todo con un solo comando |

## Cómo ejecutarlo

Hace falta Python 3.10 o superior. El código de las tres versiones no usa ninguna librería; solo las gráficas usan matplotlib.

```bash
pip install -r requirements.txt   # solo la primera vez
make                              # tests + experimentos + gráficas (unos 2 minutos)
```

Otros comandos:

```bash
make test           # solo las pruebas
make experimentos   # solo las mediciones
python3 lcs.py      # ejemplo rápido con "ABCBDAB" y "BDCABA"
```

## Experimentos

- Cadenas aleatorias de ADN (`ACGT`) con semilla fija (2025), así que los resultados se pueden repetir.
- Serie pequeña: n = 8, 10, 12, 14, 16 y 18 (las tres versiones).
- Serie grande: n = 250, 500, 1000, 1500 y 2000 (solo B y C; la recursiva no termina en un tiempo razonable).
- Tiempo: `time.process_time()`, mediana de 3 repeticiones.
- Memoria: pico de `tracemalloc`, en una ejecución aparte para que no afecte al tiempo.
