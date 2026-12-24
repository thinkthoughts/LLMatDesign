# RLT-MAT-001B — source-component results 001

**Status: required offline controls PASS; 2 candidate contract divergences reproduced; full integration BLOCKED.** 2026-12-23. Registration commit 6db569dbe8b3579a904ec774503d3fed7d1df482 precedes execution. Harness commit bc622dc2e8ea2f4bc9fe8546a6475c2215fcce91; report commit a5c2e4148d1bbf16dd0b68ccd64aa38792f0d131.

| Evidence | Outcome |
|---|---|
| Source threshold and loop diagnostics | 10 PASS, 4 FAIL |
| Independent verifier fixtures V01–V13 | 13/13 PASS (2 valid accepted, 11 planted corruptions refused) |
| Installed integration / real property prediction | 2 BLOCKED |
| Fresh-copy, same-environment replay | byte-identical JSON, exit 0 |

No live AI, API, network, checkpoint or physical simulation was used. The AST of the actual threshold method and discovery-loop function was executed with scripted proposal/reflection hooks and synthetic structures/property evaluator. These are original source components with fake interfaces, not an installed package run. The independent verifier recomputes the synthetic property lookup and exact decimal decision, and checks evidence correspondence rather than accepting a digest alone.

## Candidate divergences

**MAT-B-F01 (B05/L03): zero target.** The relative-error formula divides by zero. For target and calculated value both 0.0, the Python predicate raises ZeroDivisionError; this also escapes the scripted discovery loop. The proposed contract calls this undefined and requires abstention or an explicit absolute-tolerance policy. Do not silently assume zero is supported by the author. A zero band-gap target can be scientifically meaningful, but supported-domain and error-policy clarification is needed.

**MAT-B-F02 (B04/L04): decimal boundary.** With target 1.0, calculated 1.1, threshold 10 percent, the exact decimal inequality accepts the inclusive boundary. The binary-float implementation returns False; the one-step scripted loop reports failure. This is a discrepancy against the preregistered decimal contract, not yet evidence of a deviation from an author-specified floating-point policy.

Ordinary scripted loop controls (successful after two proposals, exhausted without success, and misleading reflection text) passed. Decision verification refuses fabricated values/decisions, mismatched structures, units, properties, target, evaluator and threshold. The report's four diagnostic FAIL rows correspond to the two distinct issues at two source layers, not four independent upstream defects. All B predicate cases are diagnostic; required ordinary loop and verifier controls passed. The process exit 0 denotes harness control success only, not universal upstream correctness.

Runtime: Python 3.12.16, standard library only. SHA-256:
- audit.py: e4bc21b51df538ce193c8bf01e28673257f2ca247e826fae399bed7c35da15e0
- report.json: 28f2251e3504df73ece2f448d2b9f4c4d024e5ee153b86f00485f216931578de

## Replay

From a clean checkout, run `python3 rlt/001/audit.py > replay.json`. The harness checks exact upstream source blob identities. Compare registered check statuses with the committed report (Python versions may change metadata). An independent environment/reviewer replay is still outstanding. Before upstream publication, reproduce via installed package or obtain maintainer confirmation of the intended target and threshold semantics. No patch is proposed absent that scope decision. Paired calculator-contract source audit: https://github.com/thinkthoughts/MatterTune/tree/rlt-mat-001a/rlt/001 .
