# OWASP LLM Audit Agent

A historical model-assisted source-review prototype based on the OWASP LLM Top 10
(2025). Its reports are model proposals, not a security certification.

**Current direction:** prepare consolidation into
[OWASP-top-10-LLM-assessment](https://github.com/SAAF-Project/OWASP-top-10-LLM-assessment),
whose [pipeline and compatibility PR #14](https://github.com/SAAF-Project/OWASP-top-10-LLM-assessment/pull/14)
contains the maintained checker and tested 0.2.0 compatibility adapter.
This repository remains a historical implementation and is not archived.
Use the assessment package in its own environment for maintained development;
its source-review results are distinct from black-box testing.
[`CONSOLIDATION.md`](CONSOLIDATION.md) records exact revisions, unique work and the
checks required before any migration or removal. The assessment PR's tests do not
validate this repository's runtime.

## Actual runtime and limitations

Python 3.11+ is declared in `pyproject.toml`. The CLI accepts a file, directory or
stdin text, collects source material and control documents, sends them to the
Anthropic API and formats a Markdown report. `-o` creates a new output file and
refuses an existing path;
otherwise the CLI prints the report. The configured model is a historical default,
not a tested current provider entitlement or recommendation. SDK and build
requirements currently use open version ranges, not a validated installation lock.

- Live execution can disclose collected source/configuration to the provider.
  The collector is not a sandbox or secret-redaction boundary and can omit unreadable
  files or truncate material. A missing target can be interpreted as description text.
- `--dry-run` skips the API call, but still reads the target and returns a hardcoded
  sample report, explicitly labelled SYNTHETIC PREVIEW. It now returns CLI exit 3
  and limits a single-control preview to that exact control. It does not assess
  the target and must not be used as a passing gate.
- Model JSON, completeness, source support, budget, output path and human approval
  are not enforced to the standard proposed for the successor pipeline.
- `claude_code.py` contains callable Python wrappers; a function named `slash_audit`
  does not by itself register an installed Claude Code command.

Seven narrow synthetic regression tests exercise the original single-control
contribution, previews, CLI stdin and preservation of existing outputs. They
replace the SDK constructor with a failing stub and require only Python's standard
library; they do not establish a real provider installation or source assessment.
No live provider or real target data was used. Use approved synthetic material.
The old `plan.md` describes intended components/checkpoints, including classes and
per-control execution that differ from this legacy implementation. Its roadmap
and existing `audit_report.md` are historical, not current acceptance evidence.

## Evidence and ownership

[`AUDIT-CRITERIA.md`](AUDIT-CRITERIA.md) separates reviewed source behavior from
untested acceptance targets. [`agent.yaml`](agent.yaml) is an unconfirmed metadata
proposal and grants no new execution authority. Run the limited regression suite
with `python -m unittest discover -s tests -v`; PR CI runs it on Python 3.11/3.12
with pinned Actions and read-only permissions. Passing it does not make this
legacy runtime pilot-ready or close the input/model/approval gaps above.

Ellert van der Vecht's original commits and Frank's original [PR #1](https://github.com/SAAF-Project/llm_owasp/pull/1)
are preserved in this integration branch through the original commit
`ef51227c0fa36c3d1eb7a1da6ebc68fec4dd3430`. Source PR #1 is not closed before
its descendant is integrated and verified. SAAF uses the [MIT licence](LICENSE) for its original work. See [coverage and exceptions](NOTICE.md) for the contributions covered here. Other authors retain their rights.
Migration and current maintenance ownership remain open.
The organization security policy is inherited. Do not publish private findings or
real audit inputs in public repository discussions.

## Architecture

```mermaid
graph TD
    subgraph "Entry Points"
        CLI["cli.py<br/>python -m owasp_llm_audit &lt;path&gt;"]
        SLASH["claude_code.py<br/>slash_audit wrapper (not registered)"]
        SUB["claude_code.py<br/>Subagent dispatch"]
    end

    subgraph "Core Pipeline"
        COLLECT["collector.py<br/>Reads & normalizes input"]
        CONTROLS["controls.py<br/>Loads OWASP docs/"]
        AUDITOR["auditor.py<br/>Builds prompt, calls Claude API"]
        REPORT["report.py<br/>Formats scored markdown report"]
    end

    subgraph "Inputs"
        DIR["Agent codebase<br/>(directory)"]
        FILE["Config / CLAUDE.md<br/>(file)"]
        DESC["Architecture description<br/>(text/doc)"]
    end

    subgraph "Knowledge Base"
        DOCS["docs/<br/>LLM01–LLM10 .md files"]
    end

    subgraph "Output"
        MD["audit_report.md<br/>Pass/Fail/Warn/N-A per control<br/>+ findings + remediation"]
    end

    CLI --> COLLECT
    SLASH --> COLLECT
    SUB --> COLLECT

    DIR --> COLLECT
    FILE --> COLLECT
    DESC --> COLLECT

    COLLECT --> AUDITOR
    DOCS --> CONTROLS
    CONTROLS --> AUDITOR
    AUDITOR -->|Claude API| REPORT
    REPORT --> MD
```

## Compatibility and contributor note

The maintained assessment package retains report-string `run_audit`,
`claude_code.slash_audit` and `subagent_audit`, descriptions/stdin, exact control
selection and explicit custom control definitions. See its
[commit-bound contract](https://github.com/SAAF-Project/OWASP-top-10-LLM-assessment/blob/0be957ba18b1d0f69056c8fcc684fceb6b385036/docs/owasp-consolidation.md).
The two packages previously shared a name/version but differed in behaviour; do
not install both in one environment. Follow the contract when updating callers;
the maintained Markdown/NOT_ASSESSED result is not byte-for-byte legacy output.

Thank you for your contribution. In preparation for the SAAF symposium on
8 December 2026, we are completing the quality standards and checking related
implementations. This follow-up was prepared without prior individual
coordination and preserves the original source PR's commits, report and authors.
The necessary exception to merging PR #1 first is recorded in `CONSOLIDATION.md`: its
control-prefix selection and single-control preview needed corrections together.
The consolidation does not change licence terms, ownership or provider entitlements.
