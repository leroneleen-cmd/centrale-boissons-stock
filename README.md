# Stock Centrale Boissons

Fichier de disponibilité lu par centraleboissons.com (`/assets/stock.v1.js`).

- `releve.json` : relevé quotidien de Bistrocash Paris La Chapelle (articles en stock et en cours d'appro).
- `correspondance-bistrocash.json` : numéro d'article Bistrocash -> produits du site (tiré des références FR17-xxxx/CB).
- `construire_stock.py` : construit `stock.json`. Les textes des badges sont dans `LIBELLES`.
- `stock.json` : fichier publié, lu directement par le navigateur des clients (aucun coût Netlify).
