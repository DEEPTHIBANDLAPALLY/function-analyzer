import json

def generate_json(data):
    return json.dumps({"functions": data}, indent=2)

def generate_mermaid(data):
    lines = ["graph TD"]
    for func, info in data.items():
        for call in info["calls"]:
            lines.append(f"  {func} --> {call}")
    return "\n".join(lines)
