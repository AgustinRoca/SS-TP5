# SS-TP5: Dinámica peatonal con el Contractile Particle Model

Trabajo práctico número 5 de Simulación de Sistemas (ITBA, primer cuatrimestre de 2021).

Simula la evacuación de peatones de una habitación de 20 x 20 m por una puerta con el Contractile Particle Model
(CPM): partículas de radio variable (0.15 a 0.32 m) que se contraen al chocar y se dirigen a un primer objetivo en la
puerta y después a uno a 10 m de ella. Los experimentos miden las partículas egresadas en el tiempo (200 partículas,
puerta de 1.2 m) y el caudal para distintos anchos de puerta (1.2 a 3.0 m) y cantidades de partículas.

Autores (según el historial de git): Agustín Roca ([@AgustinRoca](https://github.com/AgustinRoca)),
[@gbarbieripederiva](https://github.com/gbarbieripederiva) y Julian Neuss ([@JulianNeuss](https://github.com/JulianNeuss)).

**Estado:** trabajo práctico terminado, no se mantiene. En 2026 se corrigieron la dirección de escape de la segunda
partícula en un contacto (se calculaba a partir de la de la primera) y el caudal de `graphCD.py` (promediaba 0 a
100 s, con el arranque y la sala ya vacía; ahora usa el tramo entre el 20% y el 80% de salidas), así que los
resultados no coinciden exactamente con los entregados en 2021.

## Requisitos

- JDK (probado con Temurin 17)
- GNU Make y bash
- Python 3.10 o superior para los gráficos (dependencias fijadas en `requirements.txt`)
- ffmpeg, para guardar la animación en `.avi`

## Compilar y correr

Los programas Java leen y escriben en `./data`, así que se corren desde la raíz del repo. Los parámetros son
constantes al principio de cada clase.

```bash
make compile
make generateFiles   # paredes, objetivos y partículas iniciales -> data/system.txt
make run             # simula hasta que salen todas las partículas -> data/output.txt
make experimentsAB   # 10 corridas con 200 partículas -> data/experiment/experimentAB.txt
make experimentCD    # 3 corridas por ancho de puerta -> data/experiment/experimentCD.txt
```

## Gráficos

```bash
visualization/installMatplot.sh   # crea visualization/.env con las dependencias
make visualizer   # anima data/output.txt y la guarda en visualization/animation
make graphA       # partículas egresadas en el tiempo, una curva por corrida
make graphB       # tiempo promedio y desvío entre corridas para cada partícula egresada
make graphCD      # caudal según el ancho de la puerta
```

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `simulation/ar/edu/itba` | Generador del sistema, simulación CPM y experimentos |
| `simulation/ar/edu/itba/models` | Paredes, partículas y vectores |
| `visualization` | Animación y gráficos en matplotlib |

## Licencia

[MIT](LICENSE)
