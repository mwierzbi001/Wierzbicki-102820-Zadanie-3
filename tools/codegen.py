#!/usr/bin/env python3
"""
Python Code Generator Tool

Reads requirements from requirements.md and generates well-structured Python code
following best practices including type hints, docstrings, logging, error handling,
and unit tests.
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime


class RequirementsParser:
    """Parse and extract requirements from markdown file."""

    def __init__(self, filepath: str) -> None:
        """Initialize parser with requirements file path.
        
        Args:
            filepath: Path to requirements.md file
        """
        self.filepath = Path(filepath)
        self.content = ""
        self.parsed_requirements: Dict[str, Any] = {}

    def read_file(self) -> bool:
        """Read requirements file.
        
        Returns:
            True if file read successfully, False otherwise
        """
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                self.content = f.read()
            return True
        except FileNotFoundError:
            print(f"Error: Requirements file not found at {self.filepath}")
            return False
        except Exception as e:
            print(f"Error reading file: {e}")
            return False

    def parse(self) -> Dict[str, Any]:
        """Parse requirements from markdown content.
        
        Returns:
            Dictionary containing parsed requirements
        """
        if not self.content:
            return {}

        requirements = {
            'title': self._extract_title(),
            'overview': self._extract_section('Project Overview'),
            'functional': self._extract_section('Functional Requirements'),
            'non_functional': self._extract_section('Non-Functional Requirements'),
            'constraints': self._extract_section('Constraints'),
        }

        self.parsed_requirements = requirements
        return requirements

    def _extract_title(self) -> str:
        """Extract main title from markdown.
        
        Returns:
            Title string
        """
        match = re.search(r'^# (.+)$', self.content, re.MULTILINE)
        return match.group(1) if match else "Untitled Project"

    def _extract_section(self, section_name: str) -> List[str]:
        """Extract content from a specific section.
        
        Args:
            section_name: Name of section to extract
            
        Returns:
            List of items in the section
        """
        pattern = rf'### {section_name}\n(.*?)(?:###|$)'
        match = re.search(pattern, self.content, re.DOTALL)
        if not match:
            return []

        content = match.group(1)
        items = [
            line.strip().lstrip('- ').strip()
            for line in content.split('\n')
            if line.strip().startswith('-')
        ]
        return items


class CodeGenerator:
    """Generate Python code from requirements."""

    def __init__(self, requirements: Dict[str, Any], output_dir: str = "./generated_solution") -> None:
        """Initialize generator with parsed requirements.
        
        Args:
            requirements: Dictionary of parsed requirements
            output_dir: Directory to generate solution in
        """
        self.requirements = requirements
        self.output_dir = Path(output_dir)

    def generate(self) -> bool:
        """Generate complete solution.
        
        Returns:
            True if generation successful, False otherwise
        """
        try:
            self.output_dir.mkdir(exist_ok=True)
            
            # Generate main module
            self._generate_main_module()
            
            # Generate tests
            self._generate_tests()
            
            # Generate documentation
            self._generate_documentation()
            
            # Generate configuration
            self._generate_config()
            
            print(f"✓ Solution generated in {self.output_dir}")
            return True
        except Exception as e:
            print(f"Error generating code: {e}")
            return False

    def _generate_main_module(self) -> None:
        """Generate main Python module with best practices."""
        module_content = self._create_module_template()
        
        # Add functional implementations
        for i, requirement in enumerate(
            self.requirements.get('functional', []), 1
        ):
            module_content += self._create_function_stub(requirement, i)

        main_file = self.output_dir / "main.py"
        with open(main_file, 'w', encoding='utf-8') as f:
            f.write(module_content)

    def _create_module_template(self) -> str:
        """Create module template with best practices.
        
        Returns:
            Module template string
        """
        return f'''#!/usr/bin/env python3
"""
{self.requirements.get('title', 'Project')}

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

from typing import Any, Optional
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Solution:
    """Main solution class implementing requirements."""

    def __init__(self) -> None:
        """Initialize solution."""
        logger.info("Solution initialized")


def main() -> int:
    """Main entry point.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    try:
        solution = Solution()
        logger.info("Solution execution completed")
        return 0
    except Exception as e:
        logger.error(f"Execution failed: {{e}}")
        return 1


if __name__ == "__main__":
    exit(main())
'''

    def _create_function_stub(self, requirement: str, index: int) -> str:
        """Create function stub for requirement.
        
        Args:
            requirement: Requirement description
            index: Function index
            
        Returns:
            Function stub string
        """
        func_name = f"requirement_{index}".lower()
        return f'''

def {func_name}() -> None:
    """
    {requirement}
    
    TODO: Implement this requirement
    """
    pass
'''

    def _generate_tests(self) -> None:
        """Generate test file with best practices."""
        test_content = f'''#!/usr/bin/env python3
"""
Test suite for {self.requirements.get('title', 'Project')}

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

