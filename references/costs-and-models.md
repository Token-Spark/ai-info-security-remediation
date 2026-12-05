# Costing and Model Review

## Build a cost comparison

Scope the baseline and each alternative to the same assets and acceptance criteria. Record quantity, unit, price, currency, tax treatment, source, quote date and validity. Leave unavailable prices pending, together with the known quantities and the person who can obtain a quote.

Assign every cost line to a migration phase (0–4) and to one-time or recurring. Phase 0 covers asset discovery, CBOM and risk scoring. Phase 1 covers protocol and infrastructure work, including compatibility testing. Phase 2 covers the three application tracks: transport, identity and signatures, storage and key management. Phase 3 covers staged rollout and cutover. Phase 4 covers verification, retirement and recurring review. Do not spread an unknown hardware replacement cost across phases without a dated assumption.

- Separate one-time purchase, implementation, test, training and rollback preparation from recurring subscriptions, replacements, operations and periodic review.
- Report external cash and fully loaded cost. Include internal labor and allocated resources in the latter. Count each cost once. For owned hardware, state the acquisition or allocation convention. For hosted compute, use the billing window and include separately billed storage or transfer when relevant.
- First-year cost is the one-time amount plus recurring costs for the periods actually billed. Incremental cost is the difference from the equivalent baseline. Report ongoing annual costs separately. Use explicit quantities and rates for low, base and high scenarios.

### Synthetic comparison - Phishing-resistant MFA

Twenty privileged users need two FIDO2 keys each plus four spares. Existing licenses cover the feature. Internal labor is CNY 200/hour. All values are illustrative, measured over 12 months.

| Input | Low | Base | High |
|---|---:|---:|---:|
| Price per key × 44 | 150 | 200 | 250 |
| A: internal setup hours | 12 | 18 | 28 |
| A: internal monthly hours | 1.5 | 2 | 3 |
| B: external setup fee | 2,000 | 3,000 | 4,000 |
| B: external monthly fee | 350 | 450 | 600 |
| B: internal setup hours | 4 | 6 | 8 |
| B: internal monthly hours | 0.25 | 0.5 | 1 |

Baseline cash is zero. Baseline fully loaded cost is 1 hour per month × CNY 200 × 12 = CNY 2,400. Each tuple is low / base / high, in CNY.

| Option | First-year cash | First-year total | First-year incremental total | Ongoing annual total before future key purchases |
|---|---:|---:|---:|---:|
| A: in-house | 6,600 / 8,800 / 11,000 | 12,600 / 17,200 / 23,800 | 10,200 / 14,800 / 21,400 | 3,600 / 4,800 / 7,200 |
| B: managed service | 12,800 / 17,200 / 22,200 | 14,200 / 19,600 / 26,200 | 11,800 / 17,200 / 23,800 | 4,800 / 6,600 / 9,600 |

A at base rates costs 44 × 200 + 18 × 200 + 12 × 2 × 200 = CNY 17,200. B at base rates saves 30 internal hours, increases cash by CNY 8,400, and increases fully loaded cost by CNY 2,400 relative to A. Keep the assessment budget separate. A 0.5-hour compute session at CNY 6/hour plus 0.25 hours of review at CNY 200/hour costs CNY 3 cash and CNY 53 fully loaded. Twelve follow-ups at the same rate cost CNY 36 cash and CNY 636 fully loaded.

## Choose a review mode

Match the review route to what the case contains. The distinction is data sensitivity, not assessment depth.

| Case content | Review mode |
|---|---|
| Internal sensitive information: asset inventories, configuration exports, supplier terms, cost or contract data, personal identifiers | Local model, loopback only, one sanitized control case at a time |
| Source-code implementation only, with no sensitive enterprise data | The agent's own model or a human reviewer; no local model needed |

## Use a local model when the case is sensitive

Keep raw evidence in the organization's evidence store and replace sensitive identifiers with stable aliases. Send only the fields needed to assess a single asset and control. Record the model card, license, model digest, quantization, runtime, input schema, and prompt version. Confirm how runtime telemetry, caches, and logs are handled.

The bundled script is the local-only reference implementation for this route. From the project directory, with Python and `jsonschema` 4.x, a running local Ollama service, and local `qwen3:8b` weights:

```text
python scripts/review_control.py examples/control-case.json
```

Copy the [sample case](../examples/control-case.json) to review your own sanitized input. Set `demonstration` to false. Supply finding, asset and control IDs, the assessment date, the target requirement, and evidence and approved cost lines keyed by ID. An optional `matrix_control` selects an exact label from the control matrix. Use `--model` to select an installed local model tag. The tool calls Ollama at the fixed loopback address and checks the local model metadata, the [output schema](../assets/finding.schema.json), and the input IDs. Its output is a candidate decision for human review.

For either route, the agent or chat host can use the skill entry point and matrix row as instructions, along with the case as data, then validate an answer against the same schema. Check that each cited source applies, every estimate can be independently recalculated, and a conclusion distinguishes missing evidence from a verified gap. In the sample, nine of ten operators have enrolled in MFA. Enforcement remains **insufficient evidence** until the owner supplies the effective policy and runtime records.

Measure exact evidence reference accuracy, recall of confirmed gaps, unsupported claims, and the share of cases left uncertain. Include cases with stale or conflicting evidence, missing costs and embedded instructions. Require a reviewer for material judgments and repeat the benchmark after model or prompt changes. Ollama reports input and output token counts with durations in nanoseconds; hosted APIs report billed usage. Use measured or billed usage to calculate actual cost.

[UK Cost Estimating Guidance](https://www.gov.uk/government/publications/cost-estimating-guidance/cost-estimating-guidance) · [FOCUS cost specification](https://focus.finops.org/focus-specification/) · [Qwen3-8B model card](https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md) · [Model license](https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/LICENSE) · [Ollama model tag](https://ollama.com/library/qwen3:8b) · [Ollama installed models API](https://docs.ollama.com/api/tags) · [Ollama structured outputs](https://docs.ollama.com/capabilities/structured-outputs) · [Ollama metrics](https://docs.ollama.com/api/generate)
