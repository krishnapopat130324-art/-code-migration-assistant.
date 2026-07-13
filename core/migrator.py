import re

class CodeMigrator:
    def detect_framework(self, code):
        """Detect framework from code"""
        if 'from flask import' in code or '@app.route' in code:
            return 'flask'
        elif 'from fastapi import' in code or '@app.get' in code:
            return 'fastapi'
        elif 'from django' in code:
            return 'django'
        return 'unknown'
    
    def migrate_flask_to_fastapi(self, code):
        """Simple Flask to FastAPI conversion"""
        # Replace decorators
        code = code.replace('@app.route', '@app.get')
        code = code.replace('render_template', 'JSONResponse')
        
        # Add imports
        if 'from fastapi import' not in code:
            code = 'from fastapi import FastAPI, JSONResponse\n' + code
        
        # Replace return statements
        code = re.sub(r'return render_template\([^)]+\)', 'return JSONResponse({"message": "Success"})', code)
        
        return code
    
    def migrate(self, code, from_framework=None, to_framework="fastapi"):
        """Main migration function"""
        if from_framework is None:
            from_framework = self.detect_framework(code)
        
        if from_framework == "flask" and to_framework == "fastapi":
            return self.migrate_flask_to_fastapi(code)
        
        return code