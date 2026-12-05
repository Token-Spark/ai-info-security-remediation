# AI Information Security Risk Remediation Skill（AI信息安全风险整改）

Review supplied evidence for AI-era information security risks, including enterprise security controls and post-quantum cryptography (PQC) readiness. Lead with two conclusions: whether the organization can effectively respond to the December 2026 ONCD, NSA and CISA joint statement, and a phased migration roadmap to post-quantum algorithms. Then turn confirmed gaps into work items with owners, costs, rollback conditions and acceptance evidence. Route uncertain findings to the people who can verify them.

## Why post-quantum migration matters

- **1977 and 1985.** RSA was introduced in 1977. Elliptic-curve cryptography was proposed independently by Neal Koblitz and Victor Miller in 1985. Both became widely used in internet security, relying on mathematical problems that are hard for classical computers at suitable parameter sizes.
- **1994.** Peter Shor showed that a sufficiently capable quantum computer could efficiently solve the factoring and discrete-logarithm problems that underpin RSA and elliptic-curve cryptography. [Shor's paper](https://doi.org/10.1109/SFCS.1994.365700)
- **2016.** NIST launched a public process to evaluate and standardize quantum-resistant algorithms. [NIST PQC project](https://csrc.nist.gov/projects/post-quantum-cryptography)
- **August 2024.** NIST published ML-KEM for key establishment and ML-DSA and SLH-DSA for digital signatures. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)
- **October 2026.** NIST published its final transition report for quantum-vulnerable standards. The U.S. federal schedule targets 2035 for broad migration, with earlier deadlines of 2030 for key establishment and 2031 for digital signatures on covered high-value assets and high-impact systems. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [NIST summary of transition timelines](https://www.nist.gov/news-events/news/2026/10/nist-report-provides-guidelines-transition-post-quantum-cryptography)
- **December 2, 2026.** ONCD, NSA and CISA said AI developers had reported findings affecting some cryptography in use. The agencies assessed that the findings posed no immediate and widespread threat at the time and did not identify the affected algorithms. The same day, NSA advised National Security Systems operators to accelerate immediately to CNSA 2.0, citing adversaries already collecting encrypted data for later decryption. Eight technology companies endorsed accelerated migration to NIST's PQC standards. [Industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) · [U.S. agencies' statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) · [NSA advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

Progress in quantum computing already gave organizations a reason to plan for PQC. AI adds another question: how quickly can researchers uncover weaknesses that previous analyses missed? An inventory of where cryptography is used, who can change it, and how upgrades can be tested helps organizations act as the evidence changes.

## Quick start

Add this directory to an agent that supports Agent Skills, or give a local model [SKILL.md](SKILL.md) and the relevant references as context. The Markdown workflow requires no installation beyond your agent or model.

> 请用 ai-info-security-remediation 评估以下材料：先给出能否有效应对 2026 年 12 月 ONCD/NSA/CISA 联合声明风险的结论（有效 / 基本有效 / 部分有效 / 无效 / 证据不足），再给出分阶段 PQC 迁移路线图。将已确认差距转为工作项，写明责任人、优先级、所属阶段、待补证据和验收标准；涉及变更的，写明试点范围与回退触发条件。成本按数量 × 单价列示，缺价标为待定。用中文输出。
>
> 发现 E-01：核心归档服务的一次恢复演练耗时 6 小时，目标为 4 小时；记录中没有各恢复步骤的耗时；运维人工费率未知。补充：该服务要求十年保密；供应商只提供“已支持 PQC”的泛化声明，没有版本、日期或激活证据；尚未取得密码清单。

工作项应先要求恢复负责人测量各步骤耗时，再比较流程改造与增配资源。验收要求同范围复演达到 4 小时目标，并留存计时与业务签收。人工成本保持待定。由于密码清单与供应商绑定证据缺失，结论应为“证据不足”，路线图停在 Phase 0，先补盘点和供应商证据。[查看完整密码迁移工作项示例](references/work-item.md)

## Outputs

1. **Risk-response verdict.** One of five levels, with the D1–D6 dimension table, R1–R5 coverage, evidence basis and the tripwires that would change the verdict.
2. **Phased migration roadmap.** Current phase, gate status, next gate with owner and date, and the per-service sequencing.
3. **Remediation plan.** Work items grouped by phase, a separate evidence-request list, costs, and retest criteria.

## What's included

- [AI risk response guide](references/ai-risk-response.md) with the risk decomposition, five-level verdict rubric, six assessment dimensions, and the Phase 0–4 migration model with gates and timeline anchors.
- [Control and evidence matrix](references/controls.md) covering 14 areas, including identity, software supply chain, networking, SaaS, cryptography, incident response and recovery.
- [PQC migration playbook](references/crypto-readiness.md) covering the four stages: asset discovery and four-factor risk scoring, hybrid TLS deployment and testing, the three application tracks, and staged rollout with a controlled downgrade policy.
- [Cost and model-review guide](references/costs-and-models.md) with a reproducible cash and labor comparison, the sensitive-versus-source-only review split, and a [sample decision brief](examples/decision-brief.md).
- [Primary-source research index](references/research.md) for policy, standards and evidence formats.

### Optional command-line tools

Run the following commands from the project directory with Python 3.10 or later. The first reads a CycloneDX 1.6 JSON file offline. Add `--kev FILE` to compare with a local CISA KEV snapshot.

The second is the reference implementation for evidence that must stay inside the network. It calls a loopback Ollama service with an installed `qwen3:8b` model and needs Python `jsonschema` 4.x. Use it when the case contains internal sensitive information such as asset inventories, configuration exports, supplier terms or cost data. When the assessment only reviews how source code implements a control and carries no sensitive enterprise data, skip it: the agent's own model or a human reviewer is enough.

```text
python scripts/review_bom.py examples/sample.cdx.json
python scripts/review_control.py examples/control-case.json
```

Both examples use synthetic data. For an internal assessment, use approved exports and remove credentials, key material and personal identifiers. Keep inference local when the case contains internal sensitive information; otherwise any model you already trust is acceptable.

## References

- Inventory cryptographic uses, versions, owners, and upgrade dependencies. [NIST NCCoE inventory guidance](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/index.html#what-is-a-cryptographic-inventory)
- Ask vendors for product-specific evidence that supports purchasing, upgrades, and acceptance testing. [CISA vendor questionnaire](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors)
