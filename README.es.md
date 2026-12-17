<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1074" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1074" width="120"></p>

# ARA 1074 — Laboratorio de Carreteras

**Arrastra los controles, proyecta la carretera: estado del pavimento, costo y tiempo de viaje año a año — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1074/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1074 simula escenarios y experimentos de carreteras: dados el flujo de tráfico, la inversión en mantenimiento, la velocidad límite, la longitud de la carretera, el estado inicial del pavimento y un horizonte en años, proyecta — año a año — el estado del pavimento (0–100), el costo anual y acumulado, la velocidad efectiva y el tiempo de viaje. El pavimento se desgasta con el tráfico, los vehículos pesados, la velocidad y la edad (más rápido cuando ya está mal), el gasto en mantenimiento lo restaura con rendimientos decrecientes y, cuando el estado se desploma por debajo de 35, se dispara una rehabilitación costosa que queda contabilizada.

- Interfaz protagonista de controles: flujo, mantenimiento y velocidad como controles grandes en vivo (más longitud, estado inicial y horizonte), volviendo a simular con cada movimiento
- Comparación de escenarios incorporada: base vs. más mantenimiento (+80%), poco mantenimiento (−65%) y tráfico alto (+70%), con curvas de estado, tarjetas de indicadores y tabla
- Gráfico de estado generado por el propio código, con los años de rehabilitación marcados con anillos
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con datos ficticios fijos

## Interfaz

![ARA 1074](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1074 demo
./bin/ara1074 simulate exemplo/cenario.json
./bin/ara1074 grafico assets/grafico.svg
./bin/ara1074 serve   # http://127.0.0.1:10740
make check
```

La CLI también acepta `--lang en|pt|es` (inglés por defecto) y `--version`.

## Demo determinista

Fecha de referencia 2026-12-17, escenario ficticio fijo: 120 km, 12.000 vehículos/día, $45.000/km/año de mantenimiento, límite de 90 km/h, estado inicial 78, 15 años.

```text
ARA 1074 — Laboratorio de Carreteras (demo, 2026-12-17)
120 km · 12000 veh/day · $45000/km/year · 90 km/h · 15 years
año  0  estado  78.0  acumulado $M     0.0  viaje min   89.4
año 15  estado  69.0  acumulado $M    81.0  viaje min   94.0
final 69.0 · total $M 81.0 · rehabilitaciones 0 · nota B
- base               estado  69.0  total $M    81.0  viaje min   94.0  nota B
- more_maintenance   estado  86.6  total $M   145.8  viaje min   85.5  nota A
- low_maintenance    estado  40.7  total $M    28.4  viaje min  111.9  nota D
- high_traffic       estado  81.1  total $M   114.6  viaje min   88.8  nota B
```

Observa la historia que cuenta el modelo: el tráfico alto fuerza una rehabilitación, así que su costo total supera al del escenario base incluso con el mismo presupuesto de mantenimiento.

## Ejemplo de entrada

Consulta [`exemplo/cenario.json`](exemplo/cenario.json) — datos ficticios fijos, totalmente sin conexión. Campos: `length_km`, `traffic_vehicles_day`, `maintenance_per_km_year`, `speed_limit_kmh`, `initial_condition`, `years`, `heavy_share_pct`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1074","porta":10740}` |
| GET | `/api/demo` | simulación demo determinista + comparación |
| POST | `/api/simulate` | simula un objeto de escenario (campos como en el ejemplo) |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

Las pruebas cubren el modelo (efectos monótonos, disparo de rehabilitación, tiempo de viaje, validación), el determinismo del gráfico y la interfaz trilingüe (claves EN/PT/ES equivalentes, selector, preferencia guardada, READMEs enlazados).

## Privacidad

Funciona solo en `127.0.0.1:10740`, sin conexión, sin telemetría, sin CDN y sin nube. Tus escenarios nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este es un **modelo educativo simplificado, con coeficientes inventados**: desgaste, restauración, congestión y costos de rehabilitación son ilustrativos, no calibrados para ninguna carretera real. **No es diseño de ingeniería vial** y no sustituye estudios de pavimento, conteos de tráfico, organismos viales oficiales ni ingenieros profesionales.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
