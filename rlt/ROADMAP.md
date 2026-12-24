# RLT-MAT-001 — AI-independent materials science

**Status: PROPOSED / not yet executed.** Registered 2026-12-23. Independent research roadmap in the thinkthoughts fork; no upstream endorsement or claimed verification result.

## Objective

Separate AI-assisted proposal generation, written property/physical contracts, executable evaluation, independently checked relationships, and empirical evidence. Independence means an accepted record can be replayed and assessed without access to the originating generative AI service. It does not mean eliminating learned atomistic models, proving their physical accuracy from code, or bypassing provider safeguards.

## Coordinated scope and initial source pins

| Track | Repository | Initial fork main commit |
| --- | --- | --- |
| A: physical and numerical contracts | [MatterTune roadmap](https://github.com/thinkthoughts/MatterTune/blob/rlt-mat-001-roadmap/rlt/ROADMAP.md) | `fea90225656d3c83c3c5eac84b95e6f2d5eece6e` |
| B: independent proposal evaluation | [LLMatDesign roadmap](https://github.com/thinkthoughts/LLMatDesign/blob/rlt-mat-001-roadmap/rlt/ROADMAP.md) | `4532054e6037ea78beed269808b786d981bc1eca` |
| C: reproducible benchmark | [MatDeepLearn roadmap](https://github.com/thinkthoughts/MatDeepLearn/blob/rlt-mat-001-roadmap/rlt/ROADMAP.md) | `214c5cd735f1955ff26560322c43f4f2d0d3cdb6` |

These pins identify the fork baselines, not verified releases. Use separate implementation branches and preserve upstream history. Record changes explicitly. LLMatDesign documents a dependency on Fung-Lab/MatDeepLearn_dev, not the legacy MatDeepLearn repository above; resolve and pin that dependency separately. Do not treat model weights, interfaces, or properties as interchangeable.

## Shared verification protocol

1. Freeze source, dependencies, input structures, model/config/weight hashes (when permitted), random seeds, units, precision, hardware and commands. Capture original license terms separately; do not redistribute restricted model artifacts.
2. Register claim statements, applicability conditions, target property, reference implementation/oracle, finite domain, tolerances and failure/skip criteria before evaluating candidate outputs. A hash establishes identity, not scientific correctness.
3. Use both known-good and deliberately corrupted fixtures. Keep generation, numerical evaluation and independent checking separate. Report PASS, FAIL, UNSUPPORTED, TIMEOUT or BLOCKED for each registered check; never convert a missing result to PASS.
4. For accepted records, preserve raw outputs, checks, logs, manifests and exact provenance. Independent replay must execute checks, not just validate digests. Record reviewer identity and shared dependencies; label shared-implementation comparisons honestly.
5. Formalize small mathematical relationships in Lean/RLT where useful, with explicit assumptions and source correspondence. Distinguish exact theorem, floating-point check, model prediction, reference simulation and experimentally supported observation. No claim of physical truth from kernel acceptance alone.

First scope is offline CPU-sized fixtures, no new foundation-model training, no live LLM or API key required for acceptance, no large downloads unless registered and approved. Use benign ordinary benchmark materials/structures only.

## Track B — LLMatDesign (primary independence demonstration)

Paper: https://arxiv.org/abs/2406.13163

### B1 — Offline proposal and decision replay (paired with A1)
- Inspect `llmatdesign/core/discover.py`, `llmatdesign/core/agent.py`, and `llmatdesign/modules/structure_optimization.py`. The band-gap loop parses model suggestions, modifies structures, evaluates through the agent, reflects and calls a threshold predicate. Freeze a small benign synthetic input and scripted proposal/reflection trace (no live LLM, Materials Project API or inference service).
- Capture input structure identity, action and result structure, evaluator identity/version, property/unit, target, threshold, and decision as separate records. Recompute the decision using an independently written comparator. Do not treat reflection text as evidence.
- Exercise the actual loop and applicable predicate; if the dependency stack cannot be loaded, report the affected integration as BLOCKED. A standalone predicate/formula test is only component evidence.
- The signed source path uses relative absolute error divided by the absolute target in `is_within_threshold`. Register boundary cases, zero/near-zero target policy (undefined relative error at zero; require documented abstention or explicit absolute tolerance), negative targets, NaN/Inf, stale evaluations, wrong units, mismatched structure hashes and tampered decisions. Mark any divergences as findings only after reproduction.
- Include legitimate acceptance/rejection and deliberate corrupted traces. The offline verifier must reject fabricated evidence even when a proposal is syntactically valid. No fabricated real model outputs passed off as scientific results.

### B2 — Real evaluation interface
Pin MatDeepLearn_dev explicitly (the README's actual dependency) and the relevant checkpoint/config if accessible and licensed. Run a small property evaluation and preserve raw structures and results. If using MatterTune instead, implement an explicit adapter and restrict comparisons to shared property definitions; no band-gap/total-energy equivalence is implied.

### B3 — Reciprocal verification
Re-run independently with a different checker or reviewer. Provide manuscript claim, evaluator provenance, source mapping, decision and negative controls in an RLT-RV intake. A real-model prediction is not an experiment. Model-generated proposals can be changed independently of the acceptance procedure.

### Acceptance
B1 requires no live generative AI and includes explicit successful and rejected decision replays; independent component-only tests and integration checks are reported separately. The result does not establish that the original autonomous search can be reproduced without its original model. B2/B3 are staged after offline contract testing.

## Publication gate

The first shareable report is a bounded, independently replayable A1/B1 result, with unsuccessful or unexecuted checks clearly disclosed. Do not open upstream issues or PRs until concrete findings have been reproduced and reviewed. Share only permitted evidence and keep unrelated research out of scope. The roadmap alone is not a result.
