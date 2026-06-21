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
