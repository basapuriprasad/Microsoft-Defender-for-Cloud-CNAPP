# Example: a 40% to 80% improvement target

Five Azure subscriptions plus connected AWS and GCP assets are in the reference architecture. The following is an illustrative classic-control example for one subscription, not a real client result or a forecast of the Defender risk-based score.

| Illustrative control | Max points | Before H/U | Before points | After H/U | After points |
|---|---:|---|---:|---|---:|
| Control A | 6 | 4/6 | 2.4 | 8/2 | 4.8 |
| Control B | 4 | 4/6 | 1.6 | 8/2 | 3.2 |
| Total | 10 | | 4.0 | | 8.0 |

With a fixed scope, fixed eligibility and only these two controls, 4/10 = 40% and 8/10 = 80%. Four previously unhealthy resources in each illustrative control become healthy. The same asset may appear across controls. No exemptions or denominator changes are used. The example is intentionally simplified; real controls, points and scope must be read from Defender.

## Proposed rollout

| Wave | Work | Acceptance |
|---|---|---|
| 1 | Inventory, actual classic/risk-based baselines and owner mapping | Scope and gaps agreed |
| 2 | Internet-exposed critical systems and excess permissions | Approved fix and native evidence |
| 3 | Vulnerability, storage and workload posture improvements | Reassessment and application verification |
| 4 | Reconcile exceptions, remaining risk and monitoring | Owners and due dates for unresolved findings |

Track high/critical risk counts, actual remediation references, missing findings, expired exemptions, uncovered resources and score separately. Record costs and disruption risk. A score drop following broader multicloud coverage is not necessarily a security regression; investigate the changed evaluated population.

In the synthetic CSV comparison, F001 has a healthy state and a supplied remediation reference; F002 is healthy but lacks evidence; F003 becomes exempt; F004 disappears; F005 reopens; F007 requires expiry review; F008 is newly observed with unknown risk. Do not count all of these as fixes.
