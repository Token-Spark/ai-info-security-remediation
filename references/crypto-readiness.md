# Cryptographic Discovery and Post-Quantum Migration

Treat key establishment and digital signatures as separate problems with separate inventories, vendors and test evidence. FIPS 203 defines ML-KEM for establishing shared secrets; FIPS 204 and FIPS 205 define ML-DSA and SLH-DSA for signatures. A change to one does not change the other.

This file is the execution playbook for the four migration stages. The verdict rubric, phase gates and timeline anchors are in [the AI risk response guide](ai-risk-response.md). Use the [primary sources](research.md) to separate published standards, current security evidence and vendor plans.

## Stage 1 - Discover cryptographic assets and score risk

Changing an algorithm starts with knowing where cryptography is actually used. Inventory by asset class, not by the vendor's product list.

| Asset class | What to discover |
|---|---|
| Network transport | TLS, SSH, VPN, IPsec |
| Identity and authentication | OAuth, OIDC, certificate-based and client authentication |
| Data at rest | Database, object storage, backup, file encryption |
| Key management | KMS, HSM, key lifecycle |
| Digital signatures | JWT, software and package signing, firmware signing |
| Software dependencies | OpenSSL, JDK, third-party SDKs, crypto libraries |
| External services | CDN, cloud services, payment providers, API providers |

Build a Cryptographic Bill of Materials (CBOM). Record these fields per asset, each with the evidence that supports it:

| Field | Evidence to retain |
|---|---|
| Algorithm and parameters | Configuration export, handshake record, library version, certificate fields |
| Location and business system | Service, boundary, environment, dependencies on both sides |
| Crypto library and version | Package manifest, SBOM entry, runtime version |
| Key and certificate lifecycle | Metadata only: alias, purpose, owner, creation, rotation, expiry, revocation, recovery |
| Data confidentiality period | Data classification and retention schedule, with the source document |
| Third-party supplier | Contract reference, product and version, support statement |
| PQC support | Vendor statement bounded to a version and an activation condition, plus test evidence |
| Algorithm switchability | Whether the algorithm is configurable or hard-coded, and who can change it |

Start with enterprise PKI, external gateways, VPNs, cloud and managed services, backups, code and firmware signing, hardware roots of trust, OT and long-lived equipment.

### Score risk

Rank by four factors rather than a single severity label: **data sensitivity × confidentiality period × migration complexity × external dependency**.

| Situation | Risk | Priority |
|---|---|---|
| Long-retained medical or financial records | High HNDL exposure | Highest |
| TLS key establishment on a core API | Broad exposure | High |
| Code signing and software update channels | Long-lived trust | High |
| Ordinary short-lived business data | Lower | Medium |
| Internal, non-sensitive, temporary data | Lower | Low |

One easy miss: encrypting data at rest does not close the exposure if the mechanism protecting traffic keys or key wrapping still relies on RSA or ECC. An adversary recording traffic today can attack the key establishment later. Map the key wrapping and certificate dependencies even when the payload cipher is symmetric.

Within the same priority, handle confirmed current deficiencies such as an expired service certificate under the existing baseline, record their impact, owner and change window, and keep them separate from migration work. Give durable signatures and trust roots their own line: record who controls verification, the lifecycle of firmware and offline devices, and the time needed to replace embedded components.

Treat a reference to RSA or ECC in an inventory as an observation. Establish actual use, data lifecycle, upgrade constraints and vendor scope before recommending an action. Treat a published standard, a validated module and an enabled deployment as three separate facts.

**Deliver.** CBOM with coverage denominator, the four-factor ranking, the confidentiality-versus-lead-time calculation for every long-lived flow, and the gap list with owners.

## Stage 2 - Infrastructure and protocol support

Start with TLS 1.3. It carries most internet traffic and its key establishment is the insertion point for post-quantum protection.

| Layer | Traditional TLS | Hybrid TLS |
|---|---|---|
| Key agreement | ECDHE | ECDHE + ML-KEM |
| KDF | classical shared secret | standardized combiner over both shared secrets |
| Record encryption | AES-GCM | AES-GCM |

