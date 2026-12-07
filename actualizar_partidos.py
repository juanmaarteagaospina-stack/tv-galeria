"""Guarda en partidos.json los próximos partidos y últimos resultados de tus equipos.
Usa TheSportsDB (gratis, sin cuenta). Va despacio para no saturar el servicio."""
import json, time, urllib.request, pathlib

EQUIPOS = {"137609": "Deportes Tolima", "133739": "Barcelona", "135171": "River Plate",
           "133604": "Arsenal", "134777": "Newcastle"}
BASE = "https://www.thesportsdb.com/api/v1/json/123/"
UA = {"User-Agent": "TV-gallery-personal/1.0"}


def get(path):
    for intento in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(BASE + path, headers=UA), timeout=20))
        except Exception:
            time.sleep(20 * (intento + 1))
    return {}


proximos, ultimos = [], []
for eid in EQUIPOS:
    proximos += (get(f"eventsnext.php?id={eid}").get("events") or [])[:2]
    time.sleep(5)
    ultimos += (get(f"eventslast.php?id={eid}").get("results") or [])[:1]
    time.sleep(5)

ultimos.sort(key=lambda e: e.get("dateEvent") or "", reverse=True)
out = pathlib.Path(__file__).with_name("partidos.json")
out.write_text(json.dumps({"actualizado": time.strftime("%Y-%m-%d %H:%M"), "proximos": proximos,
                           "ultimos": ultimos}, ensure_ascii=False, indent=1))
print(f"{len(proximos)} próximos, {len(ultimos)} resultados -> {out}")
