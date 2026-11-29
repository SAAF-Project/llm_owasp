# Legacy OWASP review criteria

This repository is a legacy prototype pending consolidation. The following IDs
record its review boundaries; no new SAAF norm is established. Evidence in the
successor repository must not be presented as test coverage of this code.

| ID | Criterion | Current evidence / status |
|---|---|---|
| LOW-01 `[code]` | Missing, empty, unreadable or truncated input cannot produce an ordinary successful assessment. | Not satisfied by source inspection: collection can fall back to description text, skip reads or truncate. Not covered by the narrow single-control regression suite. |
| LOW-02 `[code]` | Missing controls, malformed/incomplete model JSON and unsupported verdicts remain not assessed. | Not established: missing control files become text placeholders; model output uses loose JSON parsing. |
| LOW-03 `[code]` | Synthetic output is distinguishable from target assessment. | `--dry-run` is labelled SYNTHETIC PREVIEW, selects only the requested control and exits 3; `tests/test_legacy_contract.py` verifies it. Live incomplete-result handling is still unverified. |
| LOW-04 `[code]` | File scope, secret disclosure, provider budget, output location and approval are enforced. | Existing output is now preserved with exclusive creation; scope, secrets, spend and approval remain unestablished. `agent.yaml` is descriptive. |
| LOW-05 `[llm]` | Findings are supported by selected source passages and match the selected controls. | Not assessed; no fixed evaluation set, provider probe or independent finding review was performed. Historical reports are insufficient. |
| LOW-06 `[review]` | Consolidation preserves unique code, authors, rights and supported entry points. | Versioned comparison in `CONSOLIDATION.md`; maintained wrapper compatibility is tested in assessment PR #14; rights and accepted ownership remain pending. |

Current evidence includes the commit-bound comparison and seven synthetic
regressions for exact control IDs, scoped previews, retained model defaults,
stdin and output preservation. These use an SDK stub, not a live provider. CI
results bind those limited checks to the candidate revision; they do not establish
the broader source/response/input/approval boundaries. Retirement remains a
separate decision.
