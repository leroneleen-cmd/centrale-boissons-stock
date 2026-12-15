"""Construit stock.json pour centraleboissons.com à partir du relevé Bistrocash La Chapelle.
Entrée : releve.json = {"date": "...", "codes": {"<n° article Bistrocash>": "S" | "A" | "C"}}
  (le relevé ne liste que les produits en stock (S) et en cours d'appro (A) ; tout le reste est sur commande).
manuel.json = {"maj": ..., "p": {"<id produit>": "S" | "C"}} : produits dont Jérôme saisit la quantité dans l'admin du site
  (les quantités restent privées dans l'admin ; seul le statut est publié ici). Ce statut prime sur le relevé Bistrocash.
Sortie : stock.json lu par le site (/assets/stock.v1.js). La fonction admin du site (netlify/stock-core.mjs) applique la même règle."""
import json, sys, pathlib
ICI = pathlib.Path(__file__).resolve().parent
LIBELLES = {
    "S": "En stock — livré sous 24-48 h",
    "A": "Sur commande — 7 jours",
    "C": "Sur commande — 3 à 5 jours ouvrés",
}
releve = json.loads((ICI / (sys.argv[1] if len(sys.argv) > 1 else "releve.json")).read_text(encoding="utf-8"))
corr = json.loads((ICI / "correspondance-bistrocash.json").read_text(encoding="utf-8"))
codes = releve["codes"]
p = {}
for code, ids in corr.items():
    s = codes.get(code, "C")
    for pid in ids:
        p[pid] = s
fm = ICI / "manuel.json"
manuel = json.loads(fm.read_text(encoding="utf-8")) if fm.exists() else {"p": {}}
for pid, st in (manuel.get("p") or {}).items():
    if st in LIBELLES:
        p[pid] = st
stats = {k: sum(1 for v in p.values() if v == k) for k in LIBELLES}
trouves = sum(1 for c in codes if c in corr)
out = {"maj": releve["date"], "source": "Bistrocash Paris La Chapelle", "libelles": LIBELLES, "defaut": None, "p": dict(sorted(p.items()))}
(ICI / "stock.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(json.dumps({"produits_site": len(p), **stats, "saisies_manuelles": len(manuel.get("p") or {}), "articles_bistrocash_releves": len(codes), "dont_sur_le_site": trouves}, ensure_ascii=False))
