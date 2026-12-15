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

## Stock saisi à la main dans l'admin du site
- `manuel.json` : produits dont Jérôme saisit la quantité dans l'onglet Stock de l'admin. Seul le statut y est publié (S en stock, C sur commande) ; les quantités restent privées dans l'admin.
- Ce statut prime sur le relevé Bistrocash : `construire_stock.py` et la fonction de l'admin (`netlify/stock-core.mjs` du site) appliquent la même règle.
- L'admin écrit `manuel.json` et `stock.json` en un seul commit avec la variable Netlify `GITHUB_STOCK_TOKEN` (jeton limité à ce dépôt, droit Contents en lecture et écriture).

## Fiches produits modifiées dans l'admin du site
- `fiches.json` : nom, format, description, photo et prix modifiés dans l'onglet Produits de l'admin. Lu par `/assets/fiches.v1.js` sur toutes les pages du site : visible sans mise en ligne.
- `brouillons.json` : nouveaux produits préparés dans l'admin, créés à la mise en ligne suivante.
- `photos/` : photos envoyées depuis l'admin, servies par jsDelivr (adresse figée sur le commit).
- Avant chaque mise en ligne du site : `python3 outils/graver_fiches.py <ce dépôt>` écrit ces modifications dans les pages, puis vide ces deux fichiers (à pousser en même temps).