import unittest
from main import Solution


class TestSolution(unittest.TestCase):
    """Test cases for solution."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        self.solution = Solution()

    def test_initialization(self) -> None:
        """Test solution initialization."""
        self.assertIsNotNone(self.solution)

    def test_placeholder(self) -> None:
        """Placeholder test - add real tests here."""
        pass


if __name__ == "__main__":
    unittest.main()
'''
        test_file = self.output_dir / "test_main.py"
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_content)

    def _generate_documentation(self) -> None:
        """Generate documentation file."""
        requirements = self.requirements
        doc_content = f'''# {requirements.get('title', 'Solution')} - Documentation

## Overview
{requirements.get('overview', ['No overview provided'])[0] if requirements.get('overview') else 'No overview provided'}

## Functional Requirements
{self._format_list(requirements.get('functional', []))}

## Non-Functional Requirements
{self._format_list(requirements.get('non_functional', []))}

## Constraints
{self._format_list(requirements.get('constraints', []))}

## Best Practices Applied
- ✓ Type hints for all functions
- ✓ Comprehensive docstrings
- ✓ Logging for debugging
- ✓ Error handling with try-except
- ✓ Unit tests included
- ✓ Configuration management
- ✓ PEP 8 compliant code
- ✓ Modular architecture

## Setup Instructions
1. Install dependencies: `pip install -r requirements.txt`
2. Run tests: `python -m pytest test_main.py`
3. Execute: `python main.py`

## Future Improvements
- Add more comprehensive tests
- Implement all requirements
- Add performance optimizations
- Create API documentation
'''
        doc_file = self.output_dir / "DOCUMENTATION.md"
        with open(doc_file, 'w', encoding='utf-8') as f:
            f.write(doc_content)

    def _generate_config(self) -> None:
        """Generate configuration files."""
        # Generate requirements.txt
        requirements_txt = self.output_dir / "requirements.txt"
        with open(requirements_txt, 'w', encoding='utf-8') as f:
            f.write("""# Project Dependencies
pytest>=7.0.0
pytest-cov>=3.0.0
pylint>=2.0.0
black>=22.0.0
mypy>=0.900
""")

        # Generate .gitignore
        gitignore = self.output_dir / ".gitignore"
        with open(gitignore, 'w', encoding='utf-8') as f:
            f.write("""__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
.pytest_cache/
.coverage
htmlcov/
.mypy_cache/
.venv/
venv/
""")

        # Generate pyproject.toml
        pyproject = self.output_dir / "pyproject.toml"
        with open(pyproject, 'w', encoding='utf-8') as f:
            f.write("""[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "solution"
version = "0.1.0"
description = "Generated solution following best practices"
requires-python = ">=3.8"

[tool.black]
line-length = 88

[tool.mypy]
python_version = "3.8"
warn_return_any = true
warn_unused_configs = true

[tool.pylint]
max-line-length = 88
""")

    def _format_list(self, items: List[str]) -> str:
        """Format list for markdown output.
        
        Args:
            items: List of items
            
        Returns:
            Formatted markdown list
        """
        if not items:
            return "- No items specified"
        return "\n".join(f"- {item}" for item in items)


def main() -> int:
    """Main entry point.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    print("=" * 60)
    print("Python Code Generation Tool")
    print("=" * 60)

    # Check if requirements.md exists
    requirements_file = Path("requirements.md")
    if not requirements_file.exists():
        print("\nError: requirements.md not found in current directory")
        print("Please create requirements.md with your project requirements")
        return 1

    # Step 1: Read requirements
    print("\n[Step 1] Reading requirements...")
    parser = RequirementsParser(str(requirements_file))
    if not parser.read_file():
        return 1
    print("✓ Requirements file read")

    # Step 2: Parse requirements
    print("\n[Step 2] Parsing requirements...")
    requirements = parser.parse()
    
    print(f"Title: {requirements.get('title', 'N/A')}")
    print(f"Functional Requirements: {len(requirements.get('functional', []))}")
    print(f"Non-Functional Requirements: {len(requirements.get('non_functional', []))}")
    print(f"Constraints: {len(requirements.get('constraints', []))}")

    # Step 3: Generate code
    print("\n[Step 3] Generating code...")
    generator = CodeGenerator(requirements)
    if not generator.generate():
        return 1

    # Step 4: Summary
    print("\n[Step 4] Summary")
    print("-" * 60)
    print(f"✓ Solution generated successfully!")
    print(f"✓ Output directory: generated_solution/")
    print(f"✓ Generated files:")
    print(f"  - main.py (main implementation)")
    print(f"  - test_main.py (unit tests)")
    print(f"  - DOCUMENTATION.md (documentation)")
    print(f"  - requirements.txt (dependencies)")
    print(f"  - pyproject.toml (project config)")
    print(f"  - .gitignore (git configuration)")
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
