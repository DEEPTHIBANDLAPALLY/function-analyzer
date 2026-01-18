# Function Analyzer

## Overview
Function Analyzer is a Python-based **static code analysis tool** that uses the built-in `ast` (Abstract Syntax Tree) module to analyze Python source code **without executing it**.  
The tool focuses on **function-level intelligence**, extracting useful structural and relational information from codebases.

This project was built to demonstrate a clear understanding of **AST traversal** and **static analysis concepts**.

---

## Features
- Extracts function names
- Extracts function parameters
- Captures line numbers
- Reads function docstrings (if available)
- Detects function call relationships
- Generates:
  - Structured **JSON output**
  - **Mermaid call graphs**

---

## Why This Project
Instead of building a broad analyzer, this project intentionally focuses on **one core aspect** — function analysis — and implements it **correctly and clearly**.  
This approach helps in deeply understanding how static code analyzers work internally.

---

## How It Works
1. Parses Python source files using `ast.parse`
2. Traverses the AST using `ast.NodeVisitor`
3. Identifies function definitions (`FunctionDef`)
4. Tracks function calls (`Call`)
5. Outputs extracted insights in JSON and Mermaid formats

---

## Project Structure
```text
function-analyzer/
├── analyzer.py        # Main entry point
├── visitor.py         # AST traversal logic
├── output.py          # JSON & Mermaid generation
├── sample_code/
│   └── example.py     # Sample Python file
└── README.md
