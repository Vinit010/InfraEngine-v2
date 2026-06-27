# InfraEngine — Community Platform (Front-End)

A community platform where clients post infrastructure/code optimization problems, vetted experts submit proposals, and InfraEngine admin confirms the final match.

This is a **front-end-only** build using mock data — no backend yet. It's structured so a real backend (auth, database, forms) can be wired in later without restructuring the pages.

## Folder structure

```
infraengine-platform/
├── index.html                  # Homepage — community hub, stats, featured queries/experts
├── pages/
│   ├── browse-queries.html     # All open queries, filterable by category
│   ├── query-detail.html       # One query: full details, proposals, apply form
│   ├── submit-query.html       # Client form to post a new query
│   ├── experts.html            # All approved experts, filterable by category
│   ├── expert-profile.html     # One expert's full profile
│   ├── become-expert.html      # Expert application form
│   ├── admin-dashboard.html    # Admin: approve experts, assign queries to experts
│   └── how-it-works.html       # Full explanation of the 4-step flow
├── css/
│   └── style.css               # Entire design system + all component styles
├── js/
│   ├── data.js                 # Mock data (queries, experts) + accessor functions
│   ├── icons.js                 # Inline SVG icon library + avatar generator
│   ├── layout.js                # Injects shared nav/footer into every page
│   └── main.js                   # Minor nav scroll-highlight behavior
├── assets/
│   ├── logo.svg                 # InfraEngine mark (circuit/engine motif)
│   └── hero-network.svg         # Homepage hero illustration
└── README.md
```

## Run it locally

No build tools needed.

```bash
cd infraengine-platform
python3 -m http.server 8000
```

Then open `http://localhost:8000`. (Opening `index.html` directly by double-click also mostly works, but some browsers restrict `fetch`/relative paths under `file://` — a local server is safer.)

## How the mock data works

Everything in `js/data.js` simulates what a real API would return — `getAllQueries()`, `getExpertById()`, etc. The file lists matching future REST endpoints in its header comment. When you build a real backend:

1. Replace the body of each function in `data.js` with a `fetch()` call.
2. Nothing in the page-level `<script>` blocks needs to change, since they only call these functions, never touch the raw arrays directly.

## What's NOT real yet (by design — front-end only)

- **Forms** (`submit-query.html`, `become-expert.html`, proposal form on `query-detail.html`) show an alert() on submit instead of saving anything.
- **Admin actions** (Approve / Reject / Assign buttons) show an alert() instead of mutating data.
- **No authentication** — the admin dashboard is just a regular page right now. Before going live, put it behind a login.
- **No persistence** — refreshing the page resets everything to the mock data in `data.js`.

## Customizing

- **Add/edit queries or experts**: edit the arrays in `js/data.js`.
- **Change colors/fonts**: CSS variables at the top of `css/style.css` (`:root { ... }`).
- **Logo**: `assets/logo.svg`, also duplicated inline in `js/layout.js` (`LOGO_SVG` constant) so the nav doesn't need an extra image request. Keep both in sync if you redesign it.
- **Replace mock data with your real team/projects**: this is the part you'll want to do first — `js/data.js` has clear placeholder names like "Asha Rao" and fictional companies.

## Next steps toward a real backend

1. Pick a stack (e.g. Node/Express + Postgres, or Django, or Supabase for a fast start).
2. Build the endpoints listed in the `js/data.js` header comment.
3. Add real auth — at minimum: client signup/login, expert signup/login + admin approval gate, admin login.
4. Swap `data.js` functions to `fetch()` calls; wire up the forms to actually POST.
5. Add email notifications (new proposal, match confirmed, etc.) — likely the single highest-value feature once this goes live.
