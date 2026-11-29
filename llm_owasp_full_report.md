# OWASP LLM Top 10 Audit Report

**Target:** `..`
**Date:** 2026-04-21 12:18 UTC

## Summary

This OWASP LLM audit tool demonstrates moderate security posture with several important weaknesses. As an agent that processes user-supplied content and calls external APIs, it faces typical prompt injection and data handling risks. The tool lacks input sanitization, sends potentially sensitive file content to Claude API without redaction, and doesn't validate LLM output strictly. However, it has limited agency (read-only operations) and minimal supply chain exposure. Key improvements needed include content sanitization, secrets detection, and output validation.

## Scorecard

| Control | Name | Status |
|---------|------|--------|
| LLM01 | Prompt Injection | **WARN** |
| LLM02 | Sensitive Information Disclosure | **WARN** |
| LLM03 | Supply Chain | **PASS** |
| LLM04 | Data and Model Poisoning | **N/A** |
| LLM05 | Improper Output Handling | **WARN** |
| LLM06 | Excessive Agency | **PASS** |
| LLM07 | System Prompt Leakage | **PASS** |
| LLM08 | Vector and Embedding Weaknesses | **N/A** |
| LLM09 | Misinformation | **WARN** |
| LLM10 | Unbounded Consumption | **WARN** |

**Results:** 3 Pass, 0 Fail, 5 Warn, 2 N/A

---

## Detailed Findings

### LLM01: Prompt Injection — **WARN**

**Findings:**
- User-supplied file content from collector.py is embedded directly into audit prompts without sanitization
- Malicious content in audited codebases could manipulate the audit agent's behavior and conclusions
- No input filtering, content armoring, or prompt isolation mechanisms are implemented
- The system prompt and user content are concatenated without clear delimiters

**Remediation:**
- Implement content sanitization in collector.py before embedding in prompts
- Add prompt armoring with clear delimiters between instructions and user-supplied content
- Consider a two-pass approach: sanitize potentially malicious content first, then audit
- Implement input filtering to detect and handle potential injection attempts

---

### LLM02: Sensitive Information Disclosure — **WARN**

**Findings:**
- The collector reads .env.example files and could inadvertently process files containing secrets
- All collected file content is transmitted to Claude API without redaction of sensitive data
- No pattern matching or detection for API keys, tokens, credentials, or PII before transmission
- File collection is not scoped to exclude known sensitive file patterns

**Remediation:**
- Implement a secrets scanner in collector.py to detect and redact common credential patterns
- Exclude sensitive file patterns (.env*, credentials, keys) from collection by default
- Add warning messages when potentially sensitive files are detected
- Implement pattern-based redaction for API keys, tokens, and other secrets before API calls

---

### LLM03: Supply Chain — **PASS**

**Findings:**
- Minimal dependency footprint with only the anthropic SDK as external dependency
- Uses pyproject.toml with properly specified version constraints
- No pre-trained models, LoRA adapters, or complex ML pipelines that could introduce supply chain risks
- OWASP control definitions are static local files under version control

---

### LLM04: Data and Model Poisoning — **N/A**

**Findings:**
- This tool does not train, fine-tune, or modify any models
- Uses Claude API as-a-service without local model deployment
- OWASP control definitions are static, version-controlled files not subject to poisoning

---

### LLM05: Improper Output Handling — **WARN**

**Findings:**
- LLM response is parsed as JSON without strict schema validation against expected structure
- JSON parsing failures result in unhandled exceptions that crash the application
- Report output file path is not validated or sanitized before writing to disk
- No verification that LLM response conforms to expected audit report format

**Remediation:**
- Implement JSON schema validation for audit response structure
- Add graceful error handling for malformed or incomplete LLM responses
- Validate and sanitize output file paths to prevent directory traversal
- Add format verification to ensure LLM response contains required audit fields

---

### LLM06: Excessive Agency — **PASS**

**Findings:**
- Tool has minimal agency - only reads files and writes a single audit report
- No database connections, network calls beyond Claude API, or shell command execution
- No ability to modify the audited codebase or external systems
- Operates in read-only mode with limited write permissions only for report generation

---

### LLM07: System Prompt Leakage — **PASS**

**Findings:**
- System prompt contains no secrets, credentials, or sensitive operational parameters
- System prompt is visible in source code as this is an open-source tool
- No security-through-obscurity approach - prompt transparency is intentional
- Prompt leakage would not compromise system security or reveal sensitive information

---

### LLM08: Vector and Embedding Weaknesses — **N/A**

**Findings:**
- No RAG implementation, vector databases, or embedding pipelines are used
- OWASP control definitions are loaded and processed as plain text files
- No vector storage or retrieval mechanisms that could be subject to embedding attacks

---

### LLM09: Misinformation — **WARN**

**Findings:**
- Audit findings are entirely LLM-generated without cross-verification or validation
- No confidence scoring or uncertainty quantification for individual assessments
- Users may treat AI-generated audit reports as authoritative without independent verification
- No disclaimer or warning about the limitations of AI-generated security assessments

**Remediation:**
- Add prominent disclaimer that findings are AI-generated and require human verification
- Implement confidence scoring for each control assessment
- Consider multi-pass auditing with different prompts to cross-check findings
- Add recommendations for manual verification of critical findings

---

### LLM10: Unbounded Consumption — **WARN**

**Findings:**
- No token budget estimation or cost calculation before making API calls
- Large codebases could generate very expensive prompts without user awareness
- MAX_TOTAL_SIZE limit (500K chars) exists but no token-based consumption controls
- No rate limiting or usage throttling mechanisms implemented

**Remediation:**
- Add token estimation and cost preview before executing audits
- Implement --max-tokens flag to allow user-defined budget limits
- Add warnings when collected material exceeds reasonable token thresholds
- Consider implementing request rate limiting for production use

---
