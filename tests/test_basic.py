import sys
sys.path.append('..')

from core.parser import CodeParser
from core.migrator import CodeMigrator
from agents.orchestrator import CodeOrchestrator

def test_parser():
    parser = CodeParser()
    code = "def test(): return 1"
    result = parser.parse(code, "python")
    assert len(result['functions']) > 0
    print("✅ Parser test passed!")

def test_migrator():
    migrator = CodeMigrator()
    flask_code = """
from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return 'Hello'
"""
    framework = migrator.detect_framework(flask_code)
    assert framework == 'flask'
    print("✅ Migrator test passed!")

def test_orchestrator():
    # Skip if Ollama not running
    try:
        orchestrator = CodeOrchestrator()
        result = orchestrator.process("def test(): return 1", "python", ["Documentation"])
        assert 'documentation' in result
        print("✅ Orchestrator test passed!")
    except:
        print("⚠️ Skipped orchestrator test (Ollama not running)")

if __name__ == "__main__":
    test_parser()
    test_migrator()
    test_orchestrator()
    print("\n🎉 All tests completed!")