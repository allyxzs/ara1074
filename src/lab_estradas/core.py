"""Core of ARA 1074 Road Lab: deterministic year-by-year road scenarios.

Simplified educational model: pavement condition (0-100) wears with traffic,
speed and age, is restored by maintenance spending, and triggers an expensive
rehabilitation when it falls below a threshold. Travel time follows the
effective speed allowed by condition and congestion. Not road engineering.
"""
import math

DEFAULTS = {
    "length_km": 120.0,
    "traffic_vehicles_day": 12000.0,
    "maintenance_per_km_year": 45000.0,
    "speed_limit_kmh": 90.0,
    "initial_condition": 78.0,
    "years": 15,
    "heavy_share_pct": 18.0,
}
RANGES = {
    "length_km": (1, 1000),
    "traffic_vehicles_day": (0, 200000),
    "maintenance_per_km_year": (0, 500000),
    "speed_limit_kmh": (20, 160),
    "initial_condition": (0, 100),
    "years": (1, 40),
    "heavy_share_pct": (0, 80),
}
REHAB_THRESHOLD = 35.0
REHAB_COST_PER_KM = 280000.0
REHAB_TARGET = 84.0


def validate(params):
    if not isinstance(params, dict):
        raise ValueError("scenario must be an object")
    unknown = set(params) - set(DEFAULTS) - {"name"}
    if unknown:
        raise ValueError(f"unknown fields: {sorted(unknown)}")
    p = dict(DEFAULTS)
    p.update({k: v for k, v in params.items() if k in DEFAULTS})
    for key, (lo, hi) in RANGES.items():
        try:
            value = float(p[key])
        except (TypeError, ValueError):
            raise ValueError(f"{key} must be a number")
        if not lo <= value <= hi:
            raise ValueError(f"{key} out of range [{lo}, {hi}]: {value}")
        p[key] = int(value) if key == "years" else value
    return p


def _wear(p, condition):
    traffic_factor = (p["traffic_vehicles_day"] / 10000.0) * (0.7 + p["heavy_share_pct"] / 30.0)
    speed_factor = max(0.0, (p["speed_limit_kmh"] - 60.0) / 60.0) * 0.9
    wear = 1.1 + 1.5 * traffic_factor + speed_factor
    if condition < 45:  # poor pavement deteriorates faster (feedback loop)
        wear *= 1.35
    return wear


def _restore(p):
    need = 22000.0 + p["traffic_vehicles_day"] * 2.4  # $/km/year to hold condition
    return 5.6 * (1.0 - math.exp(-p["maintenance_per_km_year"] / need))


def effective_speed_kmh(p, condition):
    condition_factor = 0.52 + 0.48 * (condition / 100.0)
    congestion = 1.0 / (1.0 + max(0.0, p["traffic_vehicles_day"] - 20000.0) / 45000.0)
    return round(p["speed_limit_kmh"] * condition_factor * congestion, 2)


def travel_minutes(p, condition):
    return round(p["length_km"] / effective_speed_kmh(p, condition) * 60.0, 1)


def grade(final_condition, min_condition):
    score = 0.65 * final_condition + 0.35 * min_condition
    for letter, cut in (("A", 80), ("B", 65), ("C", 50), ("D", 38)):
        if score >= cut:
            return letter
    return "E"


def simulate(params):
    """Project one scenario year by year. Returns series + summary."""
    p = validate(params)
    condition = p["initial_condition"]
    cumulative = 0.0
    rehabs = 0
    series = [{
        "year": 0, "condition": round(condition, 1),
        "annual_cost": 0.0, "cumulative_cost": 0.0,
        "effective_speed_kmh": effective_speed_kmh(p, condition),
        "travel_minutes": travel_minutes(p, condition), "rehab": False,
    }]
    for year in range(1, p["years"] + 1):
        condition = max(0.0, min(100.0, condition - _wear(p, condition) + _restore(p)))
        cost = p["maintenance_per_km_year"] * p["length_km"]
        rehab = False
        if condition < REHAB_THRESHOLD:
            rehab = True
            rehabs += 1
            cost += REHAB_COST_PER_KM * p["length_km"]
            condition = REHAB_TARGET
        cumulative += cost
        series.append({
            "year": year, "condition": round(condition, 1),
            "annual_cost": round(cost, 2), "cumulative_cost": round(cumulative, 2),
            "effective_speed_kmh": effective_speed_kmh(p, condition),
            "travel_minutes": travel_minutes(p, condition), "rehab": rehab,
        })
    conditions = [row["condition"] for row in series]
    summary = {
        "final_condition": conditions[-1],
        "min_condition": min(conditions),
        "avg_condition": round(sum(conditions) / len(conditions), 1),
        "total_cost": round(cumulative, 2),
        "cost_per_km": round(cumulative / p["length_km"], 2),
        "rehabs": rehabs,
        "initial_travel_minutes": series[0]["travel_minutes"],
        "final_travel_minutes": series[-1]["travel_minutes"],
        "avg_travel_minutes": round(sum(r["travel_minutes"] for r in series) / len(series), 1),
        "grade": grade(conditions[-1], min(conditions)),
    }
    return {"params": p, "series": series, "summary": summary}


