"""Reproducir con Python 3: python experimento.py. Sin dependencias."""
import csv
from pathlib import Path

def tarifa(x, a=10, b=20, baja=2, media=5, alta=8):
    if x < a:
        return baja
    if x < b:
        return media
    return alta

def especificacion(x):
    return 2 if x in range(10) else 5 if x in range(10, 20) else 8

def variantes():
    yield "control", lambda x: tarifa(x)
    for umbral in ("a", "b"):
        origen = 10 if umbral == "a" else 20
        for delta in (-2, -1, 1, 2):
            yield f"{umbral}{delta:+}", lambda x,k=umbral,v=origen+delta: tarifa(x, **{k:v})
    for tramo, valor in (("baja", 3), ("media", 6), ("alta", 9)):
        yield tramo, lambda x,k=tramo,v=valor: tarifa(x, **{k:v})
    for punto in (5, 15, 25):
        yield f"local{punto}", lambda x,p=punto: tarifa(x) + (x == p)

suites = {"interior": (4,5,14,15,24,25), "frontera": (9,10,11,19,20,21)}
def discrepancias(f, entradas):
    return [x for x in entradas if f(x) != especificacion(x)]

if __name__ == "__main__":
    ruta = Path(__file__).with_name("resultados.csv")
    with ruta.open("w", newline="", encoding="utf-8") as salida:
        escritor = csv.writer(salida)
        escritor.writerow(["variante","politica","casos_ejecutados","entradas_con_fallo","decision","defecto_en_dominio"])
        for nombre, f in variantes():
            for politica, entradas in suites.items():
                fallos = discrepancias(f, entradas)
                escritor.writerow([nombre, politica, len(entradas), str(fallos), "devolver" if fallos else "aceptar", bool(discrepancias(f,range(31)))])
