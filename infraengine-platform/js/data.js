/**
 * InfraEngine — Mock Data Layer
 * ------------------------------------------------------------
 * This file simulates what a real backend API would return.
 * Every function here is written so that swapping it for a real
 * fetch() call to an API later requires NO changes anywhere else
 * in the codebase — just change the function body, not the callers.
 *
 * Suggested future endpoints (when a backend exists):
 *   GET  /api/queries
 *   GET  /api/queries/:id
 *   POST /api/queries
 *   GET  /api/experts
 *   GET  /api/experts/:id
 *   POST /api/proposals
 *   POST /api/admin/assign
 */

const STATUS = {
  OPEN: 'open',                 // client posted, awaiting expert proposals
  REVIEWING: 'reviewing',       // proposals in, admin reviewing
  ASSIGNED: 'assigned',         // admin matched an expert
  IN_PROGRESS: 'in_progress',   // work underway
  COMPLETED: 'completed'
};

const CATEGORY = {
  CLOUD_COST: 'cloud_cost',
  CODE_PERF: 'code_perf',
  CICD: 'cicd',
  DATABASE: 'database',
  ARCHITECTURE: 'architecture'
};

const CATEGORY_LABELS = {
  [CATEGORY.CLOUD_COST]: 'Cloud Cost',
  [CATEGORY.CODE_PERF]: 'Code Performance',
  [CATEGORY.CICD]: 'CI/CD Pipelines',
  [CATEGORY.DATABASE]: 'Database',
  [CATEGORY.ARCHITECTURE]: 'Architecture'
};

const MOCK_EXPERTS = [
  {
    id: 'exp_001',
    name: 'Asha Rao',
    title: 'Senior Cloud Cost Architect',
    categories: [CATEGORY.CLOUD_COST, CATEGORY.ARCHITECTURE],
    yearsExperience: 9,
    completedProjects: 24,
    rating: 4.9,
    bio: 'Spent 6 years cutting AWS bills for mid-size SaaS companies. Specializes in EC2 rightsizing, savings plans, and autoscaling tuning.',
    skills: ['AWS', 'Cost Explorer', 'Terraform', 'Kubernetes'],
    status: 'approved'
  },
  {
    id: 'exp_002',
    name: 'Marco Lindqvist',
    title: 'Performance Engineer',
    categories: [CATEGORY.CODE_PERF, CATEGORY.DATABASE],
    yearsExperience: 7,
    completedProjects: 16,
    rating: 4.8,
    bio: 'Rust and Python performance work — profiling hot paths, fixing N+1 queries, rewriting bottlenecks in compiled extensions.',
    skills: ['Rust', 'Python', 'PostgreSQL', 'Profiling'],
    status: 'approved'
  },
  {
    id: 'exp_003',
    name: 'Priya Menon',
    title: 'DevOps / CI-CD Specialist',
    categories: [CATEGORY.CICD, CATEGORY.CLOUD_COST],
    yearsExperience: 6,
    completedProjects: 19,
    rating: 4.7,
    bio: 'Builds and untangles CI/CD pipelines. Helped three companies cut build times from 25 minutes to under 5.',
    skills: ['GitHub Actions', 'Docker', 'Caching strategies', 'GCP'],
    status: 'approved'
  },
  {
    id: 'exp_004',
    name: 'Daniel Osei',
    title: 'Backend & Database Optimization',
    categories: [CATEGORY.DATABASE, CATEGORY.ARCHITECTURE],
    yearsExperience: 5,
    completedProjects: 11,
    rating: 4.6,
    bio: 'Query plan analysis, indexing strategy, and read/write splitting for high-traffic relational databases.',
    skills: ['PostgreSQL', 'MySQL', 'Redis', 'Query tuning'],
    status: 'pending' // awaiting admin approval — shows up in admin dashboard
  }
];

