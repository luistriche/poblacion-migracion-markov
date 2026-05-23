# Poblacion - Modelo de Migracion con Markov Chains

Modelo matematico de simulacion poblacional usando cadenas de Markov (matrices de transicion). Proyecta la distribucion de poblacion entre ciudad y suburbios a lo largo de 30 anos.

## Contenido

- `15D.py` - Script principal con dos visualizaciones:
  1. Transformacion lineal (shear + reflection) en un cuadrado unitario
  2. Modelo de migracion: simulacion de 30 anos con matriz de transicion
- `14D.py` - Transformaciones lineales basicas

## Requisitos

```
pip install numpy matplotlib
```

## Uso

```bash
python 15D.py
```

Las graficas se guardan automaticamente como PNG.

## Resultado

El modelo parte de 600,000 habitantes en ciudad y 400,000 en suburbios,
aplicando una matriz de transicion que cada ano mueve el 5% de la ciudad
a suburbios y el 3% de suburbios a ciudad.

## Autor

Luis Triche - Data Science student at UNRC
