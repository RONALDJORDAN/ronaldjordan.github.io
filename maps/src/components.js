// ============================================================
// Componentes compartilhados — Menu único transparente (pílula) + Toast
// Todas as páginas usam o mesmo menu em pílula (glass); a página ativa
// fica destacada. Controles específicos de cada página (busca local,
// filtros, município) ficam em barras de ferramentas, não em menus.
// ============================================================

const PAGES = [
  { href: './index.html', label: 'Mapa', icon: 'mapa' },
  { href: './escolas.html', label: 'Escolas', icon: 'escolas' },
  { href: './logistica.html', label: 'Logística', icon: 'logistica' },
];

const pageName = (p) => String(p || '').split('/').pop() || 'index.html';
const normSearch = (s) => String(s ?? '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');

export function pillMenuHTML(activePage = '') {
  const current = location.pathname.split('/').pop() || 'index.html';
  const page = pageName(activePage || current);
  return `
<nav class="pill-menu glass show-all shared-pill" aria-label="Navegação principal">
  <a class="pill-brand" href="./index.html" aria-label="Mapa Escolar — Início">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M12 2C8 2 5 5 5 9c0 5 7 13 7 13s7-8 7-13c0-4-3-7-7-7z"/><circle cx="12" cy="9" r="2.5"/>
    </svg>
    <span>Mapa<span class="brand-accent">Escolar</span></span>
  </a>
  <span class="pill-nav">
    ${PAGES.map((p) => {
      const active = page === pageName(p.href) ? 'active' : '';
      return `<a href="${p.href}" class="pill-nav-link ${active}" aria-label="${p.label}" ${active ? 'aria-current="page"' : ''}>${p.label}</a>`;
    }).join('')}
  </span>
  <span class="search-wrap pill-search-wrap">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="search-icon">
      <circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>
    </svg>
    <input id="topbar-search" class="search-input" type="search" placeholder="Buscar escola, município ou INEP…" autocomplete="off" aria-label="Buscar global" />
    <button id="topbar-search-clear" class="search-clear" aria-label="Limpar busca" title="Limpar">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M6 6l12 12M18 6 6 18"/>
      </svg>
    </button>
    <span id="search-suggest" class="search-suggest glass hidden" role="listbox" aria-label="Sugestões de escolas"></span>
  </span>
</nav>
`;
}

// Compatibilidade: nome antigo (topbar) agora retorna o menu em pílula.
export function navbarHTML(activePage = '') {
  return pillMenuHTML(activePage);
}

export const toastHTML = `
<div id="toast-container" class="toast-container" aria-live="polite" aria-atomic="true"></div>
`;

export function showToast(message, type = 'info') {
  const container = document.getElementById('toast-container');
  if (!container) return;
  const id = 'toast-' + Date.now();
  const el = document.createElement('div');
  el.id = id;
  el.className = `toast show toast-${type}`;
  el.setAttribute('role', 'alert');
  el.innerHTML = `<span>${escapeHtml(message)}</span><button class="toast-close" aria-label="Fechar">×</button>`;
  container.appendChild(el);
  el.querySelector('.toast-close')?.addEventListener('click', () => removeToast(id));
  setTimeout(() => removeToast(id), 3500);
}

function removeToast(id) {
  const el = document.getElementById(id);
  if (!el) return;
  el.style.opacity = '0';
  el.style.transform = 'translateY(10px)';
  setTimeout(() => el.remove(), 300);
}

function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

