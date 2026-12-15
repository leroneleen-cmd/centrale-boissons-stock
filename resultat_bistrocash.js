// Étape 2 — même onglet, à relancer toutes les 30 s jusqu'à ce que "encours" disparaisse.
// Compare au relevé publié sur GitHub et renvoie seulement les différences (window.__res garde le texte complet).
await (async () => {
  const P = window.__prog || {};
  if (!P.SD || !P.A || !P.SD.done || !P.A.done) return JSON.stringify({ encours: true, pages: P.SD ? P.SD.pages : 0 });
  const r = await (await fetch('https://raw.githubusercontent.com/leroneleen-cmd/centrale-boissons-stock/main/releve.json', { cache: 'no-store' })).json();
  const old = r.codes; const oldS = new Set(Object.keys(old).filter(k => old[k] === 'S'));
  const S = P.SD.ids, A = P.A.ids;
  window.__res = JSON.stringify({ nS: S.size, nA: A.size, err: [P.SD.err, P.A.err], entresS: [...S].filter(x => !oldS.has(x)), sortisS: [...oldS].filter(x => !S.has(x)), A: [...A] });
  return window.__res.length > 900 ? 'LONG ' + window.__res.length + ' : lire window.__res.slice(i, i + 900) par morceaux' : window.__res;
})();
