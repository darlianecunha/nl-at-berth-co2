#!/usr/bin/env python3
"""Gera index.html (arquivo unico, sem dependencias) com os resultados do CSV da Emissieregistratie.
Uso: python3 build_index.py"""
import csv, json, os, collections
B = os.path.dirname(os.path.abspath(__file__))
CSV = "emissieregistratie_at_berth_co2_2019_2024.csv"
YEARS = list(range(2019, 2025))
TOTAL, NCP, NAT = "Total at berth (stilliggend)", "NCP incl. anchored (sea)", "Netherlands (national)"
area = collections.defaultdict(lambda: collections.defaultdict(float))      # area -> ano -> kt
typ = collections.defaultdict(lambda: collections.defaultdict(float))       # tipo (nacional) -> ano -> kt
cross = collections.defaultdict(lambda: collections.defaultdict(float))     # area -> tipo -> kt (2024)
muni = collections.defaultdict(set)
for r in csv.DictReader(open(os.path.join(B, CSV))):
    a, t, y, v = r["port_area"], r["ship_type"], int(r["year"]), float(r["co2_t"]) / 1000
    if t == NCP: continue
    if a == NAT:
        if t == TOTAL: area[a][y] += v
        else: typ[t][y] += v
        continue
    muni[a].add(r["municipality"])
    if t == TOTAL: area[a][y] += v
    elif y == 2024: cross[a][t] += v
nat = area.pop(NAT)
areas = sorted(area, key=lambda a: -area[a][2024]); areas = [a for a in areas if area[a][2024] >= 1]
types = sorted(typ, key=lambda t: -typ[t][2024])
pct = lambda a, b: round((a / b - 1) * 100) if b else None
data = {
 "years": YEARS, "nat": [round(nat[y], 1) for y in YEARS],
 "areas": [{"name": a, "muni": sorted(muni[a]), "kt": [round(area[a][y], 1) for y in YEARS],
            "share": round(area[a][2024] / nat[2024] * 100, 1), "chg": pct(area[a][2024], area[a][2019])} for a in areas],
 "rest": round(nat[2024] - sum(area[a][2024] for a in areas), 1),
 "types": [{"name": t, "kt": [round(typ[t][y], 1) for y in YEARS], "share": round(typ[t][2024] / nat[2024] * 100, 1),
            "chg": pct(typ[t][2024], typ[t][2019])} for t in types],
 "cross": {a: {t: round(cross[a].get(t, 0), 1) for t in types} for a in areas},
}
chk = round(sum(t["kt"][-1] for t in data["types"]), 1)
assert abs(chk - data["nat"][-1]) < 0.5, (chk, data["nat"][-1])
html = open(os.path.join(B, "template.html"), encoding="utf-8").read().replace("/*__DATA__*/", "const DATA = " + json.dumps(data, ensure_ascii=False) + ";")
open(os.path.join(B, "index.html"), "w", encoding="utf-8").write(html)
print("ok", data["nat"], "areas", len(areas), "rest 2024", data["rest"])