// Injeta o menu único em pílula + toast no início do body
export function injectSharedUI(activePage = '') {
  const existing = document.getElementById('shared-ui');
  if (existing) return;
  const div = document.createElement('div');
  div.id = 'shared-ui';
  div.innerHTML = pillMenuHTML(activePage) + toastHTML;
  document.body.insertAdjacentElement('afterbegin', div);

  // Sem botão de animações no menu: apenas respeita a preferência do sistema
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.documentElement.classList.add('reduced');
  }

  // Busca global simples (redireciona para o mapa com o termo)
  const searchInput = document.getElementById('topbar-search');
  const btnClear = document.getElementById('topbar-search-clear');
  const suggestEl = document.getElementById('search-suggest');
  const isMapPage = /\/$/.test(location.pathname) || location.pathname.endsWith('index.html');

  // Sugestões clicáveis de escolas enquanto digita (nome/INEP sem acento)
  let suggestData = null;
  function ensureSuggestData() {
    if (suggestData) return Promise.resolve(suggestData);
    return fetch('./data/escolas.json')
      .then((r) => (r.ok ? r.json() : []))
      .then((j) => { suggestData = Array.isArray(j) ? j : []; return suggestData; })
      .catch(() => { suggestData = []; return suggestData; });
  }
  function showSuggest(q) {
    if (!suggestEl) return;
    const term = String(q || '').trim();
    if (term.length < 2) { suggestEl.classList.add('hidden'); return; }
    ensureSuggestData().then((list) => {
      const nq = normSearch(term);
      const items = list
        .filter((e) => normSearch(e.nome).includes(nq) || String(e.inep || '').includes(term))
        .slice(0, 8);
      if (!items.length) { suggestEl.classList.add('hidden'); return; }
      suggestEl.innerHTML = items.map((e) =>
        `<button type="button" class="search-suggest-item" data-inep="${escapeHtml(e.inep || '')}" data-nome="${escapeHtml(e.nome || '')}">${escapeHtml(e.nome || '')} <small>${e.inep ? `INEP ${escapeHtml(e.inep)}` : 'localização a confirmar'}</small></button>`
      ).join('');
      suggestEl.classList.remove('hidden');
    });
  }
  if (suggestEl) {
    suggestEl.addEventListener('mousedown', (ev) => {
      const btnItem = ev.target.closest('.search-suggest-item');
      if (!btnItem) return;
      ev.preventDefault();
      suggestEl.classList.add('hidden');
      const inep = btnItem.dataset.inep || '';
      if (inep) {
        location.href = `./index.html?inep=${encodeURIComponent(inep)}`;
      } else {
        sessionStorage.setItem('mapa-escolar-q', btnItem.dataset.nome || '');
        location.href = './index.html';
      }
    });
  }
  if (searchInput) {
    let deb;
    searchInput.addEventListener('input', () => {
      clearTimeout(deb);
      if (btnClear) btnClear.style.display = searchInput.value ? 'flex' : 'none';
      showSuggest(searchInput.value);
      deb = setTimeout(() => {
        const q = searchInput.value.trim();
        if (q.length >= 3) {
          sessionStorage.setItem('mapa-escolar-q', q);
          // Se já está no mapa, dispara evento; senão vai pro mapa
          if (isMapPage) {
            window.dispatchEvent(new CustomEvent('global-search', { detail: { q } }));
          } else {
            location.href = './index.html';
          }
        }
      }, 350);
    });
    btnClear?.addEventListener('click', () => {
      searchInput.value = '';
      btnClear.style.display = 'none';
      suggestEl?.classList.add('hidden');
      searchInput.focus();
    });
    searchInput.addEventListener('blur', () => {
      setTimeout(() => suggestEl?.classList.add('hidden'), 180);
    });
    searchInput.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        e.preventDefault();
        const q = searchInput.value.trim();
        if (q.length >= 3) {
          sessionStorage.setItem('mapa-escolar-q', q);
          location.href = './index.html';
        }
      }
      if (e.key === 'Escape') { searchInput.value = ''; if (btnClear) btnClear.style.display = 'none'; suggestEl?.classList.add('hidden'); searchInput.blur(); }
    });
  }
}

// Carregar JSON com fallback
export async function loadJSON(path, fallback = []) {
  try {
    const r = await fetch(path);
    if (!r.ok) throw new Error('http ' + r.status);
    return await r.json();
  } catch { return fallback; }
}
