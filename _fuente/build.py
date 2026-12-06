"""Genera index.html a partir de src.html y de los planes en datos.

Uso: python3 build.py
Planes: plan_media_maraton.json (Plan Gon) y plan_juanita.json (Plan Juanita, se genera con build_juanita.py).
Al publicar una versión nueva, sube APP_VERSION (src.html) y VERSION (sw.js).
"""
import json
from pathlib import Path

here = Path(__file__).parent
def load(name): return json.dumps(json.loads((here / name).read_text(encoding="utf-8")), ensure_ascii=False, separators=(",", ":"))
src = (here / "src.html").read_text(encoding="utf-8")
assert "/*PLAN_JSON*/" in src and "/*PLAN_JUANITA_JSON*/" in src
out = src.replace("/*PLAN_JSON*/", load("plan_media_maraton.json")).replace("/*PLAN_JUANITA_JSON*/", load("plan_juanita.json"))
(here / "index.html").write_text(out, encoding="utf-8")
print("index.html generado:", len(out) // 1024, "KB")
