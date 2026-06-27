/**
 * InfraEngine — Icon & Avatar Library
 * ------------------------------------------------------------
 * Inline SVG strings (not <img> files) so they inherit currentColor
 * and theme variables, and so pages don't need dozens of asset requests.
 * Used by: home, browse-queries, query-detail, experts, admin pages.
 */

const ICONS = {
  cloud_cost: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M7 18a4 4 0 0 1-.6-7.96A5.5 5.5 0 0 1 17 9.5a4.5 4.5 0 0 1 .5 8.97" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M9 21l1.5-3M13 21l1.5-3" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
  </svg>`,

  code_perf: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M8 9l-4 3 4 3M16 9l4 3-4 3M14 6l-4 12" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>`,

  cicd: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <circle cx="6" cy="6" r="2.4" stroke="currentColor" stroke-width="1.6"/>
    <circle cx="6" cy="18" r="2.4" stroke="currentColor" stroke-width="1.6"/>
    <circle cx="18" cy="12" r="2.4" stroke="currentColor" stroke-width="1.6"/>
    <path d="M6 8.4V15.6M8.2 7.2l7.6 3.6M8.2 16.8l7.6-3.6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
  </svg>`,

  database: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <ellipse cx="12" cy="6" rx="7" ry="2.6" stroke="currentColor" stroke-width="1.6"/>
    <path d="M5 6v6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12v6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6v-6" stroke="currentColor" stroke-width="1.6"/>
  </svg>`,

  architecture: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M12 3v18M4 7.5l8 4.5 8-4.5" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>
  </svg>`,

  // UI utility icons
  arrow_right: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>`,

  star: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.5l-5.9 3.1 1.3-6.6-4.9-4.6 6.6-.8L12 2.5z"/></svg>`,

  clock: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/><path d="M12 7v5l3.5 2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`,

  badge_check: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/></svg>`,

  users: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="9" cy="8" r="3" stroke="currentColor" stroke-width="1.6"/><path d="M3 20c0-3 2.7-5 6-5s6 2 6 5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="17" cy="9" r="2.4" stroke="currentColor" stroke-width="1.5"/><path d="M15.5 14.2c2.4.4 4 1.9 4.5 4.3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>`,

  upload: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 16V4M8 8l4-4 4 4M4 17v2a2 2 0 002 2h12a2 2 0 002-2v-2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`,

  shield: `<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6l7-3z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>`
};

const CATEGORY_ICON_KEY = {
  cloud_cost: 'cloud_cost',
  code_perf: 'code_perf',
  cicd: 'cicd',
  database: 'database',
  architecture: 'architecture'
};

/**
 * Returns an inline SVG icon string wrapped in a colored badge div.
 * @param {string} categoryKey
 * @param {string} colorVar - css variable name e.g. '--amber'
 */
function categoryBadge(categoryKey, colorVar = '--amber') {
  const icon = ICONS[CATEGORY_ICON_KEY[categoryKey]] || ICONS.architecture;
  return `<span class="icon-badge" style="color:var(${colorVar}); border-color:var(${colorVar});">${icon}</span>`;
}

/**
 * Generates a deterministic abstract avatar (geometric, not photo) for an expert,
 * based on a hash of their id, so each expert gets a consistent but distinct look.
 */
function generateAvatar(seedString, size = 64) {
  let hash = 0;
  for (let i = 0; i < seedString.length; i++) {
    hash = (hash * 31 + seedString.charCodeAt(i)) >>> 0;
  }
  const hue = hash % 360;
  const colors = ['#D97757', '#5FA8A0', '#9CA39E'];
  const c1 = colors[hash % 3];
  const c2 = colors[(hash + 1) % 3];
  const rot = hash % 180;

  return `<svg viewBox="0 0 64 64" width="${size}" height="${size}" xmlns="http://www.w3.org/2000/svg">
    <rect width="64" height="64" rx="12" fill="#131715"/>
    <g transform="rotate(${rot} 32 32)">
      <rect x="14" y="14" width="36" height="36" rx="8" fill="none" stroke="${c1}" stroke-width="2"/>
      <circle cx="32" cy="32" r="10" fill="${c2}" opacity="0.85"/>
    </g>
  </svg>`;
}
