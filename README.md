# Pruebas de frontera e interiores en Python

Material reproducible del artículo de Giovanni Patrick Mejia Rondan y Dean Diego Pari Charrez. Una función asigna tarifas de 2, 5 u 8 según dos umbrales (10 y 20). El revisor acepta la versión si supera las seis entradas de su política.

## Reproducir el estudio

Desde esta carpeta, con Python 3.12 y su biblioteca estándar:

```sh
python experimento.py
python -m unittest -v
```

El primer comando regenera resultados.csv. El segundo verifica el contrato de las 31 entradas, los veredictos de las dos políticas y los totales publicados. GitHub Actions ejecuta ambos comandos y comprueba que el CSV regenerado coincida con la versión registrada.

| Política | Entradas | Versiones defectuosas detectadas |
|---|---|---|
| Interior | 4, 5, 14, 15, 24, 25 | 6/14 |
| Frontera | 9, 10, 11, 19, 20, 21 | 11/14 |

Se prueban 14 variantes defectuosas y un control correcto. Las 30 filas del CSV registran las decisiones de ambas políticas. Los ocho cambios de umbral favorecen las pruebas de frontera. Los tres defectos puntuales están situados deliberadamente en valores interiores seleccionados. Los otros tres defectos cambian una tarifa completa. El resultado describe este banco sintético.

## Análisis exhaustivo en Ubuntu

Ejecutar desde esta carpeta:

```bash
python3 experimento.py
python3 exhaustivo.py
python3 -m unittest -v
```

frecuencias.csv agrupa las 736 281 suites por puntuación y optimas.csv identifica las tres que alcanzan 13 detecciones.
