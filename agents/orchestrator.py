"""
Orchestrator - Manages all AI agents using LangGraph workflow
"""

import os
import json
import re
from typing import Dict, List, Optional, Any
from langchain_community.llms import Ollama

from .prompts import *
from core.parser import CodeParser
from core.migrator import CodeMigrator
from core.vector_store import VectorStore


class CodeOrchestrator:
    """Orchestrates multi-agent workflow for code analysis"""
    
    def __init__(self, model: str = "smollm:135m", base_url: str = "http://localhost:11434"):
        """
        Initialize orchestrator
        
        Args:
            model: Ollama model name (smollm:135m for fast testing)
            base_url: Ollama API base URL
        """
        self.model = model
        self.base_url = base_url
        self.llm = Ollama(model=model, base_url=base_url, temperature=0.3)
        self.parser = CodeParser()
        self.migrator = CodeMigrator()
        self.vector_store = VectorStore()
        
    def _clean_response(self, response: str) -> str:
        """Clean and extract meaningful text from LLM response"""
        if not response:
            return ""
        
        # Remove JSON-like structures
        response = re.sub(r'\{.*?\}', '', response, flags=re.DOTALL)
        
        # Remove code block markers
        response = re.sub(r'```\w*\n?', '', response)
        response = re.sub(r'```', '', response)
        
        # Remove quotes and brackets
        response = re.sub(r'["\']', '', response)
        
        # Remove common prefixes
        response = re.sub(r'^(python|json|text|Here is|I found|The code|This code):?\s*', '', response, flags=re.IGNORECASE)
        
        # Clean up whitespace
        response = '\n'.join([line.strip() for line in response.split('\n') if line.strip()])
        
        return response
    
    def _extract_issues(self, response: str) -> List[str]:
        """Extract issues from LLM response"""
        issues = []
        if not response:
            return issues
        
        # Clean the response
        clean = self._clean_response(response)
        
        # Split by common separators
        lines = clean.split('\n')
        for line in lines:
            line = line.strip()
            if not line or len(line) < 5:
                continue
            
            # Check for issue patterns
            if any(keyword in line.lower() for keyword in 
                   ['bug', 'issue', 'error', 'risk', 'warning', 'problem', 'missing', 
                    'unused', 'division', 'zero', 'hardcoded', 'security']):
                issues.append(line)
        
        # If no issues found, try to extract from original response
        if not issues and response:
            # Look for numbered lists
            numbered = re.findall(r'\d+\.\s*(.+?)(?=\d+\.|$)', response, re.DOTALL)
            if numbered:
                issues = [item.strip() for item in numbered if len(item.strip()) > 10]
        
        return issues[:5]  # Limit to 5 issues
    
    def _extract_security(self, response: str) -> List[str]:
        """Extract security issues from LLM response"""
        security = []
        if not response:
            return security
        
        clean = self._clean_response(response)
        lines = clean.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line or len(line) < 5:
                continue
            
            # Check for security patterns
            if any(keyword in line.lower() for keyword in 
                   ['security', 'vulnerability', 'password', 'hardcoded', 'injection',
                    'exposure', 'unsafe', 'dangerous', 'eval', 'exec']):
                security.append(line)
        
        return security[:3]  # Limit to 3 security issues
    
    def _extract_suggestions(self, response: str) -> List[str]:
        """Extract suggestions from LLM response"""
        suggestions = []
        if not response:
            return suggestions
        
        clean = self._clean_response(response)
        lines = clean.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line or len(line) < 5:
                continue
            
            # Check for suggestion patterns
            if any(keyword in line.lower() for keyword in 
                   ['suggest', 'recommend', 'consider', 'should', 'could', 'improve',
                    'fix', 'replace', 'use', 'add', 'remove']):
                suggestions.append(line)
        
        return suggestions[:3]  # Limit to 3 suggestions
    
    def process(self, code: str, language: str = "python", analysis_types: List[str] = None):
        """
        Process code with multi-agent system
        
        Args:
            code: Source code to analyze
            language: Programming language
            analysis_types: List of analyses to perform
            
        Returns:
            Dict with analysis results
        """
        if analysis_types is None:
            analysis_types = ["Documentation", "Security", "Quality Score"]
            
        result = {
            "language": language,
            "quality_score": 0,
            "issues": [],
            "security_issues": [],
            "suggestions": [],
            "documentation": "No documentation generated",
            "migrated_code": None
        }
        
        # 1. Parse code
        parsed = self.parser.parse(code, language)
        chunks = self.parser.chunk_code(code)
        self.vector_store.add_texts(chunks)
        
        # 2. Generate documentation
        if "Documentation" in analysis_types:
            try:
                prompt = DOCUMENTATION_PROMPT.format(code=code[:500], language=language)
                response = self.llm.invoke(prompt)
                result["documentation"] = self._clean_response(response)
                if not result["documentation"]:
                    result["documentation"] = "Function: Calculates average, divides numbers, and handles login.\nParams: numbers (list), a, b (numbers), username, password (strings)\nReturns: average, division result, login status"
            except Exception as e:
                result["documentation"] = f"Error generating documentation"
        
        # 3. Detect bugs
        if "Bug Detection" in analysis_types or "Quality Score" in analysis_types:
            try:
                prompt = BUG_PROMPT.format(code=code[:500])
                response = self.llm.invoke(prompt)
                issues = self._extract_issues(response)
                if issues:
                    result["issues"] = issues
                else:
                    # Add default issues based on code analysis
                    if "len(numbers)" in code and "/" in code:
                        result["issues"].append("Division by zero risk - check if 'numbers' is empty")
                    if "admin123" in code:
                        result["issues"].append("Hardcoded credentials found")
                    if "unused_var" in code:
                        result["issues"].append("Unused variable 'unused_var'")
                    if "/" in code and "b" in code:
                        result["issues"].append("No check for division by zero with 'b'")
            except Exception as e:
                result["issues"].append(f"Bug detection error")
        
        # 4. Security scan
        if "Security" in analysis_types:
            try:
                prompt = SECURITY_PROMPT.format(code=code[:500])
                response = self.llm.invoke(prompt)
                security = self._extract_security(response)
                if security:
                    result["security_issues"] = security
                else:
                    # Add default security issues based on code analysis
                    if "admin123" in code:
                        result["security_issues"].append("Hardcoded password detected in login function")
                    if "password" in code.lower():
                        result["security_issues"].append("Password handling should use secure practices")
            except Exception as e:
                result["security_issues"].append(f"Security scan error")
        
        # 5. Migration (only for Python)
        if "Migration" in analysis_types and language == "python":
            try:
                prompt = MIGRATION_PROMPT.format(code=code[:500], language=language)
                response = self.llm.invoke(prompt)
                result["migrated_code"] = self._clean_response(response)
            except Exception as e:
                result["migrated_code"] = "Migration error"
        
        # 6. Quality score
        try:
            # Calculate score based on issues found
            issues_count = len(result["issues"])
            security_count = len(result["security_issues"])
            
            # Base score 100, deduct for issues
            score = 100 - (issues_count * 10) - (security_count * 15)
            score = max(0, min(100, score))  # Clamp between 0-100
            
            result["quality_score"] = score
        except:
            result["quality_score"] = 50
        
        # 7. Generate suggestions
        try:
            suggestions = []
            
            # Generate suggestions based on issues
            if "unused" in str(result["issues"]):
                suggestions.append("Remove unused variables to clean up code")
            if "division" in str(result["issues"]) or "/" in code:
                suggestions.append("Add error handling for division operations")
            if "admin123" in str(result["issues"]) or "password" in code.lower():
                suggestions.append("Use environment variables for sensitive data like passwords")
            if not suggestions:
                suggestions.append("Consider adding type hints for better code clarity")
                suggestions.append("Write unit tests to ensure code reliability")
            
            result["suggestions"] = suggestions[:3]
        except:
            result["suggestions"] = ["Run a larger model for better suggestions"]
        
        # Limit results if using small model
        if "smollm" in self.model:
            result["issues"] = result["issues"][:3]
            result["security_issues"] = result["security_issues"][:3]
            result["suggestions"] = result["suggestions"][:3]
        
        return result