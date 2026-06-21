---
name: Custom Agents Registry
description: "Workspace-specific agents for specialized development tasks"
---

# Workspace Agents

## Python Code Generator

**File**: `.github/agents/python-code-generator.agent.md`

**Purpose**: Reads requirements from `requirements.md` and generates well-structured Python code following best practices.

**How to Use**:
1. Define your project requirements in `requirements.md`
2. Run the code generator with: `python tools/codegen.py`
3. Review the generated code in `generated_solution/`

**Features**:
- ✓ Automatic requirements parsing
- ✓ Type hints on all functions
- ✓ Comprehensive docstrings
- ✓ Logging and error handling
- ✓ Unit test generation
- ✓ PEP 8 compliance
- ✓ Configuration management

**Output Structure**:
```
generated_solution/
├── main.py              # Main implementation
├── test_main.py         # Unit tests
├── DOCUMENTATION.md     # Documentation
├── requirements.txt     # Dependencies
├── pyproject.toml       # Project configuration
└── .gitignore          # Git ignore rules
```

**Quick Start**:
```bash
# 1. Edit requirements.md with your needs
# 2. Run the generator
python tools/codegen.py

# 3. Navigate to generated solution
cd generated_solution

# 4. Install dependencies and run tests
pip install -r requirements.txt
python -m pytest test_main.py -v

# 5. Run the solution
python main.py
```

## Security Review

**File**: `.github/agents/security-review.agent.md`

**Purpose**: Performs a structured security review of workspace code, dependencies, and configuration.

**How to Use**:
1. Run the security review agent on the workspace.
2. Review the security summary and issue list.
3. Apply fixes based on recommended actions.

**Features**:
- ✓ Code and dependency security assessment
- ✓ Config and secrets review
- ✓ Actionable remediation guidance
- ✓ Severity-based findings

**Output**:
- Summary of security concerns
- Severity classification for issues
- File-specific findings and remediation suggestions
- Dependency risk recommendations
- Suggested follow-up security checks

## README Documentation

**File**: `.github/agents/readme-documentation.agent.md`

**Purpose**: Generates or improves README.md content for the repository.

**How to Use**:
1. Run the README documentation agent in the workspace.
2. Review the generated README content.
3. Update or refine the file as needed.

**Features**:
- ✓ Project overview and purpose
- ✓ Installation and setup guidance
- ✓ Usage examples and test instructions
- ✓ Contribution and support notes

**Output**:
- A clear, structured `README.md`
- Setup and installation steps
- Usage examples and commands
- Testing and contribution guidance
- Notes on maintainers and support

