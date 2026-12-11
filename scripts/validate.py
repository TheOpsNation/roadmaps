"""Valida os metadados. Só biblioteca padrão. --links também testa as URLs e grava verified_at."""
import datetime, json, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABS = ROOT.parent / "labs" / "exercises"
AREAS = "linux redes git programacao cloud iac containers ci-cd gitops observabilidade seguranca finops ia plataforma".split()
errors = []

def load(p):
    return json.loads(p.read_text(encoding="utf-8"))

def unique(items, what):
    ids = [i["id"] for i in items]
    errors.extend(f"{what}: id repetido {i}" for i in set(ids) if ids.count(i) > 1)
    errors.extend(f"{what} {i['id']}: area invalida" for i in items if i.get("area") not in AREAS)
    return set(ids)

res_file = ROOT / "resources" / "resources.json"
data = load(res_file)
resources = unique(data["resources"], "recurso")
exercises = unique([load(p) for p in LABS.glob("*/exercise.json")], "exercicio") if LABS.exists() else None

for path in ROOT.glob("tracks/*/track.json"):
    steps = load(path)["steps"]
    unique(steps, "etapa")
    seen = set()
    for s in steps:
        errors.extend(f"{s['id']}: pre-requisito fora de ordem {r}" for r in s["requires"] if r not in seen)
        errors.extend(f"{s['id']}: recurso inexistente {r}" for r in s["resources"] if r not in resources)
        if exercises is not None:
            errors.extend(f"{s['id']}: exercicio inexistente {e}" for e in s["exercises"] if e not in exercises)
        if s["demand"] is not None:
            errors.append(f"{s['id']}: demand preenchido antes do Radar #001")
        seen.add(s["id"])

if "--links" in sys.argv:
    for r in data["resources"]:
        try:
            req = urllib.request.Request(r["url"], headers={"User-Agent": "link-check"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                r["verified_at"] = datetime.date.today().isoformat()
                if resp.url.rstrip("/") != r["url"].rstrip("/"):
                    print(f"redireciona {r['id']} -> {resp.url}")
        except Exception as e:
            errors.append(f"link {r['id']}: {e}")
    res_file.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
else:
    errors.extend(f"{r['id']}: sem verified_at" for r in data["resources"] if "verified_at" not in r)

print("\n".join(errors) or "OK")
sys.exit(1 if errors else 0)
