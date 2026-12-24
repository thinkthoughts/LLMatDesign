# RLT-MAT-001B — VPS replay addendum

Status: cross-machine source-component replay reproduced; external reviewer acceptance and installed-package validation outstanding.

The operator supplied a terminal transcript for the sparse checkout of exact commit bea8252b89d35254834dd8573680e0fa7a6d8379. The transcript records successful completion on Python 3.10.12. The normalized JSON extracted from that transcript is [vps-replay.json](vps-replay.json); unrelated shell output and host identifiers are omitted. The raw transcript is not published. This evidence is operator-reported, not an independently witnessed machine attestation.

Comparison against [report.json](report.json) (development Python 3.12.16): every JSON field other than python was exactly equal, including all 29 case records, source blob identities, harness SHA-256, summary and required_failures. Outcomes: 23 PASS, 4 diagnostic FAIL, 2 BLOCKED, zero required failures.

MAT-B-F01 and MAT-B-F02 each reproduced at the predicate and scripted discovery-loop layers. These are two candidate specification/implementation divergences, rather than four independent defects. The exact decimal boundary policy and the support for zero targets require maintainer clarification. No live model, checkpoint, full installation, physical validation or independent reviewer replay was performed.

The original branch and pinned replay commit are unchanged. This addendum does not upgrade the full project status to accepted.
