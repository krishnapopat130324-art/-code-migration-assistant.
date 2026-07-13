# 🤖 AI Code Migration Assistant

<div align="center">

### **Analyze, Secure, Document & Modernize Your Code with Local AI**

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.29-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1-orange.svg)](https://www.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-0.1-green.svg)](https://ollama.ai/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](http://makeapullrequest.com)

**A powerful AI-powered developer assistant for code analysis, documentation, security auditing, quality scoring, and framework migration—running 100% locally with zero API costs.**

</div>

---

# 📌 About

Writing quality software requires more than just working code. Developers also need to identify bugs, improve maintainability, generate documentation, detect security risks, and modernize legacy applications.

**AI Code Migration Assistant** is an intelligent developer tool that automates these tasks using Local Large Language Models (LLMs). Built with **Python, Streamlit, LangChain, and Ollama**, it analyzes source code, detects issues, generates documentation, suggests improvements, and assists with framework migrations—all while keeping your code completely private.

Unlike cloud-based AI coding assistants, every analysis happens **locally**, ensuring **zero API costs**, **offline functionality**, and **complete data privacy**.

---

# ✨ Features

## 📝 Documentation

- Generate professional function documentation
- Create clean docstrings automatically
- Explain complex code blocks
- Improve code readability

---

## 🐞 Bug Detection

- Detect division-by-zero risks
- Find unused variables
- Identify code smells
- Highlight logical issues

---

## 🔒 Security Analysis

- Detect hardcoded passwords
- Find insecure coding practices
- Identify potential vulnerabilities
- Suggest secure alternatives

---

## 📊 Code Quality

- Overall quality score (0–100)
- Maintainability analysis
- Readability evaluation
- Best practice recommendations

---

## 🔄 Code Migration

- Flask → FastAPI
- JavaScript → TypeScript
- Legacy code modernization
- Framework migration assistance

---

## 🚀 Additional Features

- Local AI execution
- Multiple Ollama model support
- Interactive Streamlit dashboard
- Offline operation
- Responsive interface
- Fast code analysis
- Privacy-first architecture

---

# 🎯 Use Cases

### 👨‍💻 Developers

Analyze code quality before deployment.

### 🏢 Software Teams

Review code automatically and improve maintainability.

### 🎓 Students

Learn best coding practices with AI explanations.

### 🔐 Security Engineers

Detect vulnerabilities before production.

### 🚀 Modernization Projects

Convert legacy applications into modern frameworks.

---

# 🛠️ Tech Stack

## Backend

| Technology | Purpose |
|------------|---------|
| Python 3.13+ | Programming Language |
| LangChain | LLM Orchestration |
| Ollama | Local AI Runtime |
| AST | Code Parsing |
| Tree-sitter | Syntax Analysis |

---

## AI Models

| Model | Purpose |
|--------|----------|
| SmolLM 135M | Ultra-fast Analysis |
| SmolLM 360M | Recommended Balance |
| Llama 3.2 1B | Better Quality |
| Llama 3.1 | High Accuracy |
| Mistral | Alternative Model |

---

## Frontend

| Technology | Purpose |
|------------|---------|
| Streamlit | Interactive Dashboard |
| HTML | UI Components |
| CSS | Styling |
| Python | Application Logic |

---

## Development Tools

- VS Code
- Git
- GitHub
- Ollama
- LangChain
- FAISS
- ChromaDB

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/krishnapopat130324-art/code-migration-assistant.git

cd code-migration-assistant
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Download AI Model

### Recommended

```bash
ollama pull smollm:360m
```

### Better Quality

```bash
ollama pull llama3.2:1b
```

### Best Quality

```bash
ollama pull llama3.1
```

---

## Start Ollama

```bash
ollama serve
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Open Browser

```
http://localhost:8501
```

---

# 📖 How It Works

1. Launch the application.
2. Select your preferred AI model.
3. Paste or upload source code.
4. Choose analysis options.
5. Click **Analyze Code**.
6. Receive documentation, bug reports, security analysis, quality score, and migration suggestions.

---

# 📊 Example Analysis

## Input

```python
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

def login(username, password):
    if password == "admin123":
        return "Welcome"
    return "Denied"

unused_var = 42
```

---

## Output

```
📊 Quality Score: 30/100

🐞 Issues
• Division by zero risk
• Hardcoded password
• Unused variable

🔒 Security
• Hardcoded credentials detected
• Password should be stored securely

💡 Suggestions
• Add error handling
• Remove unused variables
• Use environment variables

📝 Documentation
Automatically generated function descriptions.
```

---

# 📁 Project Structure

```text
code-migration-assistant/

├── app.py
├── requirements.txt
├── .env
├── .gitignore

├── agents/
│   ├── orchestrator.py
│   └── prompts.py

├── core/
│   ├── parser.py
│   ├── migrator.py
│   └── vector_store.py

├── utils/
│   └── helpers.py

├── examples/
│   └── sample_code.py

├── output/
│   ├── docs/
│   └── migrated/

├── tests/
│   └── test_basic.py

└── README.md
```

---

# 📊 Model Comparison

| Model | Size | Speed | Quality | Recommended |
|---------|------|--------|----------|------------|
| SmolLM 135M | 92 MB | ⭐⭐⭐⭐⭐ | ⭐⭐ | Quick Testing |
| SmolLM 360M | 250 MB | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ✅ Yes |
| Llama 3.2 1B | 1.3 GB | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Production |
| Llama 3.1 | 4.7 GB | ⭐⭐ | ⭐⭐⭐⭐⭐ | Maximum Quality |

---

# ⚙️ Configuration

## Environment Variables

Create a `.env` file.

```env
OLLAMA_MODEL=smollm:360m
OLLAMA_BASE_URL=http://localhost:11434
LOG_LEVEL=INFO
```

---

## Custom Settings

You can configure:

- AI Model
- Temperature
- Maximum Tokens
- Analysis Type
- Documentation Generation
- Security Scan
- Code Migration

---

# 🧪 Running Tests

```bash
python -m pytest tests/
```

---


# 👨‍💻 Author

**Krishna Popat**

---

# ⭐ Support

If you found this project helpful,

please consider giving it a **⭐ Star** on GitHub.

Your support motivates future development and improvements.

---

<div align="center">

### 🤖 AI-Powered Development • Better Code • Better Software

**Built with ❤️ using Python, LangChain & Ollama**

</div>
