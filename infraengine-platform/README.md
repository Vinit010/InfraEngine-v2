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



