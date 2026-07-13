"""
Simplified prompts for faster analysis with SmolLM
Optimized for speed and small model performance
"""

DOCUMENTATION_PROMPT = """
Document this {language} code:
{code}

Give: What it does, params, returns. Short.
"""

MIGRATION_PROMPT = """
Improve this {language} code:
{code}

Return better code only.
"""

BUG_PROMPT = """
Find bugs in:
{code}

List bugs short.
"""

SECURITY_PROMPT = """
Find security issues in:
{code}

List issues short.
"""

QUALITY_PROMPT = """
Rate 0-100. Code:
{code}
Issues: {issues_count}
Security: {security_count}
Return number only.
"""

SUGGESTION_PROMPT = """
Suggest fixes for:
Issues: {issues}
Security: {security}
List short suggestions.
"""

# Alternative shorter prompts (even faster)
FAST_DOCUMENTATION_PROMPT = """
{language} code:
{code}
Docs?
"""

FAST_BUG_PROMPT = """
Bugs in:
{code}
"""

FAST_SECURITY_PROMPT = """
Security issues:
{code}
"""

FAST_QUALITY_PROMPT = """
Score 0-100:
{code}
"""

# Prompt for code migration (specific to Python)
FLASK_TO_FASTAPI_PROMPT = """
Convert Flask to FastAPI:
{code}

Return FastAPI code only.
"""

# Prompt for adding type hints
ADD_TYPE_HINTS_PROMPT = """
Add type hints to:
{code}

Return code with type hints only.
"""

# Prompt for code explanation
EXPLAIN_CODE_PROMPT = """
Explain this code simply:
{code}

Short explanation.
"""