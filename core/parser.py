import ast
import re

class CodeParser:
    def parse(self, code, language="python"):
        """Parse code and extract structure"""
        result = {
            "functions": [],
            "classes": [],
            "imports": [],
            "lines": len(code.split('\n'))
        }
        
        if language == "python":
            try:
                tree = ast.parse(code)
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        result["functions"].append({
                            "name": node.name,
                            "line": node.lineno,
                            "args": [arg.arg for arg in node.args.args]
                        })
                    elif isinstance(node, ast.ClassDef):
                        result["classes"].append({
                            "name": node.name,
                            "line": node.lineno
                        })
                    elif isinstance(node, ast.Import):
                        for name in node.names:
                            result["imports"].append(name.name)
                    elif isinstance(node, ast.ImportFrom):
                        result["imports"].append(node.module)
            except:
                pass
        
        return result
    
    def chunk_code(self, code, chunk_size=500):
        """Split code into chunks for RAG"""
        lines = code.split('\n')
        chunks = []
        current = []
        current_size = 0
        
        for line in lines:
            if current_size + len(line) > chunk_size:
                chunks.append('\n'.join(current))
                current = [line]
                current_size = len(line)
            else:
                current.append(line)
                current_size += len(line)
        
        if current:
            chunks.append('\n'.join(current))
        
        return chunks