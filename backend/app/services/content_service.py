from app.schemas.content import PublicItem, ResourceRead


SERVICES = [
    PublicItem(id=1, name="Cloud Engineering", slug="cloud-engineering", description="Cloud foundations, migrations, and operating models."),
    PublicItem(id=2, name="AWS", slug="aws", description="Secure, scalable AWS landing zones and workloads."),
    PublicItem(id=3, name="Azure", slug="azure", description="Enterprise Microsoft cloud architecture and modernization."),
    PublicItem(id=4, name="DevOps", slug="devops", description="CI/CD, automation, release engineering, and delivery acceleration."),
    PublicItem(id=5, name="DevSecOps", slug="devsecops", description="Security controls embedded across the delivery lifecycle."),
    PublicItem(id=6, name="Platform Engineering", slug="platform-engineering", description="Internal developer platforms and golden paths."),
    PublicItem(id=7, name="Infrastructure Automation", slug="infrastructure-automation", description="Repeatable environments with Terraform and policy controls."),
    PublicItem(id=8, name="Docker", slug="docker", description="Containerization patterns ready for future orchestration."),
    PublicItem(id=9, name="Kubernetes", slug="kubernetes", description="Cluster strategy, workload design, and reliability engineering."),
    PublicItem(id=10, name="CI/CD", slug="ci-cd", description="Modern pipelines with quality, security, and deployment gates."),
    PublicItem(id=11, name="Observability", slug="observability", description="Metrics, logs, traces, dashboards, and incident readiness."),
    PublicItem(id=12, name="SRE", slug="sre", description="Reliability practices, SLOs, error budgets, and operational maturity."),
    PublicItem(id=13, name="Artificial Intelligence", slug="ai", description="Coming soon: AI automation and consulting services."),
    PublicItem(id=14, name="MLOps", slug="mlops", description="Coming soon: ML lifecycle automation and governance."),
    PublicItem(id=15, name="LLMOps", slug="llmops", description="Coming soon: LLM delivery, evaluation, and observability."),
]

SOLUTIONS = [
    PublicItem(id=1, name="Cloud Migration Factory", slug="cloud-migration-factory", description="Assess, migrate, harden, and operate cloud workloads."),
    PublicItem(id=2, name="Secure Delivery Platform", slug="secure-delivery-platform", description="DevSecOps pipelines and platform guardrails."),
    PublicItem(id=3, name="Observability Modernization", slug="observability-modernization", description="Unified telemetry and incident workflows."),
]

INDUSTRIES = [
    PublicItem(id=1, name="Technology", slug="technology", description="Platforms for product and SaaS engineering teams."),
    PublicItem(id=2, name="Financial Services", slug="financial-services", description="Secure cloud systems for regulated workloads."),
    PublicItem(id=3, name="Healthcare", slug="healthcare", description="Reliable, compliant infrastructure foundations."),
    PublicItem(id=4, name="Manufacturing", slug="manufacturing", description="Automation and observability for industrial platforms."),
]

RESOURCES = [
    ResourceRead(id=1, title="Cloud Readiness Checklist", slug="cloud-readiness-checklist", resource_type="Guide", summary="A practical checklist for migration preparation.", url=None),
    ResourceRead(id=2, title="DevSecOps Operating Model", slug="devsecops-operating-model", resource_type="Whitepaper", summary="How to embed security into software delivery.", url=None),
]
