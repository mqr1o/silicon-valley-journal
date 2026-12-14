(() => {
  'use strict';
  const base = document.body.dataset.baseurl || '';
  let toastTimer;
  const notify = message => {
    const toast = document.querySelector('#toast');
    toast.textContent = message;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 4000);
  };
  const dialog = document.querySelector('.search-dialog');
  const input = document.querySelector('#search-input');
  const results = document.querySelector('#search-results');
  const status = document.querySelector('#search-status');
  let indexPromise;
  const getIndex = () => indexPromise || (indexPromise = fetch(`${base}/search.json`).then(r => {
    if (!r.ok) throw new Error('Search unavailable');
    return r.json();
  }).catch(error => { indexPromise = undefined; throw error; }));
  document.querySelectorAll('[data-search-open]').forEach(button => button.addEventListener('click', () => {
    dialog.showModal();
    input.focus();
    getIndex().catch(() => { status.textContent = 'Search could not load. Please try again.'; });
  }));
  dialog.addEventListener('click', e => { if (e.target === dialog) { const rect = dialog.getBoundingClientRect(); if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) dialog.close(); } });
  input.addEventListener('input', async () => {
    const query = input.value.trim().toLocaleLowerCase();
    results.replaceChildren();
    if (!query) { status.textContent = 'Type to search the founding edition.'; return; }
    try {
      const articles = await getIndex();
      if (query !== input.value.trim().toLocaleLowerCase()) return;
      const words = query.split(/\s+/);
      const matches = articles.filter(article => words.every(word => `${article.title} ${article.category} ${article.description} ${article.content}`.toLocaleLowerCase().includes(word)));
      status.textContent = `${matches.length} ${matches.length === 1 ? 'story' : 'stories'} found.`;
      for (const article of matches) {
        const link = document.createElement('a');
        link.className = 'search-result';
        link.href = article.url;
        const category = document.createElement('small'); category.textContent = article.category.toUpperCase();
        const title = document.createElement('h3'); title.textContent = article.title;
        const description = document.createElement('p'); description.textContent = article.description;
        link.append(category, title, description); results.append(link);
      }
    } catch (_) { status.textContent = 'Search could not load. Check your connection and try again.'; }
  });
  const toc = document.querySelector('#article-toc');
  if (toc) document.querySelectorAll('.article-body h2').forEach((heading, i) => {
    if (!heading.id) heading.id = `section-${i + 1}`;
    const link = document.createElement('a'); link.href = `#${heading.id}`; link.textContent = heading.textContent; toc.append(link);
  });
  const save = document.querySelector('[data-save-article]');
  if (save) {
    const key = `svj:saved:${location.pathname}`;
    const paint = saved => { save.setAttribute('aria-pressed', String(saved)); save.textContent = saved ? 'Article saved ✓' : 'Save article'; };
    try { paint(localStorage.getItem(key) === 'yes'); } catch (_) { /* Storage may be disabled in private mode. */ }
    save.addEventListener('click', () => {
      try {
        const saved = localStorage.getItem(key) !== 'yes';
        if (saved) localStorage.setItem(key, 'yes'); else localStorage.removeItem(key);
        paint(saved); notify(saved ? 'Saved on this device.' : 'Removed from saved articles.');
      } catch (_) { notify('Your browser has disabled local storage. Use a bookmark to save this story.'); }
    });
  }
  document.querySelector('[data-share-article]')?.addEventListener('click', async () => {
    const url = document.querySelector('link[rel=canonical]')?.href || location.href;
    try { await navigator.clipboard.writeText(url); notify('Article link copied.'); }
    catch (_) { window.prompt('Copy this article link:', url); }
  });
  document.querySelector('[data-print]')?.addEventListener('click', () => window.print());
})();
