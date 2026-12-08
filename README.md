# David Diner

**Senior Software Engineer** · New York, NY · [david.a.diner@gmail.com](mailto:david.a.diner@gmail.com)

Senior Software Engineer operating at Staff-level scope, setting technical direction across teams and modernizing foundational platforms. Experienced in identity, high-scale data infrastructure, regulated environments, and developer productivity.

## Experience
### Datadog · New York, NY
**Senior Software Engineer** · June 2021 – Present
- **Zero standing secrets** (_multi-year, department-wide initiative_): I identified the risk of long-lived credentials, secured leadership backing, and set cross-team direction for making sensitive material unnecessary for Datadog API access. I drove delivery of Workload Identity Federation, Custom OAuth Clients, and Personal Access Tokens (PATs) and Service Account Tokens (SATs). Self-serve onboarding enabled migration with zero customer downtime and zero data loss; the new methods now authenticate 10% of non-Intake Datadog traffic.
  - **Workload Identity Federation:** I set the model for mapping customer workload identities to Datadog identities, balancing easy onboarding with granular access control. I successfully argued for and drove an architecture with dedicated identity-mapping and token-exchange services, plus updates to existing services to accept delegated tokens alongside legacy credentials.
  - **Custom OAuth Clients:** I architected and deployed a backend service for managing custom OAuth clients. It enabled customers to register clients dynamically, prioritizing easy onboarding for customers with distinct access patterns.
  - **PATs and SATs:** I designed a new credential data model and database table, creating a clean break from legacy application keys. I audited internal application-key creation paths and updated them to support the new credentials. I set migration expectations for third-party integrations; nearly all major cloud-provider integrations have migrated to PATs and SATs.
- **Class D FedRAMP Compliance and IL5 Authorization** (_multi-quarter, company-wide program_): I aligned Trust & Safety, Compliance, and Database Platform on a compliance plan, then led three software engineers, a security engineer, and a security analyst through the data-protection changes. I accelerated one-time read handling so raw application key secrets would no longer be stored, and moved other sensitive data into a dedicated encrypted storage system. I encrypted only the sensitive column, accepting a few hundred milliseconds of added latency on reads. Delivered with zero customer downtime, supporting tens of millions of dollars in new business opportunities.
- **Intake audit logging** (_multi-quarter, cross-team delivery_): I aligned Intake, Identity, and Streaming Platform to answer a focused customer question: whether a workload submitted telemetry in the past 30 days, for which products, and when. I set the aggregation design to reduce billions of requests per second to about one million events per 30-minute window using roughly 512 MB of memory. In a catastrophic service or database outage lasting more than 30 minutes, potential loss remained below 2% of audit records. This design intentionally traded away event-level auditability. The feature met a critical customer need and protected millions of dollars in annual revenue.
- **AI-assisted engineering practices** (_team-level initiative_): As our team’s pull-request volume grew nearly 10× over four months, first-human-review time became a bottleneck. I developed a pre-review workflow using agent skills and required each PR to include a validation plan the agent could run, or an explicit manual override when it could not. After adoption, mean time from PR opening to first human review fell from nearly two business days to four hours.
- **Mentor for Junior and Senior Engineers** (_ongoing_): Selected through a formal application process to mentor in Datadog’s 12-week, cross-team career-growth program. Mentored four engineers later promoted to Senior Software Engineer and one Senior Engineer, coaching mentees on production validation, project proposals, and knowledge sharing.

### WeWork · New York, NY
**Senior Software Engineer** · December 2020 – May 2021

- Coordinated with member-facing stakeholders to build an order-fulfillment service critical to On-Demand and All-Access products. Fulfilled several thousand orders per month across the globe.
- Introduced Prometheus metrics and Grafana dashboards for at-a-glance service health and performance visibility. Encouraged on-call engineers to fine-tune monitors so we were alerted to issues internally, not by customer complaints.
- Mentored junior engineers through office hours and pair programming, strengthening engineering practices and supporting career progression.

**Software Engineer** · January 2017 – November 2020

- Led two engineers in building an Inventory Search service from scratch, improving sales efficiency and generating several hundred thousand dollars in additional revenue
- Coordinated WeWork’s first synthetics test suite running against production systems, reducing regression detection time from hours to minutes.
- Led delivery of a standardized-discount sales UI that contributed to a 3% revenue increase; authored technical and product specifications with product leads.

### NYU Tandon School of Engineering · Brooklyn, NY
**Ph.D. Candidate**  · August 2015 - December 2016

- Pursued and ultimately withdrew from a Ph.D. program specializing in stochastic controls of organic systems

### The MathWorks · Natick, MA
**Application Engineer** · July 2013 – July 2015

- Built a reusable custom date-picker UI component for MATLAB Online and published interfaces connecting ARM Cortex-M boards with MATLAB and Arduino with Simulink.
- Organized a department-wide bug bash ahead of a major MATLAB release, identifying more than 100 defects for resolution before release.

## Education
- **M.Eng., Electrical & Computer Engineering** — Cornell University, 2013
- **B.S., Mechanical Engineering and Computer Science** — Cornell University, 2012

## Patents & Publications

- D. Diner, S. Nakayama, O. Nov, M. Porfiri, “Social signals as design interventions for enhancing citizen science contributions,” *Communications and Society*, vol. 21, no. 4, pp. 594–611, 2017.
- S. Nakayama, D. Diner, J. G. Holland, G. Bloch, M. Porfiri, O. Nov, “The influence of social information and self-expertise on emergent task allocation in virtual groups,” *Frontiers in Ecology*, 2018.
- A. Robert, R. Schonfeld, M. Todorvic, D. Diner, S. T. Peng, “Method and system for allocating access to digital media content,” U.S. Patent 8,571,994, 2013.
