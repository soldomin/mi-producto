"""Conteo del análisis de feedback sobre apps de salud de mascotas.

Corpus: docs/product/evidence/data/2026-12-17-1008-reviews-apps-salud-mascotas.md
Cada entrada: (id, fuente, fecha, partes, tipo). Partes vacías = fuera de alcance.
Una entrada con dos partes cuenta en los dos temas.
"""
from collections import Counter, defaultdict

E = [
    ("R01", "S1", "2021-10-12", ["navegación", "historial"], "usability"),
    ("R02", "S1", "2023-10-10", ["estabilidad", "soporte"], "bug"),
    ("R03", "S1", "2023-10-10", ["estabilidad", "precio"], "bug"),
    ("R04", "S1", "2026-02-01", ["historial"], "bug"),
    ("R05", "S1", "2020-08-04", ["recordatorios"], "praise"),
    ("R06", "S1", "2023-10-26", ["estabilidad", "historial"], "bug"),
    ("R07", "S1", "2022-08-18", ["historial"], "praise"),
    ("R08", "S1", "2021-05-18", ["estabilidad", "soporte"], "bug"),
    ("R09", "S1", "2019-08-24", ["recordatorios"], "request"),
    ("R10", "S1", "2023-11-15", ["estabilidad", "precio"], "bug"),
    ("R11", "S2", "2020-01-13", ["recordatorios", "carga"], "complaint"),
    ("R12", "S2", "2018-12-23", [], "request"),
    ("R13", "S2", "2018-06-21", ["historial"], "praise"),
    ("R14", "S2", "2019-12-19", ["recordatorios"], "bug"),
    ("R15", "S2", "2021-10-02", ["estabilidad", "recordatorios"], "bug"),
    ("R16", "S2", "2023-06-30", ["estabilidad"], "bug"),
    ("R17", "S2", "2021-09-21", ["precio", "soporte"], "complaint"),
    ("R18", "S2", "2019-06-04", ["recordatorios", "carga"], "request"),
    ("R19", "S2", "2021-08-05", ["precio", "carga"], "usability"),
    ("R20", "S2", "2019-04-09", ["carga"], "usability"),
    ("R21", "S3", "2026-09-25", ["navegación"], "bug"),
    ("R22", "S3", "2026-11-08", [], "request"),
    ("R23", "S3", "2026-10-10", ["recordatorios"], "bug"),
    ("R24", "S3", "2026-10-02", ["varias-mascotas"], "praise"),
    ("R25", "S3", "2026-07-16", ["historial", "recordatorios"], "praise"),
    ("R26", "S3", "2026-09-06", [], "praise"),
    ("R27", "S3", "2026-11-21", [], "praise"),
    ("R28", "S3", "2023-06-22", [], "praise"),
    ("R29", "S3", "2024-09-08", ["estabilidad", "precio"], "complaint"),
    ("R30", "S3", "2025-01-20", ["recordatorios"], "request"),
    ("R31", "S3", "2024-04-19", ["navegación"], "usability"),
    ("R32", "S3", "2025-05-22", ["varias-mascotas"], "praise"),
    ("R33", "S3", "2025-05-25", [], "request"),
    ("R34", "S3", "2026-06-29", ["varias-mascotas"], "praise"),
    ("R35", "S3", "2024-04-06", ["recordatorios"], "praise"),
    ("R36", "S3", "2026-02-14", ["carga", "recordatorios"], "usability"),
    ("R37", "S3", "2025-04-18", ["recordatorios"], "praise"),
    ("R38", "S3", "2024-10-20", ["carga", "precio"], "usability"),
    ("R39", "S3", "2024-09-28", [], "praise"),
    ("R40", "S3", "2024-05-06", [], "praise"),
]

# Temas: los recordatorios se separan en fallas (cualquier tipo salvo praise) y elogios.
def temas(e):
    _, _, _, partes, tipo = e
    out = []
    for p in partes:
        if p == "recordatorios":
            out.append("recordatorios-fallan" if tipo != "praise" else "recordatorios-valorados")
        else:
            out.append(p)
    return out

assert len(E) == 40
fuera = [e[0] for e in E if not e[3]]
dentro = [e for e in E if e[3]]
n = len(dentro)
print(f"total {len(E)} · en alcance {n} · fuera {len(fuera)}: {', '.join(fuera)}")
print("por fuente (total):", dict(Counter(e[1] for e in E)))
print("por fuente (en alcance):", dict(Counter(e[1] for e in dentro)))
print("tipos (en alcance):", dict(Counter(e[4] for e in dentro)))

agg = defaultdict(list)
for e in dentro:
    for t in temas(e):
        agg[t].append(e)

print()
for t, es in sorted(agg.items(), key=lambda kv: -len(kv[1])):
    print(f"{t}: {len(es)} ({100*len(es)/n:.0f}%) · fuentes {dict(Counter(e[1] for e in es))}"
          f" · tipos {dict(Counter(e[4] for e in es))} · ids {' '.join(e[0] for e in es)}")