Hybrid mode preserves the classical guarantee, adds post-quantum protection, lets either side upgrade independently, and keeps a compatible path for peers that cannot negotiate the new group. That fallback path is a policy decision with an allowlist and alerting, never a silent downgrade; Stage 4 defines it.

Use a standardized combiner defined for the protocol, such as the hybrid key-exchange groups specified for TLS 1.3. Never concatenate two shared secrets or design a private KDF: an ad-hoc construction has no security proof and is not interoperable.

Test the deployment, not just the algorithm:

- Handshake message size, and the growth in certificate and key-exchange data.
- MTU, fragmentation and middlebox behaviour, including paths through inspection appliances.
- Handshake latency and CPU cost at expected connection rates.
- CDN, load balancer and reverse-proxy compatibility.
- Mobile clients, older browsers and enterprise TLS-intercepting proxies.

Verify end to end. A server that advertises ML-KEM does not prove the path negotiated it. Read the negotiated group from both endpoints, confirm the client offered the hybrid group, and retain the logs as evidence. A terminated connection at a CDN or proxy means the protected segment ends there.

**Deliver.** A supported version pair, the negotiated-group evidence from a real path, a compatibility matrix with pass or fail per client class, performance baselines against the current configuration, and a rehearsed rollback.

## Stage 3 - Application-layer upgrades

Once the transport path works, move the applications. Run three tracks in parallel, each with its own inventory slice and acceptance evidence.

| Track | Scope | Typical work |
|---|---|---|
| A. Key establishment and data transport | TLS, VPN, SSH, service-to-service links, long-lived confidential transfers | Hybrid key exchange per link, protocol upgrades, cipher-policy updates |
| B. Identity and signatures | Certificates and PKI, JWT, package and code signing, firmware signing, device identity and secure boot | ML-DSA or SLH-DSA profiles, CA and intermediate reissue, verification-chain updates, re-signing |
| C. Storage and key management | KMS, HSM, database and backup encryption, archives | PQC key generation, storage and rotation, key metadata and versioning, backup and recovery redesign |

ML-KEM does not replace ECDSA. Key establishment and identity authentication are different problems. Signing chains need ML-DSA or SLH-DSA plus a PKI that can issue, distribute and verify them; a hybrid key exchange leaves certificate and code-signing exposure untouched.

For track C, confirm that the key service can generate, store, rotate and back up the new key types before promising an application migration date. Redesign key version, algorithm identifiers and metadata in the same change, or rotation and revocation will not survive the first incident.

**Deliver.** Per-track scope, the target profile, the dependencies that must clear first, evidence that the verification path accepts the new signatures, and a dated plan for anything that cannot move yet.

## Stage 4 - Staged rollout and cutover

Increase exposure in steps, with a decision at each step:

1. Test environment: enable PQC and confirm negotiation and rollback.
2. Internal services: enable hybrid key establishment and observe for a defined period.
3. A small share of production traffic: canary, with error-budget thresholds.
4. Core business: expand traffic only after the canary holds.
5. External APIs: switch by client cohort, ordered by verified compatibility.
6. Stop adding classical dependencies: procurement and templates default to PQC-capable profiles.
7. Retire classical algorithms on a schedule set by standard, compliance and the risk assessment.

Do not design rollback as automatic downgrade. If hybrid negotiation fails, a silent fallback to classical algorithms hands an attacker a way around post-quantum protection. Use an explicit downgrade policy instead: a controlled compatibility allowlist, alerting whenever a connection falls back, and traffic isolation for peers that cannot negotiate. Record every fallback with its peer, reason and approval.

**Deliver.** The rollout order with thresholds per step, the allowlist, downgrade alerts and isolation rules, the date after which new classical dependencies are refused, and the retirement schedule.

## Ask vendors for evidence, not intent

Ask for affected products, exact versions, defaults and activation requirements, supported client and hardware combinations, test evidence, support dates, upgrade paths and quotations. Separate licensing, certification, hardware, maintenance windows, re-signing and dual operation. Record a supplier claim as a claim pending verification against the deployed service.
