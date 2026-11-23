# Legacy OWASP review criteria

This repository is a legacy prototype pending consolidation. The following IDs
record its review boundaries; no new SAAF norm is established. Evidence in the
successor repository must not be presented as test coverage of this code.

| ID | Criterion | Current evidence / status |
|---|---|---|
| LOW-01 `[code]` | Missing, empty, unreadable or truncated input cannot produce an ordinary successful assessment. | Not satisfied by source inspection: collection can fall back to description text, skip reads or truncate. No runtime regression suite in this repo. |
| LOW-02 `[code]` | Missing controls, malformed/incomplete model JSON and unsupported verdicts remain not assessed. | Not established: missing control files become text placeholders; model output uses loose JSON parsing. |
| LOW-03 `[code]` | Synthetic output is distinguishable from target assessment. | `--dry-run` returns `DRY_RUN_RESULT` after reading input. It is documented here as a sample, but the runtime does not provide the successor's incomplete exit/result contract. |
| LOW-04 `[code]` | File scope, secret disclosure, provider budget, output location and approval are enforced. | Not established by this code. `agent.yaml` describes proposed boundaries, not implemented enforcement. |
| LOW-05 `[llm]` | Findings are supported by selected source passages and match the selected controls. | Not assessed; no fixed evaluation set, provider probe or independent finding review was performed. Historical reports are insufficient. |
| LOW-06 `[review]` | Consolidation preserves unique code, authors, rights and supported entry points. | Versioned comparison in `CONSOLIDATION.md`; wrapper compatibility, rights and acceptance remain pending. |

Current evidence is a read-only source/blob comparison at the revisions recorded
in `CONSOLIDATION.md`, with metadata validation only. No new runtime test, CI run,
provider call, sandbox guarantee or security certification is claimed. Repair work
is proposed in the assessment repository; retirement here remains a separate decision.
