import ast

class FunctionVisitor(ast.NodeVisitor):
    def __init__(self):
        self.functions = {}
        self.current_function = None

    def visit_FunctionDef(self, node):
        self.current_function = node.name
        self.functions[node.name] = {
            "params": [arg.arg for arg in node.args.args],
            "line": node.lineno,
            "docstring": ast.get_docstring(node),
            "calls": []
        }
        self.generic_visit(node)
        self.current_function = None

    def visit_Call(self, node):
        if self.current_function and isinstance(node.func, ast.Name):
            self.functions[self.current_function]["calls"].append(node.func.id)
        self.generic_visit(node)
