import argparse, json, sys
from .core import analyze, chart_svg, demo_params
from .server import serve

TITLES = {"en": "ARA 1074 — Road Lab (demo, 2026-12-17)",
          "pt": "ARA 1074 — Laboratório de Estradas (demo, 2026-12-17)",
          "es": "ARA 1074 — Laboratorio de Carreteras (demo, 2026-12-17)"}
LABELS = {
    "en": ("year", "condition", "cumulative $M", "travel min", "final", "total $M", "rehabs", "grade"),
    "pt": ("ano", "condição", "acumulado $M", "viagem min", "final", "total $M", "recapeamentos", "nota"),
    "es": ("año", "estado", "acumulado $M", "viaje min", "final", "total $M", "rehabilitaciones", "nota"),
}

def show(result, lang="en"):
    lab = LABELS.get(lang, LABELS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    p = result["params"]
    print(f"{p['length_km']:.0f} km · {p['traffic_vehicles_day']:.0f} veh/day · "
          f"${p['maintenance_per_km_year']:.0f}/km/year · {p['speed_limit_kmh']:.0f} km/h · "
          f"{p['years']} years")
    for row in result["series"]:
        mark = " *rehab*" if row["rehab"] else ""
        print(f"{lab[0]} {row['year']:>2}  {lab[1]} {row['condition']:>5.1f}  "
              f"{lab[2]} {row['cumulative_cost']/1e6:>7.1f}  {lab[3]} {row['travel_minutes']:>6.1f}{mark}")
    s = result["summary"]
    print(f"{lab[4]} {s['final_condition']} · {lab[5]} {s['total_cost']/1e6:.1f} · "
          f"{lab[6]} {s['rehabs']} · {lab[7]} {s['grade']}")
    for c in result["comparison"]:
        print(f"- {c['name']:<18} {lab[1]} {c['final_condition']:>5.1f}  "
              f"{lab[5]} {c['total_cost']/1e6:>7.1f}  {lab[3]} {c['final_travel_minutes']:>6.1f}  {lab[7]} {c['grade']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1074 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1074")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "simulate", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_params()), a.lang); return 0
    if a.cmd == "simulate":
        if not a.arg:
            print("usage: ara1074 simulate exemplo/cenario.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data.get("scenario", data)), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