const MOCK_QUERIES = [
  {
    id: 'q_1001',
    title: 'AWS bill doubled in 3 months, need root cause + fix',
    category: CATEGORY.CLOUD_COST,
    clientName: 'Northwind Retail',
    budget: '$2,000–4,000',
    timeline: '2 weeks',
    status: STATUS.OPEN,
    postedDate: '2026-06-18',
    description: 'Our AWS spend went from $6k/mo to $13k/mo without a matching traffic increase. We suspect orphaned resources or an autoscaling misconfiguration, but haven\'t found it. Need someone to audit and fix.',
    proposals: [
      { expertId: 'exp_001', message: 'I\'d start with a Cost Explorer breakdown by service and tag, this pattern usually means an idle fleet or unattached EBS volumes. Can have a diagnosis within 2 days.', proposedRate: '$2,800 flat', submittedDate: '2026-06-19' }
    ]
  },
  {
    id: 'q_1002',
    title: 'API response times spike under load — need profiling',
    category: CATEGORY.CODE_PERF,
    clientName: 'Fenwick Logistics',
    budget: '$1,500–3,000',
    timeline: '1 week',
    status: STATUS.REVIEWING,
    postedDate: '2026-06-15',
    description: 'Our main API (Python/FastAPI) is fine at low traffic but p95 latency goes from 200ms to 4s under load. Need someone to profile and find the actual bottleneck, not guess.',
    proposals: [
      { expertId: 'exp_002', message: 'This smells like a blocking call inside an async route, or a connection pool that\'s too small. I\'ll profile with py-spy under load first before touching code.', proposedRate: '$2,200 flat', submittedDate: '2026-06-16' },
      { expertId: 'exp_004', message: 'Could also be DB-side — happy to check query plans alongside the app profiling if useful.', proposedRate: '$1,900 flat', submittedDate: '2026-06-17' }
    ]
  },
  {
    id: 'q_1003',
    title: 'CI pipeline takes 22 minutes, blocking our deploys',
    category: CATEGORY.CICD,
    clientName: 'Tidepool Health',
    budget: '$1,000–2,000',
    timeline: '1 week',
    status: STATUS.ASSIGNED,
    postedDate: '2026-06-10',
    description: 'Every PR triggers a 22-minute pipeline (tests + build + deploy to staging). We want this under 8 minutes without cutting test coverage.',
    proposals: [
      { expertId: 'exp_003', message: 'Likely missing dependency caching and running suites serially that could be parallelized. I\'ve taken similar pipelines from 20min to 6min before.', proposedRate: '$1,600 flat', submittedDate: '2026-06-11' }
    ],
    assignedExpertId: 'exp_003'
  },
  {
    id: 'q_1004',
    title: 'Postgres queries timing out on reporting dashboard',
    category: CATEGORY.DATABASE,
    clientName: 'Hearth & Co.',
    budget: '$800–1,500',
    timeline: '5 days',
    status: STATUS.OPEN,
    postedDate: '2026-06-20',
    description: 'Reporting page queries 18 months of transaction data and times out for larger accounts. Need indexing/query strategy that doesn\'t require a full rewrite.',
    proposals: []
  },
  {
    id: 'q_1005',
    title: 'Need full infra cost + architecture review before Series A',
    category: CATEGORY.ARCHITECTURE,
    clientName: 'Solace Analytics',
    budget: '$5,000+',
    timeline: '3 weeks',
    status: STATUS.COMPLETED,
    postedDate: '2026-05-20',
    description: 'Investors want to see we\'re not over-provisioned before the round closes. Need a full review of cloud architecture and a cost optimization roadmap.',
    proposals: [
      { expertId: 'exp_001', message: 'I\'ve done exactly this for two pre-Series-A companies. Can deliver a full audit + roadmap doc.', proposedRate: '$5,500 flat', submittedDate: '2026-05-21' }
    ],
    assignedExpertId: 'exp_001'
  }
];

// ---- Accessor functions (swap internals for real API calls later) ----

function getAllQueries() {
  return MOCK_QUERIES;
}

function getQueryById(id) {
  return MOCK_QUERIES.find(q => q.id === id) || null;
}

function getAllExperts() {
  return MOCK_EXPERTS;
}

function getApprovedExperts() {
  return MOCK_EXPERTS.filter(e => e.status === 'approved');
}

function getPendingExperts() {
  return MOCK_EXPERTS.filter(e => e.status === 'pending');
}

function getExpertById(id) {
  return MOCK_EXPERTS.find(e => e.id === id) || null;
}

function getQueriesAwaitingAdminAction() {
  // Open queries with at least one proposal, or queries marked "reviewing"
  return MOCK_QUERIES.filter(q =>
    q.status === STATUS.REVIEWING || (q.status === STATUS.OPEN && q.proposals.length > 0)
  );
}

function formatStatusLabel(status) {
  const map = {
    [STATUS.OPEN]: 'Open',
    [STATUS.REVIEWING]: 'Reviewing proposals',
    [STATUS.ASSIGNED]: 'Expert assigned',
    [STATUS.IN_PROGRESS]: 'In progress',
    [STATUS.COMPLETED]: 'Completed'
  };
  return map[status] || status;
}
