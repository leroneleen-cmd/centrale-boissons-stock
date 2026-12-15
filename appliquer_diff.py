"""Étape 3 — applique les différences relevées dans Chrome au relevé, reconstruit stock.json et liste les produits du site qui changent.
Usage : python3 appliquer_diff.py diff.json AAAA-MM-JJ
diff.json = sortie de resultat_bistrocash.js : {"nS":..,"nA":..,"err":[..],"entresS":[..],"sortisS":[..],"A":[..]}"""
import json, sys, subprocess, pathlib
ICI = pathlib.Path(__file__).resolve().parent
d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); date = sys.argv[2]
if any(d.get("err") or []): sys.exit(f"ARRÊT : erreur pendant le relevé Bistrocash : {d['err']}")
if d["nS"] < 500: sys.exit(f"ARRÊT : seulement {d['nS']} articles en stock relevés (habituellement ~1 100) — session Bistrocash sans doute expirée. Rien publié.")
r = json.loads((ICI / "releve.json").read_text(encoding="utf-8"))
c = {k: v for k, v in r["codes"].items() if v == "S" and k not in set(d["sortisS"])}
for x in d["entresS"]: c[x] = "S"
for x in d["A"]: c.setdefault(x, "A")
if abs(len([v for v in c.values() if v == "S"]) - d["nS"]) > 2: sys.exit("ARRÊT : le relevé reconstruit ne correspond pas au nombre relevé.")
avant = json.loads((ICI / "stock.json").read_text(encoding="utf-8"))["p"]
r["codes"] = dict(sorted(c.items(), key=lambda kv: int(kv[0]))); r["date"] = date
(ICI / "releve.json").write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
print(subprocess.check_output([sys.executable, str(ICI / "construire_stock.py")], text=True).strip())
apres = json.loads((ICI / "stock.json").read_text(encoding="utf-8"))["p"]
lab = {"S": "en stock", "A": "sur commande 7 j", "C": "sur commande 3-5 j"}
ch = [f"{k} : {lab.get(avant.get(k))} -> {lab.get(apres.get(k))}" for k in sorted(apres) if avant.get(k) != apres.get(k)]
print(f"{len(d['entresS'])} articles Bistrocash entrés en stock, {len(d['sortisS'])} sortis ; produits du site modifiés : {len(ch)}")
print("\n".join(ch))
