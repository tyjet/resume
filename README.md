# David Diner

**Senior Software Engineer** · New York, NY · [david.a.diner@gmail.com](mailto:david.a.diner@gmail.com)

Senior Software Engineer operating at Staff-level scope, setting technical direction across teams with a focus on problems directly affecting our customers. Experienced in identity, high-scale mission critical architecture, regulated environments, and developer productivity.

## Experience
---
### Datadog · New York, NY
**Senior Software Engineer** · June 2021 – Present
- **Zero standing secrets** (_multi-year, department-wide initiative_): I identified the risk of long-lived credentials, secured leadership backing, and set cross-team direction to make static credentials unnecessary for Datadog API access. I made self-serve onboarding available and completed the migration with zero customer downtime or data loss. Modern authentication credentials now account for 10% of non-Intake Datadog traffic.
  - **Workload Identity Federation:** I defined how customer workload identities map to Datadog identities, balancing easy onboarding with granular access control. I argued for and designed dedicated identity-mapping and token-exchange services, plus updates to existing services to accept delegated tokens alongside legacy credentials.
  - **Custom OAuth Clients:** I architected and released a backend service for managing custom OAuth clients. Customers can register clients dynamically, making onboarding easier for those with distinct access patterns.
  - **PATs and SATs:** I designed a new credential model and database table, separate from legacy application keys, and audited and updated internal application-key creation paths. I set migration expectations for third-party integrations; nearly all major cloud-provider integrations have migrated.
- **Class D FedRAMP Compliance and IL5 Authorization** (_multi-quarter, company-wide program_): I aligned Trust & Safety, Compliance, and Database Platform, then led a five-person engineering and security team. I accelerated one-time read handling to stop storing raw application key secrets and moved other sensitive data into dedicated encrypted storage, encrypting only the sensitive column. I made the case for accepting a few hundred milliseconds of added read latency to meet compliance requirements. The rollout had zero customer downtime and supported tens of millions of dollars in new business opportunities.
- **Intake audit logging** (_multi-quarter, cross-team delivery_): I aligned Intake, Identity, and Streaming Platform on a 30-day workload audit that answers whether a workload submitted telemetry, for which products, and when. I set an in-memory aggregation design that reduced billions of requests per second to about one million audit events per 30-minute window using roughly 512 MB. I calculated that even during a catastrophic service or database outage lasting more than 30 minutes, less than 2% of audit records could be lost. The design gave up event-level auditability while meeting a critical customer need and protecting millions in annual revenue.
- **AI-assisted engineering practices** (_team-level initiative_): As team PR volume grew nearly 10× in four months, first-human-review time became a bottleneck. I built an agent-skill pre-review workflow requiring a validation plan the agent could run or an explicit manual override. After adoption, mean time from PR opening to first human review fell from nearly two business days to four hours.
- **Mentor for Junior and Senior Engineers** (_ongoing_): Selected through a formal application process to mentor in Datadog’s 12-week, cross-team career-growth program. Mentored four engineers later promoted to Senior Software Engineer and one Senior Engineer, coaching mentees on production validation, project proposals, and knowledge sharing.

### WeWork · New York, NY
**Senior Software Engineer** · December 2020 – May 2021

- Coordinated with member-facing stakeholders to build an order-fulfillment service critical to On-Demand and All-Access products; it fulfilled several thousand orders per month worldwide.
- Introduced Prometheus metrics and Grafana dashboards for at-a-glance service health and performance visibility. Encouraged on-call engineers to fine-tune monitors so we were alerted to issues internally, not by customer complaints.
- Mentored junior engineers through office hours and pair programming, strengthening engineering practices and supporting career progression.

**Software Engineer** · January 2017 – November 2020

- Led two engineers in building an Inventory Search service from scratch, improving sales efficiency and generating several hundred thousand dollars in additional revenue.
- Coordinated WeWork’s first synthetics test suite running against production systems, reducing regression detection time from hours to minutes.
- Led delivery of a standardized-discount sales UI that contributed to a 3% revenue increase; authored technical and product specifications with product leads.

### NYU Tandon School of Engineering · Brooklyn, NY
**Ph.D. Candidate** · August 2015 – December 2016

- Began a Ph.D. program specializing in stochastic controls of organic systems

### The MathWorks · Natick, MA
**Application Engineer** · July 2013 – July 2015

- Built a reusable custom date-picker UI component for MATLAB Online and published interfaces connecting ARM Cortex-M boards with MATLAB and Arduino with Simulink.
- Organized a department-wide bug bash ahead of a major MATLAB release, identifying more than 100 defects for resolution before release.

## Education
---
- **M.Eng., Electrical & Computer Engineering** — Cornell University, 2013
- **B.S., Mechanical Engineering and Computer Science** — Cornell University, 2012

## Selected Patents & Publications
---

- D. Diner, S. Nakayama, O. Nov, M. Porfiri, “Social signals as design interventions for enhancing citizen science contributions,” *Communications and Society*, vol. 21, no. 4, pp. 594–611, 2017.
- S. Nakayama, D. Diner, J. G. Holland, G. Bloch, M. Porfiri, O. Nov, “The influence of social information and self-expertise on emergent task allocation in virtual groups,” *Frontiers in Ecology*, 2018.
- A. Robert, R. Schonfeld, M. Todorvic, D. Diner, S. T. Peng, “Method and system for allocating access to digital media content,” U.S. Patent 8,571,994, 2013.