def variants(params):
    """Named comparison scenarios derived from a base scenario."""
    p = validate(params)
    more = dict(p, maintenance_per_km_year=min(500000.0, p["maintenance_per_km_year"] * 1.8))
    low = dict(p, maintenance_per_km_year=p["maintenance_per_km_year"] * 0.35)
    busy = dict(p, traffic_vehicles_day=min(200000.0, p["traffic_vehicles_day"] * 1.7))
    return [("base", p), ("more_maintenance", more),
            ("low_maintenance", low), ("high_traffic", busy)]


def analyze(params):
    """Simulate the base scenario plus comparison variants with deltas."""
    base = simulate(params)
    comparison = []
    for name, variant in variants(params):
        result = base if name == "base" else simulate(variant)
        s = result["summary"]
        comparison.append({
            "name": name,
            "final_condition": s["final_condition"],
            "total_cost": s["total_cost"],
            "final_travel_minutes": s["final_travel_minutes"],
            "rehabs": s["rehabs"], "grade": s["grade"],
            "delta_condition": round(s["final_condition"] - base["summary"]["final_condition"], 1),
            "delta_cost": round(s["total_cost"] - base["summary"]["total_cost"], 2),
            "series": result["series"],
        })
    return {"agent": "ara1074", "date": "2026-12-17",
            "params": base["params"], "series": base["series"],
            "summary": base["summary"], "comparison": comparison}


def demo_params():
    return dict(DEFAULTS)


def chart_svg(params=None):
    """Deterministic chart: condition curves for base / more / low maintenance."""
    result = analyze(params or demo_params())
    picked = [c for c in result["comparison"]
              if c["name"] in ("base", "more_maintenance", "low_maintenance")]
    colors = {"base": "#2dd4bf", "more_maintenance": "#a3e635", "low_maintenance": "#fb7185"}
    labels = {"base": "Base", "more_maintenance": "More maintenance",
              "low_maintenance": "Low maintenance"}
    years = result["params"]["years"]
    def xy(year, condition):
        return 80 + year / years * 720, 400 - condition / 100.0 * 300
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 470" role="img" '
           'aria-label="Pavement condition by year">',
           '<rect width="880" height="470" fill="#04141a"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" '
           'fill="#ecfeff">ARA 1074 — Pavement condition over years</text>']
    for cond in (0, 25, 50, 75, 100):
        _, y = xy(0, cond)
        out.append(f'<line x1="80" y1="{y:.1f}" x2="800" y2="{y:.1f}" stroke="#ffffff" stroke-opacity="0.12"/>')
        out.append(f'<text x="38" y="{y + 5:.1f}" font-family="monospace" font-size="13" fill="#99f6e4">{cond}</text>')
    _, y = xy(0, REHAB_THRESHOLD)
    out.append(f'<line x1="80" y1="{y:.1f}" x2="800" y2="{y:.1f}" stroke="#fb7185" stroke-dasharray="7 6"/>')
    out.append(f'<text x="806" y="{y + 5:.1f}" font-family="monospace" font-size="12" fill="#fda4af">rehab</text>')
    for entry in picked:
        pts = " ".join(f"{xy(r['year'], r['condition'])[0]:.1f},{xy(r['year'], r['condition'])[1]:.1f}"
                       for r in entry["series"])
        out.append(f'<polyline points="{pts}" fill="none" stroke="{colors[entry["name"]]}" '
                   'stroke-width="4" stroke-linejoin="round"/>')
        for row in entry["series"]:
            if row["rehab"]:
                x, yy = xy(row["year"], row["condition"])
                out.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="7" fill="none" '
                           f'stroke="{colors[entry["name"]]}" stroke-width="3"/>')
    for i, entry in enumerate(picked):
        x = 80 + i * 250
        out.append(f'<line x1="{x}" y1="436" x2="{x + 34}" y2="436" stroke="{colors[entry["name"]]}" stroke-width="5"/>')
        out.append(f'<text x="{x + 42}" y="441" font-family="monospace" font-size="14" fill="#ccfbf1">'
                   f'{labels[entry["name"]]} · {entry["final_condition"]:.0f}</text>')
    out.append(f'<text x="80" y="424" font-family="monospace" font-size="13" fill="#99f6e4">year 0</text>')
    out.append(f'<text x="742" y="424" font-family="monospace" font-size="13" fill="#99f6e4">year {years}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
