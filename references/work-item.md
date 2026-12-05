# Remediation Work Item

| Field | What to record |
|---|---|
| ID and scope | Original finding ID, service or interface, owner, and applicable requirement |
| Evidence | Source IDs, date, version, locator, coverage and confidence |
| Decision | Confirmed gap, evidence request or migration milestone, with business impact and priority |
| Migration phase | Phase 0–4 and gate G0–G4 from the [AI risk response guide](ai-risk-response.md), plus the dependency that must clear first. Use only for cryptographic items; otherwise state not applicable |
| Recommendation and alternative | Comparable scope, acceptance criteria, constraints and residual risk |
| Owner and window | Accountable team, prerequisites, pilot scope and deadline basis |
| Cost | Quantity × unit price, source and date, one-time and recurring cash and labor, first-year and incremental total |
| Stop and rollback | Trigger, authorized owner, rollback action, and how to confirm recovery. For cryptographic changes, state the approved fallback: a silent downgrade to classical algorithms is not permitted |
| Acceptance | Measurable outcome, reviewer, and artifacts to retain |
| Follow-up | Open, in progress, verified closed or deferred. Record approval, review date and remaining risk for deferrals |

## Synthetic Example - Archive Key Establishment Pilot

**R-01. Phase 1 - Archive hybrid key establishment.** The archive service has a ten-year confidentiality requirement (E-01). E-02 identifies the gateway and archive client versions. The vendor confirmed support for the proposed hybrid key establishment mode on both versions (E-03). Evidence of production activation is pending. The pilot covers the gateway and two managed test clients. The forwarding path and backup key wrapping remain separate inventory items.

- **Action.** The platform team owns the trial in an approved window. Procurement checks whether the existing license covers it. Compare a vendor-led pilot against the same scope if a license upgrade is required.
- **Acceptance.** Both clients negotiate the target mode, all 20 synthetic requests succeed, and p95 latency rises by at most 10% against the pilot baseline. Preserve version, negotiation, request and rollback records. If a criterion fails, the platform team rolls back to the approved prior configuration and confirms service health.
- **Cost.** Fictional CNY rates. Four compute hours × CNY 10 = CNY 40 cash. Eight hours of platform and verification labor × CNY 250 = CNY 2,000. With existing licenses, the one-time pilot and first-year incremental total are CNY 2,040. Price any license upgrade separately. Estimate production rollout after the pilot.
