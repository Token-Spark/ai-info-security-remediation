# Sample Decision Brief - Identity and Archive Services

All evidence and prices in this example are synthetic. Assessment date: December 3, 2026. Scope: Identity A and Archive B, four applicable control instances.

| ID | Decision and evidence | Owner and next acceptance step |
|---|---|---|
| F-01 | **Gap.** A's effective policy allows SMS for all 20 ordinary privileged users. The enterprise baseline requires phishing-resistant MFA. E-01 identifies the scoped users. E-02 records the policy and a successful SMS authentication. | Identity lead pilots FIDO2 and verifies key enrollment, enforcement at each privileged entry, disabled weak fallback, and the separate emergency recovery process. |
| F-02 | **Gap.** Archive B took six hours to restore against a four-hour RTO. Its recovery point was two hours against a 24-hour RPO. E-03 states the approved targets. E-04 is the signed exercise record. | Recovery lead measures the slowest stages before quoting changes. Repeat with the same scope and retain timings and business sign-off for both targets. |
| Q-01 | **Insufficient evidence.** B's archives require ten-year confidentiality. E-05 contains the data classification and a supplier's general PQC readiness claim, with no binding versions or activation evidence. | Supplier manager obtains product versions, termination points, upgrade prerequisites, support dates and quotation. Architecture confirms applicability. |

Evidence coverage is 2/2 services. Decidable coverage is 3/4 control instances: two gaps and one met RPO in the observed exercise. One instance needs evidence. The sample BOM is a separate synthetic tool fixture.

| Budget item | Decision |
|---|---|
| F-01, in-house | Base first-year cash CNY 8,800. Total CNY 17,200, or CNY 14,800 above baseline. |
| F-01, vendor-managed alternative | Base first-year cash CNY 17,200. Total CNY 19,600, or CNY 17,200 above baseline. Use only if scheduling, support or staffing justifies the added cost. |
| F-02, recovery | Quote operator hours and, if relevant, temporary capacity after breaking down recovery time. |
| Q-01, vendor evidence | Quote owner effort before deciding the upgrade scope, license or device cost. |
| Assessment | Synthetic first review CNY 3 cash / CNY 53 fully loaded. Twelve later reviews CNY 36 cash / CNY 636 fully loaded. |

The [cost guide](../references/costs-and-models.md) provides the rates and scenarios. The overall remediation total remains pending until the archive costs are known.
