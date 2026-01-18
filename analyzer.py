import ast
import os
from visitor import FunctionVisitor
from output import generate_json, generate_mermaid

def analyze_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())
    visitor = FunctionVisitor()
    visitor.visit(tree)
    return visitor.functions

def analyze_directory(path):
    result = {}
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                result.update(analyze_file(file_path))
    return result

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "sample_code"
    data = analyze_directory(target)

    print("\n📄 JSON OUTPUT\n")
    print(generate_json(data))

    print("\n📊 MERMAID GRAPH\n")
    print(generate_mermaid(data))
