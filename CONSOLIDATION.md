# OWASP consolidation boundary

This is a proposed migration record, not an archive decision or a new SAAF norm.
No source code, control text, report or history was removed or transferred.

## Compared revisions

| Source | Exact revision | Compared subtree |
|---|---|---|
| `llm_owasp` | `c362effbfdf63e210b30d4dd6e2cd60804061a8c` | repository root |
| `llm_owasp` PR #1 | `ef51227c0fa36c3d1eb7a1da6ebc68fec4dd3430` | repository root |
| `OWASP-top-10-LLM-assessment` PR #14 | `cb836712400c5704611dc5d2553efa80ae62ebd3` | `llm-owasp/` |
| `SAAF-Project` default-branch snapshot | `15d8cc943972db78c24ba4d148fcf660adbf8ad3` | `tools/scripts/llm-owasp/` |

Git blob IDs were compared at matching relative paths. Of the 29 tracked legacy
files, the assessment subtree has 10 identical files, 10 different files and 9
absent files. The main subtree has 12 identical files, 6 different files and 11
absent files. The ten identically named external control documents are identical
in both comparisons; this is a content comparison, not a rights assessment.
Matching blobs do not prove API or behavioral compatibility.

## Work that cannot simply be discarded

| Contribution | Finding | Required next step |
|---|---|---|
| Ellert van der Vecht's initial implementation and plan | Original root commits remain in this repository. The successor reorganizes collector, controls, auditor and report interfaces. | Preserve attribution and review cross-repository rights before copying code or archiving. |
| `owasp_llm_audit/claude_code.py` | The two Python wrapper functions are absent at the matching path in both other subtrees. They accept descriptions and expose a report-string API, unlike the successor's path-oriented CLI. | Define an adapter and synthetic compatibility tests or explicitly record the deprecation decision. Do not silently remove the entry points. |
| Frank's PR #1 (`ef51227...`) | Adds single-control selection and a changed model default, with a historical report. The successor independently has `--control`, but the implementation and output interfaces differ. | Compare single-control behavior, invalid IDs, model selection and entry-point compatibility before taking over or closing the PR. Keep original author commits and credit. |
| `audit_report.md` and PR #1 report | Historical reports are not the same as tests or evidence for the repaired successor. | Retain their history; decide access and archival location without copying potentially sensitive findings into a broader repository. |
| Tracked `__pycache__` artifacts | Seven compiled files are absent in the other subtrees. | Treat as generated artifacts during later cleanup; they provide no test or source-provenance proof. |
| Legacy stdin/description and output behavior | The successor uses explicit filesystem targets, source snapshots and incomplete outcomes. It is not a drop-in replacement. | Document or test accepted migration behavior and update callers before retirement. |

## Archive acceptance

Keep this repository and source PR #1 open until unique entry points and behavior
have an accepted destination or explicit retirement decision, rights and attribution
are resolved, callers are updated, and the successor's exact reviewed revision has
passing evidence. A link to an open replacement PR is not an accepted migration.
The original fixed 2026 dashboard cohort must remain fixed after any future archive.
No model/provider assessment or production assurance follows from this comparison.

## 29 November integration follow-up

The original PR #1 commit `ef51227c0fa36c3d1eb7a1da6ebc68fec4dd3430` is a real
ancestor of this integration branch, including its original report and authors.
It was not merged alone because its `--control` path accepted partial IDs
(LLM0/LLM1) and its single-control dry run still printed all ten controls. The
follow-up rejects partial IDs, scopes the preview, labels it synthetic with
nonzero CLI exit, and preserves existing output files. Seven targeted tests
exercise these outcomes without an SDK or provider call. The original default
model stays `claude-sonnet-4-20250514`; PR #1's proposed default change is deferred
to explicit caller selection and provider validation.

The maintained assessment revision `0be957ba18b1d0f69056c8fcc684fceb6b385036`
adds tested report-string and Claude wrapper adapters, stdin/description inputs,
explicit model propagation and exact custom definition loading to the existing
checker. Its 101 synthetic tests and installed-wheel checks are independent of
this legacy suite. Both packages need separate environments; the maintained
package is 0.2.0 and its canonical Markdown/NOT_ASSESSED contract differs from
legacy report formatting. Callers and rights still need acceptance before
retirement; the source code and history remain available here.

Tracked Python bytecode has been removed from the candidate tree and ignored;
all original source and Git history remain. Revert the integration merge with
`git revert -m 1 <merge-commit>` after checking later callers. The pre-change
bundle includes both repository branches and the original PR #1 objects and
was restored and integrity-checked privately. Do not close source PR #1 before
its ancestry and the default branch have been verified after integration.
