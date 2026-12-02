# make        -> tests + experimentos + gráficas
# make test   -> solo los tests
all: test experimentos graficas

test:
	python3 -m unittest -v test_lcs

experimentos:
	python3 experimentos.py

graficas:
	python3 graficas.py

limpiar:
	rm -f resultados.csv *.png
