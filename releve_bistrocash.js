// Étape 1 — à exécuter dans un onglet ouvert sur https://chapelle.bistrocash.fr (compte connecté).
// Parcourt toutes les pages « Stock disponible » (SD) puis « En cours d'appro » (A) et garde les numéros d'article (ProductID).
window.__prog = {};
window.__releve = async function (stock) {
  const P = window.__prog[stock] = { pages: 0, ids: new Set(), done: false, err: null };
  try {
    const url = '/ProduitRecherche.aspx' + String.fromCharCode(63) + 'Stock' + String.fromCharCode(61) + stock;
    let html = await (await fetch(url, { credentials: 'include' })).text();
    for (let k = 0; k < 120; k++) {
      const doc = new DOMParser().parseFromString(html, 'text/html');
      for (const m of html.matchAll(/ProductID=(\d+)/g)) P.ids.add(m[1]);
      P.pages++;
      const cur = doc.querySelector('a.rdpCurrentPage'); if (!cur) break;
      const curN = +cur.textContent.trim();
      const links = [...doc.querySelectorAll('a')].filter(a => /radDataPager/.test(a.getAttribute('href') || ''));
      let nxt = links.find(a => +a.textContent.trim() === curN + 1);
      if (!nxt) { const ell = links.filter(a => a.textContent.trim() === '...'); nxt = ell[ell.length - 1]; if (!nxt || curN % 10 !== 0) break; }
      const target = (nxt.getAttribute('href').match(/__doPostBack\('([^']+)'/) || [])[1]; if (!target) break;
      const form = doc.querySelector('form'); const fd = new URLSearchParams();
      for (const el of form.querySelectorAll('input[type=hidden], select')) if (el.name) fd.append(el.name, el.value);
      fd.set('__EVENTTARGET', target); fd.set('__EVENTARGUMENT', '');
      html = await (await fetch(url, { method: 'POST', credentials: 'include', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: fd.toString() })).text();
    }
  } catch (e) { P.err = String(e); }
  P.done = true;
};
window.__releve('SD').then(() => window.__releve('A'));
'lancé';
