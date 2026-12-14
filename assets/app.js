(() => {
  'use strict';
  const base = document.body.dataset.baseurl || '';
  const dialog = document.querySelector('.search-dialog');
  const input = document.querySelector('#search-input');
  const results = document.querySelector('#search-results');
  const status = document.querySelector('#search-status');
  if (!dialog || !input || !results || !status) return;

  let indexPromise;
  const getIndex = () => indexPromise || (indexPromise = fetch(`${base}/search.json`).then(res => {
    if (!res.ok) throw new Error('Search unavailable');
    return res.json();
  }).catch(err => { indexPromise = undefined; throw err; }));

  document.querySelectorAll('[data-search-open]').forEach(btn => btn.addEventListener('click', () => {
    dialog.showModal();
    input.focus();
    getIndex().catch(() => { status.textContent = 'Search could not load.'; });
  }));

  dialog.addEventListener('click', e => {
    if (e.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) {
      dialog.close();
    }
  });

  input.addEventListener('input', async () => {
    const query = input.value.trim().toLocaleLowerCase();
    results.replaceChildren();
    if (!query) { status.textContent = ''; return; }
    try {
      const articles = await getIndex();
      if (query !== input.value.trim().toLocaleLowerCase()) return;
      const words = query.split(/\s+/);
      const matches = articles.filter(a => words.every(w =>
        `${a.title} ${a.author} ${a.summary} ${a.content}`.toLocaleLowerCase().includes(w)
      ));
      status.textContent = `${matches.length} ${matches.length === 1 ? 'article' : 'articles'}`;
      for (const a of matches) {
        const link = document.createElement('a');
        link.className = 'search-result';
        link.href = a.url;
        const meta = document.createElement('small');
        meta.textContent = [a.date, a.author].filter(Boolean).join(' · ');
        const title = document.createElement('h3');
        title.textContent = a.title;
        link.append(meta, title);
        if (a.summary) {
          const summary = document.createElement('p');
          summary.textContent = a.summary;
          link.append(summary);
        }
        results.append(link);
      }
    } catch (_) {
      status.textContent = 'Search could not load.';
    }
  });
})();
