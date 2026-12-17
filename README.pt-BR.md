<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1074" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1074" width="120"></p>

# ARA 1074 — Laboratório de Estradas

**Arraste os sliders, projete a estrada: condição do pavimento, custo e tempo de viagem ano a ano — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1074/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1074 simula cenários e experimentos de estradas: dados fluxo de tráfego, investimento em manutenção, velocidade limite, extensão da estrada, condição inicial do pavimento e horizonte em anos, ele projeta — ano a ano — a condição do pavimento (0–100), o custo anual e acumulado, a velocidade efetiva e o tempo de viagem. O pavimento desgasta com tráfego, veículos pesados, velocidade e idade (mais rápido quando já está ruim), o gasto em manutenção restaura com retornos decrescentes e, quando a condição desaba abaixo de 35, um recapeamento caro é disparado e contabilizado.

- Interface-herói de sliders: fluxo, manutenção e velocidade como sliders grandes ao vivo (mais extensão, condição inicial e horizonte), ressimulando a cada movimento
- Comparação de cenários embutida: base vs. mais manutenção (+80%), pouca manutenção (−65%) e tráfego alto (+70%), com curvas de condição, cartões de indicadores e tabela
- Gráfico de condição gerado pelo próprio código, com os anos de recapeamento circulados
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com dados fictícios fixos

## Interface

![ARA 1074](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1074 demo
./bin/ara1074 simulate exemplo/cenario.json
./bin/ara1074 grafico assets/grafico.svg
./bin/ara1074 serve   # http://127.0.0.1:10740
make check
```

A CLI também aceita `--lang en|pt|es` (inglês por padrão) e `--version`.

## Demo determinística

Data de referência 2026-12-17, cenário fictício fixo: 120 km, 12.000 veículos/dia, US$ 45.000/km/ano de manutenção, limite de 90 km/h, condição inicial 78, 15 anos.

```text
ARA 1074 — Laboratório de Estradas (demo, 2026-12-17)
120 km · 12000 veh/day · $45000/km/year · 90 km/h · 15 years
ano  0  condição  78.0  acumulado $M     0.0  viagem min   89.4
ano 15  condição  69.0  acumulado $M    81.0  viagem min   94.0
final 69.0 · total $M 81.0 · recapeamentos 0 · nota B
- base               condição  69.0  total $M    81.0  viagem min   94.0  nota B
- more_maintenance   condição  86.6  total $M   145.8  viagem min   85.5  nota A
- low_maintenance    condição  40.7  total $M    28.4  viagem min  111.9  nota D
- high_traffic       condição  81.1  total $M   114.6  viagem min   88.8  nota B
```

Repare na história que o modelo conta: o tráfego alto força um recapeamento, então o custo total dele passa o do cenário base mesmo com o mesmo orçamento de manutenção.

## Exemplo de entrada

Veja [`exemplo/cenario.json`](exemplo/cenario.json) — dados fictícios fixos, totalmente offline. Campos: `length_km`, `traffic_vehicles_day`, `maintenance_per_km_year`, `speed_limit_kmh`, `initial_condition`, `years`, `heavy_share_pct`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1074","porta":10740}` |
| GET | `/api/demo` | simulação demo determinística + comparação |
| POST | `/api/simulate` | simula um objeto de cenário (campos como no exemplo) |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

Os testes cobrem o modelo (efeitos monotônicos, disparo de recapeamento, tempo de viagem, validação), o determinismo do gráfico e a interface trilíngue (chaves EN/PT/ES equivalentes, seletor, preferência salva, READMEs linkados).

## Privacidade

Roda só em `127.0.0.1:10740`, offline, sem telemetria, sem CDN e sem nuvem. Seus cenários nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este é um **modelo educacional simplificado, com coeficientes inventados** — desgaste, restauração, congestionamento e custos de recapeamento são ilustrativos, não calibrados para nenhuma estrada real. **Não é projeto de engenharia rodoviária** e não substitui levantamento de pavimento, contagem de tráfego, órgãos rodoviários oficiais nem engenheiros profissionais.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
