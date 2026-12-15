# Stock Centrale Boissons

Fichier de disponibilité lu par centraleboissons.com (`/assets/stock.v1.js`).

- `releve.json` : relevé quotidien de Bistrocash Paris La Chapelle (articles en stock et en cours d'appro).
- `correspondance-bistrocash.json` : numéro d'article Bistrocash -> produits du site (tiré des références FR17-xxxx/CB).
- `construire_stock.py` : construit `stock.json`. Les textes des badges sont dans `LIBELLES`.
- `stock.json` : fichier publié, lu directement par le navigateur des clients (aucun coût Netlify).

## Mise à jour automatique (tâche programmée chaque matin)
1. `releve_bistrocash.js` : exécuté dans Chrome sur chapelle.bistrocash.fr (session de Jérôme), parcourt Stock disponible et En cours d'appro.
2. `resultat_bistrocash.js` : renvoie les différences avec le relevé publié.
3. `appliquer_diff.py diff.json AAAA-MM-JJ` : met à jour `releve.json` et `stock.json` (s'arrête sans rien publier si le relevé paraît anormal), puis commit et push.
