"""Enumerar las suites de seis entradas y guardar sus puntuaciones."""
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path
from experimento import variantes, discrepancias

def enumerar():
    fallos = [set(discrepancias(f, range(31))) for nombre, f in variantes() if nombre != 'control']
    frecuencias = Counter()
    optimas = []
    mejor = -1
    for entradas in combinations(range(31), 6):
        suite = set(entradas)
        puntos = sum(bool(suite & error) for error in fallos)
        frecuencias[puntos] += 1
        if puntos > mejor:
            mejor = puntos
            optimas = []
        if puntos == mejor:
            optimas.append(entradas)
    return frecuencias, optimas

if __name__ == '__main__':
    frecuencias, optimas = enumerar()
    for nombre, cabecera, filas in [
        ('frecuencias.csv', ['detecciones', 'cantidad'], sorted(frecuencias.items())),
        ('optimas.csv', [f'entrada_{i}' for i in range(1, 7)], optimas)
    ]:
        with Path(__file__).with_name(nombre).open('w', newline='') as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(cabecera)
            escritor.writerows(filas)
