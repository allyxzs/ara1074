import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from lab_estradas.core import (analyze, chart_svg, demo_params, effective_speed_kmh,
                               simulate, travel_minutes, validate)
from lab_estradas.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestRoadLab(unittest.TestCase):
    def test_demo(self):
        r = analyze(demo_params())
        self.assertEqual(r["agent"], "ara1074")
        self.assertEqual(len(r["series"]), 16)
        self.assertEqual(r["series"][0]["condition"], 78.0)
        self.assertEqual(r["summary"]["final_condition"], 69.0)
        self.assertEqual(r["summary"]["total_cost"], 81000000.0)
        self.assertEqual(r["summary"]["grade"], "B")
    def test_comparison_story(self):
        comp = {c["name"]: c for c in analyze(demo_params())["comparison"]}
        self.assertGreater(comp["more_maintenance"]["final_condition"],
                           comp["base"]["final_condition"])
        self.assertLess(comp["low_maintenance"]["final_condition"],
                        comp["base"]["final_condition"])
        self.assertEqual(comp["high_traffic"]["rehabs"], 1)
        self.assertGreater(comp["high_traffic"]["total_cost"], comp["base"]["total_cost"])
        self.assertEqual(comp["base"]["delta_condition"], 0.0)
    def test_monotonic_effects(self):
        low = simulate({"maintenance_per_km_year": 10000})["summary"]
        high = simulate({"maintenance_per_km_year": 90000})["summary"]
        self.assertGreater(high["final_condition"], low["final_condition"])
        calm = simulate({"traffic_vehicles_day": 3000})["summary"]
        busy = simulate({"traffic_vehicles_day": 40000})["summary"]
        self.assertGreater(calm["final_condition"], busy["final_condition"])
        self.assertGreater(busy["final_travel_minutes"], calm["final_travel_minutes"])
    def test_rehab_triggers_and_costs(self):
        r = simulate({"maintenance_per_km_year": 5000, "years": 20})
        self.assertGreaterEqual(r["summary"]["rehabs"], 1)
        rehab_years = [row for row in r["series"] if row["rehab"]]
        self.assertTrue(all(row["condition"] == 84.0 for row in rehab_years))
        self.assertGreater(rehab_years[0]["annual_cost"], 280000 * 120)
    def test_travel_time_follows_condition(self):
        p = validate(demo_params())
        self.assertLess(travel_minutes(p, 95), travel_minutes(p, 40))
        self.assertLessEqual(effective_speed_kmh(p, 100), p["speed_limit_kmh"])
        congested = validate(dict(demo_params(), traffic_vehicles_day=80000))
        self.assertLess(effective_speed_kmh(congested, 90), effective_speed_kmh(p, 90))
    def test_deterministic_and_bounds(self):
        self.assertEqual(simulate(demo_params()), simulate(demo_params()))
        r = simulate({"initial_condition": 100, "maintenance_per_km_year": 500000, "years": 40})
        self.assertTrue(all(0 <= row["condition"] <= 100 for row in r["series"]))
    def test_validation_errors(self):
        for bad in ({"years": 0}, {"years": 99}, {"traffic_vehicles_day": -1},
                    {"initial_condition": 101}, {"speed_limit_kmh": "fast"},
                    {"unknown_field": 1}, "not-a-dict"):
            with self.assertRaises(ValueError, msg=str(bad)):
                simulate(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("More maintenance", chart_svg())
        self.assertIn("#2dd4bf", chart_svg())
    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1074-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'type="range"', "#2dd4bf"]:
            self.assertIn(needle, PAGE)
        keys = ["title", "subtitle", "sliders", "traffic", "maintenance", "speed",
                "length", "initial", "years", "perDay", "perKmYear", "points",
                "yearsUnit", "sliderHint", "results", "finalCondition", "totalCost",
                "travelTime", "rehabs", "minCondition", "grade", "curves",
                "threshold", "compare", "scenario", "base", "more_maintenance",
                "low_maintenance", "high_traffic", "try", "tryhint", "simulate",
                "ok", "err", "limits"]
        for key in keys:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z_])' + key + r':"', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg", "10740"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/cenario.json"), encoding="utf-8") as fh:
            r = analyze(json.load(fh))
        self.assertEqual(r["summary"]["final_condition"], 69.0)

if __name__ == "__main__":
    unittest.main()
