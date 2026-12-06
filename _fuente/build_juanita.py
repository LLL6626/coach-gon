"""Plan Juanita (media maratón, una tirada larga por semana) -> plan_juanita.json

Uso: python3 build_juanita.py
Textos copiados del PDF «pLan media maratón zgz Juana». Sin ritmos en min/km: solo RPE.
"""
import json
from datetime import date, timedelta
from pathlib import Path

ZONES = {
    "suave": {"name": "Rodaje aeróbico fácil", "pace": None, "rpe": [3, 4],
              "feel": "Ritmo conversacional. Puede hablar en frases completas; respiración cómoda."},
    "largo": {"name": "Tirada larga aeróbica", "pace": None, "rpe": [4, 5],
              "feel": "Cómodo y constante; sin perseguir un ritmo. Esfuerzo moderado y controlado; debe terminar con sensación de poder continuar."},
    "controlado": {"name": "Tramo final controlado (solo cuando se indique)", "pace": None, "rpe": [5, 6],
                   "feel": "Algo más vivo, sin llegar a jadear. Puede hablar en frases cortas; nunca esprintar ni forzar."},
}


def km(v):
    return {"value": v, "unit": "km"}


def ses(title, text, dist, zone, rpe, note=None, typ="tirada"):
    blk = {"kind": "run", "dur": km(dist), "zone": zone, "pace": None, "rpe": rpe}
    if note:
        blk["note"] = note
    return {"day": 1, "type": typ, "subtype": typ, "title": title, "text": text, "blocks": [blk]}


# (texto literal del PDF, sesión)
W = [
    ses("Tirada cómoda", "8km cómodos RPE 3-4 Ritmo conversacional", 8, "suave", [3, 4], "Ritmo conversacional"),
    ses("Tirada cómoda", "10km cómodos RPE 4 Sin cambios de ritmo, regularidad", 10, "largo", [4, 4], "Sin cambios de ritmo, regularidad"),
    ses("Tirada algo más intensa", "10km algo más intensos RPE 5", 10, "largo", [5, 5]),
    ses("Rodaje suave (descarga)", "6-7km suaves RPE 3-4 Semana de descarga", [6, 7], "suave", [3, 4], "Semana de descarga"),
    ses("Tirada cómoda", "10km cómodos RPE 4-5 Ritmo estable", 10, "largo", [4, 5], "Ritmo estable"),
    ses("Tirada cómoda", "12km cómodos RPE 5-6 Si es necesario hacer pausas caminando", 12, "largo", [5, 6], "Si es necesario, hacer pausas caminando"),
    ses("Tirada larga", "12km RPE 5-6 Intentar sin pausas", 12, "largo", [5, 6], "Intentar sin pausas"),
    ses("Rodaje suave (descarga)", "7-8km suaves RPE 3-4 Semana de descarga, asimilación del trabajo.", [7, 8], "suave", [3, 4], "Semana de descarga, asimilación del trabajo"),
    ses("Tirada cómoda", "12km cómodos RPE 4-5", 12, "largo", [4, 5]),
    ses("Tirada cómoda", "14km cómodos RPE 6-7 Si es necesario hacer pausas caminando", 14, "largo", [6, 7], "Si es necesario, hacer pausas caminando"),
    ses("Tirada más larga", "15km RPE 7 Tirada más larga pre-carrera", 15, "largo", [7, 7], "Tirada más larga pre-carrera"),
    ses("Rodaje suave (descarga)", "7-8km suaves RPE 3-4 Semana de descarga, asimilación del trabajo.", [7, 8], "suave", [3, 4], "Semana de descarga, asimilación del trabajo"),
    ses("Rodaje muy cómodo", "8km muy cómodos RPE 3-4 Reducir carga y acabar con buenas sensaciones.", 8, "suave", [3, 4], "Reducir carga y acabar con buenas sensaciones"),
    ses("Media Maratón de Zaragoza", "Semana de la carrera. Salida conservadora, ritmo estable y ajustar según sensaciones.", 21.1, "largo", [5, 7],
        "Salida conservadora, ritmo estable y ajustar según sensaciones", typ="carrera"),
]
TAGS = {4: "descarga", 8: "descarga", 12: "descarga", 13: "afinamiento", 14: "carrera"}
PHASES = [
    {"month": 1, "name": "Adaptación y base aeróbica", "weeks": [1, 4]},
    {"month": 2, "name": "Desarrollo aeróbico", "weeks": [5, 8]},
    {"month": 3, "name": "Resistencia específica", "weeks": [9, 12]},
    {"month": 4, "name": "Afinamiento", "weeks": [13, 14]},
]
start = date(2026, 12, 7)
weeks = []
for n, s in enumerate(W, 1):
    ws = start + timedelta(weeks=n - 1)
    weeks.append({"n": n, "month": next(p["month"] for p in PHASES if p["weeks"][0] <= n <= p["weeks"][1]),
                  "start": ws.isoformat(), "end": (ws + timedelta(days=6)).isoformat(),
                  "tag": TAGS.get(n), "plans": {"1d": [s]}})
assert weeks[-1]["end"] == "2027-03-14"

plan = {
    "meta": {
        "id": "juanita", "name": "Plan Juanita", "title": "Plan Media Maratón ZGZ — Juanita",
        "summary": "14 semanas desde el 7 de diciembre · una tirada larga por semana, además de tus series con el grupo · por sensaciones (RPE)",
        "objective": "Terminar la carrera, sin morir, al mejor ritmo posible.",
        "race": {"name": "Media Maratón de Zaragoza", "date": "2027-03-14", "distance_km": 21.1},
        "start": start.isoformat(), "weeks": 14, "default_plan": "1d", "day_label": "Extra",
        "notes": [
            "Como ya haces 2 días a la semana de series o intervalos, lo que te falta de entrenar son las tiradas largas. Este plan marca, semana a semana, el día extra de entrenamiento, a parte de los que haces con tu grupo. Apunta las series con el grupo en «+ Actividad → Correr».",
            "Importante: las distancias y sensaciones son orientativas. Si la fatiga de los entrenamientos del martes/jueves se acumula, priorizar la recuperación y reducir la tirada del día extra un 20–30 %. Si se ha acumulado una fatiga excesiva, sustituirla por carrera-caminata suave. No compensar sesiones perdidas.",
        ],
    },
    "zones": ZONES,
    "rpe_scale": [
        {"range": [3, 4], "label": "Fácil"}, {"range": [5, 6], "label": "Moderado"},
        {"range": [7, 7], "label": "Exigente"}, {"range": [8, 8], "label": "Muy exigente pero controlado"},
        {"range": [9, 10], "label": "Evitar esfuerzos máximos"},
    ],
    "phases": PHASES,
    "weeks": weeks,
}
out = Path(__file__).parent / "plan_juanita.json"
out.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(weeks), "semanas")
