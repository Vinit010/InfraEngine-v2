"""
Seed the database with sample data matching the original frontend mock data,
so you can see the platform working end-to-end immediately.

Run with:
    python -m app.seed
"""

from app.core.database import SessionLocal, Base, engine
from app.core.security import hash_password
from app.models.user import User, UserRole, ExpertStatus
from app.models.query import Query, QueryCategory, QueryStatus
from app.models.proposal import Proposal

Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()

    if db.query(User).first():
        print("Database already has data — skipping seed. Delete infraengine.db to reset.")
        db.close()
        return

    # --- Admin ---
    admin = User(
        email="admin@infraengine.dev",
        hashed_password=hash_password("admin12345"),
        name="InfraEngine Admin",
        role=UserRole.ADMIN,
    )
    db.add(admin)

    # --- Clients ---
    client1 = User(
        email="ops@northwindretail.com",
        hashed_password=hash_password("password123"),
        name="Jordan Park",
        role=UserRole.CLIENT,
        company_name="Northwind Retail",
    )
    client2 = User(
        email="eng@fenwicklogistics.com",
        hashed_password=hash_password("password123"),
        name="Sam Chen",
        role=UserRole.CLIENT,
        company_name="Fenwick Logistics",
    )
    db.add_all([client1, client2])

    # --- Experts ---
    expert1 = User(
        email="asha.rao@example.com",
        hashed_password=hash_password("password123"),
        name="Asha Rao",
        role=UserRole.EXPERT,
        title="Senior Cloud Cost Architect",
        bio="Spent 6 years cutting AWS bills for mid-size SaaS companies. Specializes in EC2 rightsizing, savings plans, and autoscaling tuning.",
        skills="AWS,Cost Explorer,Terraform,Kubernetes",
        categories="cloud_cost,architecture",
        years_experience=9,
        expert_status=ExpertStatus.APPROVED,
        rating=4.9,
        completed_projects=24,
    )
    expert2 = User(
        email="marco.lindqvist@example.com",
        hashed_password=hash_password("password123"),
        name="Marco Lindqvist",
        role=UserRole.EXPERT,
        title="Performance Engineer",
        bio="Rust and Python performance work — profiling hot paths, fixing N+1 queries, rewriting bottlenecks in compiled extensions.",
        skills="Rust,Python,PostgreSQL,Profiling",
        categories="code_perf,database",
        years_experience=7,
        expert_status=ExpertStatus.APPROVED,
        rating=4.8,
        completed_projects=16,
    )
    expert3 = User(
        email="priya.menon@example.com",
        hashed_password=hash_password("password123"),
        name="Priya Menon",
        role=UserRole.EXPERT,
        title="DevOps / CI-CD Specialist",
        bio="Builds and untangles CI/CD pipelines. Helped three companies cut build times from 25 minutes to under 5.",
        skills="GitHub Actions,Docker,Caching strategies,GCP",
        categories="cicd,cloud_cost",
        years_experience=6,
        expert_status=ExpertStatus.APPROVED,
        rating=4.7,
        completed_projects=19,
    )
    expert4_pending = User(
        email="daniel.osei@example.com",
        hashed_password=hash_password("password123"),
        name="Daniel Osei",
        role=UserRole.EXPERT,
        title="Backend & Database Optimization",
        bio="Query plan analysis, indexing strategy, and read/write splitting for high-traffic relational databases.",
        skills="PostgreSQL,MySQL,Redis,Query tuning",
        categories="database,architecture",
        years_experience=5,
        expert_status=ExpertStatus.PENDING,  # awaiting admin approval — shows the pending flow
        rating=4.6,
        completed_projects=11,
    )
    db.add_all([expert1, expert2, expert3, expert4_pending])
    db.commit()  # commit so all users have IDs before we reference them

    # --- Queries ---
    q1 = Query(
        title="AWS bill doubled in 3 months, need root cause + fix",
        description="Our AWS spend went from $6k/mo to $13k/mo without a matching traffic increase. We suspect orphaned resources or an autoscaling misconfiguration, but haven't found it. Need someone to audit and fix.",
        category=QueryCategory.CLOUD_COST,
        budget="$2,000–4,000",
        timeline="2 weeks",
        status=QueryStatus.REVIEWING,
        client_id=client1.id,
    )
    q2 = Query(
        title="API response times spike under load — need profiling",
        description="Our main API (Python/FastAPI) is fine at low traffic but p95 latency goes from 200ms to 4s under load. Need someone to profile and find the actual bottleneck, not guess.",
        category=QueryCategory.CODE_PERF,
        budget="$1,500–3,000",
        timeline="1 week",
        status=QueryStatus.REVIEWING,
        client_id=client2.id,
    )
    q3 = Query(
        title="Postgres queries timing out on reporting dashboard",
        description="Reporting page queries 18 months of transaction data and times out for larger accounts. Need indexing/query strategy that doesn't require a full rewrite.",
        category=QueryCategory.DATABASE,
        budget="$800–1,500",
        timeline="5 days",
        status=QueryStatus.OPEN,
        client_id=client1.id,
    )
    db.add_all([q1, q2, q3])
    db.commit()

    # --- Proposals ---
    p1 = Proposal(
        message="I'd start with a Cost Explorer breakdown by service and tag — this pattern usually means an idle fleet or unattached EBS volumes. Can have a diagnosis within 2 days.",
        proposed_rate="$2,800 flat",
        query_id=q1.id,
        expert_id=expert1.id,
    )
    p2 = Proposal(
        message="This smells like a blocking call inside an async route, or a connection pool that's too small. I'll profile with py-spy under load first before touching code.",
        proposed_rate="$2,200 flat",
        query_id=q2.id,
        expert_id=expert2.id,
    )
    db.add_all([p1, p2])
    db.commit()

    db.close()
    print("Seed complete.")
    print("  Admin login:  admin@infraengine.dev / admin12345")
    print("  Client login: ops@northwindretail.com / password123")
    print("  Expert login: asha.rao@example.com / password123")
    print("  Pending expert (for testing admin approval): daniel.osei@example.com / password123")


if __name__ == "__main__":
    seed()
