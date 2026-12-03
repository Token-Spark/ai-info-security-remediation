# Enterprise Control and Evidence Matrix

Start with the services that matter to the business, their owners, and their recovery and confidentiality requirements. This matrix applies the six NIST CSF 2.0 functions to evidence review. Select rows against the organization's obligations and risk profile.

| Control | Evidence to request | Decision and verification |
|---|---|---|
| Govern - Ownership and risk | Service catalog, criticality, owners, approved exceptions | Confirm accountable owners and exception expiration. Verify a signed decision and its scheduled review. |
| Govern - Supplier responsibilities | Contracts, responsibility matrix, supported versions, subprocessors | Match the contract to the tenant, version and region. Obtain product-specific patch, cryptography, evidence and exit commitments. |
| Identify - Assets and data | CMDB, cloud inventory, data catalog, service dependency map | Deduplicate by stable IDs. Reconcile orphan assets and undocumented services with their owners. |
| Identify - Components and vulnerabilities | SBOM with artifact digest, existing analysis, KEV snapshot, advisory or VEX | Verify deployed version, applicability, exposure and mitigation before opening a gap. Retest against new artifacts and deployment records. |
| Protect - Identity and privilege | Effective policies, exception list, authentication events, entitlement reviews | Count enrollment, enforcement, and phishing-resistant enforcement separately. Review human, service and emergency identities independently. |
| Protect - Configuration and lifecycle | Product lifecycle, benchmark, platform, OpenSCAP XCCDF results or existing exports | Preserve profile and rule versions and raw pass, fail, error, and not-checked states. Verify the same applicable rules after changes. |
| Protect - Segmentation and remote access | Approved data flows, routing and firewall summaries, access policy and retained activity | Confirm direction, objects and effective defaults. Verify intended traffic and approvals from post-change records. |
| Protect - Data and cryptography | TLS termination, certificate chains, KMS or HSM metadata, CBOM, verification chains | Check keys, signatures and each transport boundary independently, including dependencies needed for recovery. |
| Protect - Build and release | Dependency locks, release approvals, artifact digests, signing and verification records | Trace one release from build through deployed digest. Verify policy enforcement at deployment. |
| Protect - SaaS and cloud | Tenant roles, external sharing, encryption, storage, logging policies | Apply the vendor or service-specific baseline. Use CISA SCuBA for supported Microsoft 365 and Google Workspace services. |
| Detect - Logging and alerting | Expected sources, retention, clock sync, sample alerts and tickets | Trace an event through ingestion, alerting and assignment. Record coverage and gaps for the relevant period. |
| Respond - Incident handling | Escalation contacts, exercise records, vendor coordination and follow-up items | Validate notification, handoff and closeout using an exercise or incident record. Refer live incidents to the response team. |
| Recover - Backup and continuity | Isolated or immutable backup policy, restore records, RTO and RPO targets | Compare measured restore time and recovery point against signed targets. Verify business acceptance and availability of key dependencies. |
| OT and physical systems | Vendor support, segmentation, maintenance windows, interlocks, recovery records | Confirm applicability with operations and safety owners. Review approved maintenance and operational acceptance records. |

## Evidence and priority

Record the asset, source, observation, date, and exact locator. For partial evidence, state which assets or windows it covers. When exports and runtime records appear to conflict, check versions, time zones, exceptions and rule precedence before referring the conflict to the system owner. Consolidate duplicate reports by asset, artifact and root cause while retaining their source IDs.

CVSS measures technical severity. KEV records known exploitation in the wild. EPSS estimates the probability that a publicly disclosed CVE will be exploited in the wild in the next 30 days. VEX conveys an issuer's product-specific applicability claim. Use these inputs with verified deployment, exposure, business impact and current controls. Use the official SSVC decision tree when an organization adopts it explicitly. A missing KEV entry only means the cited snapshot did not list that CVE.
