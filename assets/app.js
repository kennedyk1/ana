(() => {
  'use strict';
  const storageKey = 'ana-estudos-progresso-v1';
  const known = new Set(Array.from(document.querySelectorAll('[data-modules]')).flatMap(el => el.dataset.modules.split(',')));
  let completed = new Set();
  let storageAvailable = true;
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (Array.isArray(saved)) completed = new Set(saved.filter(x => typeof x === 'string'));
  } catch (_) { storageAvailable = false; }
  const toast = document.querySelector('.toast');
  let toastTimer;
  function message(text) {
    if (!toast) return;
    clearTimeout(toastTimer);
    toast.textContent = text;
    toast.classList.add('show');
    toastTimer = setTimeout(() => toast.classList.remove('show'), 2800);
  }
  function paintProgress() {
    document.querySelectorAll('[data-course-progress]').forEach(el => {
      const modules = el.dataset.modules.split(',');
      const done = modules.filter(id => completed.has(id)).length;
      el.querySelector('progress').value = done;
      el.querySelector('[data-progress-label]').textContent = `${done} de ${modules.length} módulos`;
    });
    document.querySelectorAll('[data-complete]').forEach(input => {
      const checked = completed.has(input.dataset.complete);
      input.checked = checked;
      document.getElementById(input.dataset.complete)?.classList.toggle('is-complete', checked);
      document.querySelector(`.module-outline a[href="#${input.dataset.complete}"]`)?.classList.toggle('is-complete', checked);
    });
  }
  paintProgress();
  document.querySelectorAll('[data-complete]').forEach(input => input.addEventListener('change', () => {
    if (!known.has(input.dataset.complete)) return;
    input.checked ? completed.add(input.dataset.complete) : completed.delete(input.dataset.complete);
    try { localStorage.setItem(storageKey, JSON.stringify([...completed])); }
    catch (_) { storageAvailable = false; }
    paintProgress();
    message(storageAvailable ? (input.checked ? 'Módulo concluído. Seu progresso foi salvo.' : 'Progresso atualizado.') : 'Progresso atualizado nesta página; o navegador impediu o salvamento.');
  }));
  window.addEventListener('storage', event => {
    if (event.key !== storageKey) return;
    try { const values = JSON.parse(event.newValue || '[]'); if (Array.isArray(values)) completed = new Set(values.filter(x => typeof x === 'string')); }
    catch (_) { return; }
    paintProgress();
  });
  const normalize = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const search = document.getElementById('busca');
  if (search) {
    const course = document.getElementById('disciplina');
    const module = document.getElementById('modulo');
    const level = document.getElementById('nivel');
    const count = document.getElementById('resultados');
    const empty = document.getElementById('sem-resultados');
    const exercises = Array.from(document.querySelectorAll('[data-exercise]'));
    const haystack = new Map(exercises.map(el => [el, normalize(el.dataset.search)]));
    function adjustModules() {
      Array.from(module.options).forEach(option => {
        const hidden = Boolean(option.value && course.value && option.dataset.course !== course.value);
        option.hidden = hidden;
        option.disabled = hidden;
      });
      if (module.selectedOptions[0]?.disabled) module.value = '';
    }
    function filter() {
      const terms = normalize(search.value).trim().split(/\s+/).filter(Boolean);
      let total = 0;
      exercises.forEach(el => {
        const visible = (!course.value || el.dataset.course === course.value)
          && (!module.value || el.dataset.module === module.value)
          && (!level.value || el.dataset.level === level.value)
          && terms.every(term => haystack.get(el).includes(term));
        el.hidden = !visible;
        if (visible) total += 1;
      });
      count.textContent = `${total} ${total === 1 ? 'exercício encontrado' : 'exercícios encontrados'}`;
      empty.hidden = total !== 0;
    }
    const params = new URLSearchParams(location.search);
    const requestedCourse = params.get('disciplina');
    if (requestedCourse && Array.from(course.options).some(option => option.value === requestedCourse)) course.value = requestedCourse;
    search.addEventListener('input', filter);
    course.addEventListener('change', () => { adjustModules(); filter(); });
    module.addEventListener('change', filter);
    level.addEventListener('change', filter);
    document.getElementById('limpar-filtros').addEventListener('click', () => {
      search.value = ''; course.value = ''; module.value = ''; level.value = '';
      adjustModules(); filter();
      history.replaceState(null, '', location.pathname);
      search.focus();
    });
    const hashId = decodeURIComponent(location.hash.slice(1));
    const target = hashId ? document.getElementById(hashId) : null;
    if (target?.matches('[data-exercise]') && course.value && target.dataset.course !== course.value) course.value = '';
    adjustModules(); filter();
  }
  const glossarySearch = document.getElementById('busca-glossario');
  if (glossarySearch) {
    const items = Array.from(document.querySelectorAll('[data-glossary-item]'));
    glossarySearch.addEventListener('input', () => {
      const terms = normalize(glossarySearch.value).trim().split(/\s+/).filter(Boolean);
      let total = 0;
      items.forEach(item => { item.hidden = !terms.every(term => normalize(item.dataset.search).includes(term)); if (!item.hidden) total += 1; });
      document.getElementById('glossario-status').textContent = `${total} ${total === 1 ? 'termo encontrado' : 'termos encontrados'}`;
      document.getElementById('glossario-vazio').hidden = total !== 0;
    });
  }
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        document.querySelectorAll('.module-outline a').forEach(link => link.classList.toggle('is-current', link.hash === `#${entry.target.id}`));
      });
    }, { rootMargin: '-15% 0px -65% 0px', threshold: 0 });
    document.querySelectorAll('[data-module-panel]').forEach(panel => observer.observe(panel));
  }
})();
