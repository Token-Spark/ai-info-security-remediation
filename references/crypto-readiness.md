# Cryptographic Inventory and Post-Quantum Migration

Use the [primary sources](research.md) to separate published standards, current security evidence and vendor plans. Track key establishment and digital signatures independently. NIST FIPS 203 specifies ML-KEM for establishing shared secrets. FIPS 204 and FIPS 205 specify ML-DSA and SLH-DSA for digital signatures.

Use the verdict rubric and five-phase model in [the AI risk response guide](ai-risk-response.md) to decide whether the organization can respond and which phase each item belongs to. This file covers the inventory fields and the evidence needed at each step.

## Inventory the dependencies

| Record | Evidence to retain |
|---|---|
| Service and boundary | Business owner, environment, actual termination or verification point, and dependencies on both sides |
| Purpose and lifespan | Key establishment, signature, authentication, encryption or wrapping. Record confidentiality period and required lifetime of signature verification |
| Effective implementation | Algorithm, protocol, parameters, versions, certificate chain, key-management service or hardware model, time and scope |
| Key lifecycle | Alias, purpose, owner, creation, rotation, expiration, revocation and recovery dependencies. Use metadata only |
| Replaceability | Supported target versions, vendor responsibilities, interoperability, validation or certification, maintenance and rollback |

Start with enterprise PKI, external gateways, VPNs, cloud and managed services, backups, code and firmware signing, hardware roots of trust, OT and long-lived equipment. Map the key wrapping or certificate dependencies even when payload encryption uses symmetric algorithms. Distinguish product support, configured mode, observed use and confirmed verification.

## Sort the work

1. Treat confirmed current deficiencies, such as an expired service certificate or prohibited protocol, under the existing security baseline. Record the impact, owner and change window.
2. Prioritize exposed confidentiality-sensitive flows using data lifetime, collection exposure and achievable migration lead time. Treat the future arrival of relevant cryptanalytic capability as uncertain.
3. Give separate attention to durable signatures and trust roots. Record who controls verification, the lifecycle of firmware and offline devices, and the time needed to replace embedded components.

Ask vendors for affected products, exact versions, defaults and activation requirements, supported client and hardware combinations, test evidence, support dates, upgrade paths and quotations. Separate licensing, certification, hardware, maintenance windows, re-signing and dual operation. Record supplier claims as claims pending verification against the deployed service.

## Pilot, deploy and verify

| Phase | What the owner should produce |
|---|---|
| Phase 0 - Inventory and governance | Mapped critical services, uses and owners, evidence coverage, vendor responses and outstanding gaps |
| Phase 1 - Design and pilot | Candidate protocol or signing profile with a supported version pair, baseline and thresholds for success rate, latency, size, resources, interoperability and failover |
| Phase 2 - High-value and long-lived | Covered long-lived confidentiality flows, firmware signing, hardware roots of trust, PKI, backups and OT, with dated migration or compensating controls and an approved hardware replacement budget |
| Phase 3 - Staged rollout | Approved dependencies, change windows and rollback thresholds, retained operational metrics and costs of parallel operation |
| Phase 4 - Verification and retirement | Evidence of effective configuration or negotiation, signature or recovery results, remaining legacy dependencies and agreed retirement owners |

Treat references to RSA or ECC in an inventory as an observation. Establish actual use, data lifecycle, upgrade constraints and vendor scope before recommending an action. Treat a published algorithm standard, a validated module and an enabled deployment as separate facts.
