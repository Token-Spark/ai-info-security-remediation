# Enterprise Security Remediation Skill

Turn security assessment findings into work items that operations, procurement, and business owners can act on. Use the skill for routine control improvements or to plan post-quantum cryptography (PQC) pilots, purchases, and verification.

## Why post-quantum migration matters

- **1977 and 1985.** RSA was introduced in 1977. Elliptic-curve cryptography was proposed independently by Neal Koblitz and Victor Miller in 1985. Both became widely used in internet security, relying on mathematical problems that are hard for classical computers at suitable parameter sizes.
- **1994.** Peter Shor showed that a sufficiently capable quantum computer could efficiently solve the factoring and discrete-logarithm problems that underpin RSA and elliptic-curve cryptography. [Shor's paper](https://doi.org/10.1109/SFCS.1994.365700)
- **2016.** NIST launched a public process to evaluate and standardize quantum-resistant algorithms. [NIST PQC project](https://csrc.nist.gov/projects/post-quantum-cryptography)
- **August 2024.** NIST published ML-KEM for key establishment and ML-DSA and SLH-DSA for digital signatures. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)
- **October 2026.** NIST published its final transition report for quantum-vulnerable standards. The U.S. federal schedule targets 2035 for broad migration, with earlier deadlines of 2030 for key establishment and 2031 for digital signatures on covered high-value assets and high-impact systems. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [NIST summary of transition timelines](https://www.nist.gov/news-events/news/2026/10/nist-report-provides-guidelines-transition-post-quantum-cryptography)
- **December 2, 2026.** Eight technology companies urged organizations to accelerate migration to NIST's PQC standards. In a separate statement, U.S. agencies said AI developers had reported findings affecting some cryptography in use. The agencies assessed that the findings posed no immediate and widespread threat at the time and did not identify the affected algorithms. [Industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) · [U.S. agencies' statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)

Progress in quantum computing already gave organizations a reason to plan for PQC. AI adds another question: how quickly can researchers uncover weaknesses that previous analyses missed? An inventory of where cryptography is used, who can change it, and how upgrades can be tested helps organizations act as the evidence changes.

## Quick start

Add this directory to an agent that supports Agent Skills, or give a local model [SKILL.md](SKILL.md) and the [work item template](references/work-item.md) as context. The skill and template are written in Chinese. They are Markdown files and require no runtime dependencies. You can request the report in English.

> Use enterprise-security-remediation to turn this sanitized finding into a work item. Identify the owner, priority, evidence still needed, and acceptance criteria. For any proposed change, include its pilot scope and rollback trigger. Show costs as quantity × unit price, and mark missing rates as pending. Write the report in English.
>
> Finding E-01: A recovery exercise for the core archive service took six hours against a four-hour target. The record contains no timings for individual recovery steps. Operations labor rates are unavailable.

The work item should ask the recovery owner to measure each step before comparing process changes with additional resources. Acceptance requires a repeat exercise with the same scope that meets the four-hour target, with recorded timings and business sign-off. Labor cost remains pending. [See the full cryptography pilot example](references/work-item.md)

## References

- Inventory cryptographic uses, versions, owners, and upgrade dependencies. [NIST NCCoE inventory guidance](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/index.html#what-is-a-cryptographic-inventory)
- Ask vendors for product-specific evidence that supports purchasing, upgrades, and acceptance testing. [CISA vendor questionnaire](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors)
