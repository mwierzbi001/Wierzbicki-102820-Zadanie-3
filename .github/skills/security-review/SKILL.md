---
name: security-review
description: "Workflow skill for performing secure code and architecture review in the workspace. Use when: you need a structured security assessment of code, dependencies, configuration, and threat vectors."
---

# Security Review Skill

Perform a structured security assessment of the repository, identify vulnerabilities, and recommend fixes.

## When to Use

- ✓ You need a security review of code, configuration, and dependencies
- ✓ You want to identify insecure patterns, bad practices, and attack surfaces
- ✓ You need recommendations for improving authentication, authorization, input handling, and secrets management
- ✓ You want a concise, actionable security summary

## Prerequisites

- Repository workspace accessible
- Codebase present in the workspace
- Optional: existing dependency manifest files like `requirements.txt`, `pyproject.toml`

## Workflow

### Phase 1: Discovery

1. Review repository structure and key files:
   - `pyproject.toml`
   - `requirements.txt`
   - `README.md`
   - application modules
   - CI/CD config if present

2. Identify security-sensitive areas:
   - input validation and parsing
   - authentication and authorization logic
   - dependency and package management
   - logging, error handling, and secrets

### Phase 2: Analysis

1. Examine code for common security issues:
   - unsanitized input
   - insecure deserialization
   - weak cryptography or missing encryption
   - insecure default config
   - improper exception handling

2. Review dependencies for known vulnerabilities and outdated packages.

3. Verify secure development practices:
   - least privilege
   - safe file handling
   - secure transport assumptions
   - no sensitive data in source

### Phase 3: Reporting

1. Summarize findings clearly:
   - high, medium, low severity issues
   - specific files and line references when possible
   - remediation suggestions

2. Provide next steps:
   - fix code bugs
   - tighten configuration
   - add automated security checks
   - update dependencies

## Best Practices Applied

- ✓ Focus on code, configuration, and dependency security
- ✓ Recommend concrete remediation steps
- ✓ Keep findings actionable and concise
- ✓ Preserve developer workflow compatibility

## Output

The security review output should include:

- Summary of key security concerns
- Severity categorization (high/medium/low)
- File-specific findings and remediation guidance
- Dependency risk and upgrade suggestions
- Recommended security checks or tools
