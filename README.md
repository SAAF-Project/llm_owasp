# OWASP LLM Audit Agent

A historical model-assisted source-review prototype based on the OWASP LLM Top 10
(2025). Its reports are model proposals, not a security certification.

**Current direction:** prepare consolidation into
[OWASP-top-10-LLM-assessment](https://github.com/SAAF-Project/OWASP-top-10-LLM-assessment),
whose [pipeline repair PR #14](https://github.com/SAAF-Project/OWASP-top-10-LLM-assessment/pull/14)
is still under review. This repository remains intact and is not archived.
[`CONSOLIDATION.md`](CONSOLIDATION.md) records exact revisions, unique work and the
checks required before any migration or removal. The assessment PR's tests do not
validate this repository's runtime.

## Actual runtime and limitations

Python 3.11+ is declared in `pyproject.toml`. The CLI accepts a file, directory or
stdin text, collects source material and control documents, sends them to the
Anthropic API and formats a Markdown report. `-o` writes the selected output path;
otherwise the CLI prints the report. The configured model is a historical default,
not a tested current provider entitlement or recommendation. SDK and build
requirements currently use open version ranges, not a validated installation lock.

- Live execution can disclose collected source/configuration to the provider.
  The collector is not a sandbox or secret-redaction boundary and can omit unreadable
  files or truncate material. A missing target can be interpreted as description text.
- `--dry-run` skips the API call, but still reads the target and returns a hardcoded
  sample report. It does not assess that target and must not be used as a passing gate.
- Model JSON, completeness, source support, budget, output path and human approval
  are not enforced to the standard proposed for the successor pipeline.
- `claude_code.py` contains callable Python wrappers; a function named `slash_audit`
  does not by itself register an installed Claude Code command.

No live provider run, dependency installation or target scan was performed in this
documentation review. Use only approved synthetic material for future probes.
The old `plan.md` describes intended components/checkpoints, including classes and
per-control execution that differ from this legacy implementation. Its roadmap
and existing `audit_report.md` are historical, not current acceptance evidence.

## Evidence and ownership

[`AUDIT-CRITERIA.md`](AUDIT-CRITERIA.md) separates reviewed source behavior from
untested acceptance targets. [`agent.yaml`](agent.yaml) is an unconfirmed metadata
proposal and grants no new execution authority. No tests or CI have been added
merely to declare this legacy implementation ready.

Ellert van der Vecht's original commits and Frank's open [PR #1](https://github.com/SAAF-Project/llm_owasp/pull/1)
are preserved. No license text or accepted current maintainer was found in this
revision. Code/document migration, reuse rights and current ownership remain open.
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
