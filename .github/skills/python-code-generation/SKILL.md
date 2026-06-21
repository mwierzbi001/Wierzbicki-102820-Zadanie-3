---
name: python-code-generation
description: "Workflow skill for reading requirements and generating well-structured Python code following best practices. Use when: you have a requirements.md file and need to generate production-ready Python code with type hints, tests, and documentation."
---

# Python Code Generation Skill

Transform requirements into production-ready Python code with automated best practices.

## When to Use

- ✓ You have documented requirements in `requirements.md`
- ✓ You need generated Python code with type hints, docstrings, and tests
- ✓ You want to ensure PEP 8 compliance and professional structure
- ✓ You need to scaffold a new Python project quickly
- ✓ Team needs consistent code structure and documentation

## Prerequisites

- `requirements.md` file in project root with documented requirements
- Python 3.8+ available in workspace
- `tools/codegen.py` tool present (installed via agent setup)

## Workflow

### Phase 1: Requirements Definition (5-10 min)

**Goal**: Document what you want to build

1. **Create/Edit `requirements.md`**:
   ```markdown
   # Project Title
   
   ## Project Overview
   - What the project does
   - Key objectives
   
   ### Functional Requirements
   - Feature 1: description
   - Feature 2: description
   - Feature 3: description
   
   ### Non-Functional Requirements
   - Performance targets
   - Code quality standards
   - Documentation needs
   
   ### Constraints
   - Python version (e.g., >=3.8)
   - Dependencies to avoid
   - Integration points
   ```

2. **Review Requirements**:
   - Ensure each requirement is specific and actionable
   - Verify no ambiguous or vague requirements
   - Check that constraints are clearly stated

### Phase 2: Code Generation (2-5 min)

**Goal**: Automatically generate structured Python solution

1. **Run the Code Generator**:
   ```bash
   python tools/codegen.py
   ```

2. **Review Generator Output**:
   - Check console for success message
   - Verify `generated_solution/` directory created
   - Confirm all files present (main.py, tests, config, docs)

3. **Verify Generated Structure**:
   ```
   generated_solution/
   ├── main.py              ✓ Main implementation
   ├── test_main.py         ✓ Unit tests
   ├── DOCUMENTATION.md     ✓ Auto-generated docs
   ├── requirements.txt     ✓ Dependencies
   ├── pyproject.toml       ✓ Project config
   └── .gitignore          ✓ Git ignore rules
   ```

### Phase 3: Implementation (Varies)

**Goal**: Implement requirement functions and pass tests

1. **Open Generated Solution**:
   ```bash
   cd generated_solution
   pip install -r requirements.txt
   ```

2. **Implement Functions**:
   - Open `main.py`
   - Replace function stubs with actual implementation
   - Maintain type hints and docstrings
   - Follow existing code style

3. **Write Tests**:
   - Open `test_main.py`
   - Add test cases for each requirement
   - Run: `python -m pytest test_main.py -v`
   - Target: >80% code coverage

4. **Verify Quality**:
   ```bash
   # Type checking
   mypy main.py
   
   # Linting
   pylint main.py
   
   # Code formatting
   black main.py
   
   # Run tests
   pytest test_main.py -v --cov
   ```

### Phase 4: Documentation & Commit (5-10 min)

**Goal**: Document changes and commit to repository

1. **Update Documentation**:
   - Review `DOCUMENTATION.md`
   - Add implementation notes
   - Update setup instructions if needed

2. **Commit Solution**:
   ```bash
   cd ..
   git add generated_solution/
   git commit -m "MW-XXX: Implement requirements from requirements.md

   - Generated Python solution with best practices
   - Type hints on all functions
   - Comprehensive docstrings (Google style)
   - Unit tests with >80% coverage
   - PEP 8 compliant code
   - Configuration management via pyproject.toml"
   ```

## Best Practices Applied

### Code Quality
- ✓ **Type Hints**: All functions have complete type annotations
- ✓ **Documentation**: Google-style docstrings on all modules and functions
- ✓ **Error Handling**: Comprehensive try-except blocks
- ✓ **Logging**: Structured logging with `logging` module

### Testing
- ✓ **Unit Tests**: `unittest` framework with test cases
- ✓ **Test Structure**: Follows AAA pattern (Arrange, Act, Assert)
- ✓ **Coverage**: Target >80% code coverage

### Standards
- ✓ **PEP 8**: Strict adherence to Python style guide
- ✓ **Config**: `pyproject.toml` with tool configurations
- ✓ **Dependencies**: Proper `requirements.txt` management
- ✓ **Ignore Rules**: `.gitignore` for Python projects

## Example Workflow

```bash
# 1. Define requirements
# Edit requirements.md with features and constraints

# 2. Generate solution
python tools/codegen.py
# Output: generated_solution/ with all scaffolding

# 3. Install and test
cd generated_solution
pip install -r requirements.txt
pytest test_main.py

# 4. Implement features
# Edit main.py, add implementations
# Add test cases in test_main.py

# 5. Quality checks
mypy main.py      # Type checking
pylint main.py    # Linting
black main.py     # Formatting
pytest --cov      # Coverage report

# 6. Commit
cd ..
git add generated_solution/
git commit -m "MW-XXX: Feature implementation"
```

## Quality Checklist

Before committing, verify:

- [ ] All requirements have corresponding implementations
- [ ] Type hints present on all functions
- [ ] Docstrings follow Google style guide
- [ ] All tests pass: `pytest -v`
- [ ] Code coverage >80%: `pytest --cov`
- [ ] No linting issues: `pylint main.py`
- [ ] Code formatted: `black main.py`
- [ ] Type checking passes: `mypy main.py`
- [ ] Documentation updated: `DOCUMENTATION.md`
- [ ] Commit message includes JIRA ID and description

## Troubleshooting

### Issue: `requirements.md` not found
- **Solution**: Create `requirements.md` in project root with required sections

### Issue: `ModuleNotFoundError: No module named 'pytest'`
- **Solution**: Install dependencies: `pip install -r generated_solution/requirements.txt`

### Issue: Type checking failures
- **Solution**: Add type hints to function parameters and return values
- **Example**: `def process_data(items: List[str]) -> Dict[str, int]:`

### Issue: Low code coverage
- **Solution**: Add more test cases covering edge cases and error paths

## Next Steps After Generation

1. **Customize Generator** (if needed):
   - Edit `tools/codegen.py` to adjust templates
   - Modify `.github/agents/python-code-generator.agent.md` to change behavior

2. **Extend with CI/CD**:
   - Add GitHub Actions workflow for automated testing
   - Configure pre-commit hooks for code quality

3. **Team Documentation**:
   - Update team wiki with this workflow
   - Create issue templates referencing this skill

## Files and Tools

| File | Purpose |
|------|---------|
| `requirements.md` | Input: Project requirements |
| `tools/codegen.py` | Tool: Code generator executable |
| `generated_solution/main.py` | Output: Main implementation |
| `generated_solution/test_main.py` | Output: Unit tests |
| `generated_solution/DOCUMENTATION.md` | Output: Generated docs |
| `.github/agents/python-code-generator.agent.md` | Agent: Controls generation |

## Related Customizations

- **Agent**: `Python Code Generator` - Automated code generation
- **Instruction**: Create `.github/instructions/python.instructions.md` for Python-specific guidelines
- **Hook**: Create pre-commit hook for automated testing and formatting
