/**
 * InfraEngine — Shared Layout (nav + footer)
 * ------------------------------------------------------------
 * Each page includes <div id="site-nav"></div> and <div id="site-footer"></div>
 * and a <script> tag that sets PAGE_DEPTH ('' for root, '../' for /pages/*).
 * This avoids duplicating/maintaining the same nav markup in 7+ files.
 */

function renderLayout() {
  const root = typeof PAGE_DEPTH !== 'undefined' ? PAGE_DEPTH : '';
  const navEl = document.getElementById('site-nav');
  const footerEl = document.getElementById('site-footer');

  if (navEl) {
    navEl.outerHTML = `
    <nav>
      <div class="wrap">
        <a href="${root}index.html" class="logo">
          <span class="logo-mark">${LOGO_SVG}</span>
          infraEngine
        </a>
        <div class="navlinks">
          <a href="${root}pages/browse-queries.html">Browse Queries</a>
          <a href="${root}pages/experts.html">Experts</a>
          <a href="${root}pages/how-it-works.html">How it works</a>
          <a href="${root}pages/admin-dashboard.html">Admin</a>
        </div>
        <a href="${root}pages/submit-query.html" class="btn btn-primary" style="padding:8px 18px; font-size:13px;">Post a query</a>
      </div>
    </nav>`;
  }

  if (footerEl) {
    footerEl.outerHTML = `
    <footer>
      <div class="wrap" style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px; width:100%;">
        <span style="display:flex; align-items:center; gap:8px;">
          <span class="logo-mark" style="width:18px;height:18px;">${LOGO_SVG}</span>
          infraEngine — © 2026
        </span>
        <span>A community for infra & code optimization</span>
      </div>
    </footer>`;
  }
}

const LOGO_SVG = `<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="46" height="46" rx="10" fill="#131715" stroke="#2A2E2C" stroke-width="1"/>
  <path d="M10 24 H16" stroke="#5FA8A0" stroke-width="2" stroke-linecap="round"/>
  <path d="M32 24 H38" stroke="#D97757" stroke-width="2" stroke-linecap="round"/>
  <circle cx="10" cy="24" r="2" fill="#5FA8A0"/>
  <circle cx="38" cy="24" r="2" fill="#D97757"/>
  <path d="M24 12 L33 17.5 V28.5 L24 34 L15 28.5 V17.5 Z" fill="none" stroke="#F2F0EA" stroke-width="2" stroke-linejoin="round"/>
  <path d="M24 18 L28.5 20.6 V25.8 L24 28.4 L19.5 25.8 V20.6 Z" fill="#D97757"/>
  <circle cx="24" cy="23.2" r="2.6" fill="#0E1110"/>
</svg>`;

document.addEventListener('DOMContentLoaded', renderLayout);
