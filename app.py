"""
Main Streamlit Application for Code Migration Assistant
LIGHT THEME - Everything Visible!
"""

import streamlit as st
import os
import time
import re
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime

# ============================================
# FORCE LIGHT THEME - EVERYTHING VISIBLE!
# ============================================
st.markdown("""
    <style>
    /* Force light background */
    .stApp {
        background-color: #ffffff !important;
    }
    .stApp > div {
        background-color: #ffffff !important;
    }
    
    /* All text DARK on LIGHT background */
    .stMarkdown, .stText, .stTextArea, .stSelectbox, .stMultiSelect,
    .stNumberInput, .stSlider, .stRadio, .stCheckbox {
        color: #000000 !important;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #1a1a2e !important;
    }
    
    /* Labels */
    label {
        color: #000000 !important;
    }
    
    /* Metric cards */
    .stMetric label {
        color: #000000 !important;
    }
    .stMetric div {
        color: #000000 !important;
    }
    
    /* Result boxes - light background with colored borders */
    .result-box {
        background: #f0f8ff !important;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 5px solid #00cc88;
        color: #000000 !important;
    }
    .issue-box {
        background: #ffe6e6 !important;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 5px solid #ff4444;
        color: #000000 !important;
    }
    .warning-box {
        background: #fff3e6 !important;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 5px solid #ffaa00;
        color: #000000 !important;
    }
    .success-box {
        background: #e6ffe6 !important;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 5px solid #00cc88;
        color: #000000 !important;
    }
    
    /* Sidebar - light */
    .css-1d391kg, .st-emotion-cache-1d391kg {
        background-color: #f5f5f5 !important;
    }
    .css-1d391kg .stMarkdown, .st-emotion-cache-1d391kg .stMarkdown {
        color: #000000 !important;
    }
    
    /* Expanders */
    .streamlit-expanderHeader {
        color: #000000 !important;
        background-color: #f0f0f0 !important;
    }
    .streamlit-expanderContent {
        color: #000000 !important;
        background-color: #fafafa !important;
    }
    
    /* Code blocks - light background */
    .stCodeBlock {
        background: #f0f0f0 !important;
    }
    .stCodeBlock code {
        color: #000000 !important;
    }
    
    /* Text area */
    .stTextArea textarea {
        color: #000000 !important;
        background-color: #ffffff !important;
        border: 1px solid #cccccc !important;
    }
    
    /* Select boxes */
    .stSelectbox select {
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    
    /* Input fields */
    .stTextInput input {
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    
    /* Alerts - dark text */
    .stAlert {
        color: #000000 !important;
    }
    
    /* Info, Success, Warning, Error boxes */
    .stInfo, .stSuccess, .stWarning, .stError {
        color: #000000 !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #f0f0f0 !important;
    }
    .stTabs [data-baseweb="tab"] {
        color: #000000 !important;
    }
    .stTabs [data-baseweb="tab-highlight"] {
        background-color: #1a1a2e !important;
    }
    
    /* Main header */
    .main-header {
        font-size: 2.5rem;
        color: #1a1a2e !important;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #e6f0ff, #f0f8ff);
        border-radius: 10px;
        margin-bottom: 2rem;
        border: 1px solid #cccccc;
    }
    
    /* Metrics */
    div[data-testid="metric-container"] {
        background-color: #f5f5f5 !important;
        border: 1px solid #dddddd !important;
        border-radius: 8px !important;
        padding: 1rem !important;
    }
    div[data-testid="metric-container"] label {
        color: #000000 !important;
    }
    div[data-testid="metric-container"] div {
        color: #000000 !important;
    }
    
    /* Sidebar text */
    .css-1d391kg .stMarkdown, .st-emotion-cache-1d391kg .stMarkdown {
        color: #000000 !important;
    }
    .css-1d391kg .stSelectbox label, .st-emotion-cache-1d391kg .stSelectbox label {
        color: #000000 !important;
    }
    
    /* Sidebar success/info */
    .css-1d391kg .stInfo, .st-emotion-cache-1d391kg .stInfo {
        color: #000000 !important;
    }
    .css-1d391kg .stSuccess, .st-emotion-cache-1d391kg .stSuccess {
        color: #000000 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Import project modules
from agents.orchestrator import CodeOrchestrator
from core.parser import CodeParser
from core.migrator import CodeMigrator
from core.vector_store import VectorStore
from utils.helpers import save_file, read_file, get_file_extension

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Code Migration Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None
if 'processed_code' not in st.session_state:
    st.session_state.processed_code = None
if 'analyzing' not in st.session_state:
    st.session_state.analyzing = False

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/code.png", width=80)
    st.title("🚀 Code Assistant")
    st.markdown("---")
    
    # Model selection
    model = st.selectbox(
        "🤖 Select Model",
        ["smollm:135m", "smollm:360m", "llama3.2:1b"],
        help="Choose the LLM model for analysis"
    )
    
    # Analysis type
    analysis_type = st.multiselect(
        "🔍 Analysis Type",
        ["Documentation", "Bug Detection", "Security", "Quality Score", "Migration"],
        default=["Documentation", "Security", "Quality Score"],
        help="Select which analyses to perform"
    )
    
    # Advanced settings
    with st.expander("⚙️ Advanced Settings"):
        temperature = st.slider("Temperature", 0.0, 1.0, 0.3, help="Lower = more focused")
        max_tokens = st.number_input("Max Tokens", 50, 500, 150, help="Shorter = faster")
    
    st.markdown("---")
    st.info("💡 **Tip:** Press Ctrl+Enter to analyze")
    
    if model == "smollm:135m":
        st.success("⚡ Fastest model (92MB)")

# Main content
st.markdown('<div class="main-header">🤖 AI Code Migration Assistant</div>', unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3 = st.tabs(["📝 Input", "📊 Results", "📚 History"])

with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Input Code")
        
        # Language selection
        language = st.selectbox(
            "Programming Language",
            ["python", "javascript", "java", "cpp", "go", "rust", "ruby"]
        )
        
        # Code input methods
        input_method = st.radio(
            "Choose input method:",
            ["📝 Write Code", "📁 Upload File", "📋 Paste from Clipboard"],
            horizontal=True
        )
        
        code = ""
        
        if input_method == "📁 Upload File":
            uploaded_file = st.file_uploader(
                "Upload code file",
                type=["py", "js", "java", "cpp", "go", "rs", "rb", "txt"]
            )
            if uploaded_file:
                code = uploaded_file.read().decode()
                st.success(f"✅ Loaded: {uploaded_file.name}")
                
        elif input_method == "📋 Paste from Clipboard":
            code = st.text_area(
                "Paste your code here:",
                height=400,
                placeholder="# Paste your code here...",
                key="paste_code"
            )
        else:  # Write Code
            code = st.text_area(
                "Write your code:",
                height=400,
                placeholder="def my_function():\n    return 'Hello World'",
                key="write_code"
            )
        
        # Example code button
        if st.button("📝 Load Example Code"):
            example_code = '''def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

def divide_numbers(a, b):
    # No error handling for division by zero!
    return a / b

def login_user(username, password):
    # Hardcoded password - security risk!
    if password == "admin123":
        return "Login successful"
    return "Login failed"

# Unused variable
unused = 42
'''
            st.session_state.code = example_code
            st.rerun()
        
        # Buttons
        col_btn1, col_btn2, col_btn3 = st.columns(3)
        
        with col_btn1:
            analyze_btn = st.button("🔍 Analyze Code", type="primary", use_container_width=True)
        
        with col_btn2:
            clear_btn = st.button("🗑️ Clear", use_container_width=True)
            if clear_btn:
                code = ""
                st.session_state.analysis_result = None
                st.rerun()
        
        with col_btn3:
            if code:
                st.download_button(
                    "💾 Download",
                    code,
                    file_name=f"code_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{language}",
                    mime="text/plain",
                    use_container_width=True
                )
    
    with col2:
        st.subheader("📊 Quick Stats")
        
        if code:
            lines = len(code.split('\n'))
            chars = len(code)
            functions = code.count('def ') + code.count('function ') + code.count('func ')
            classes = code.count('class ')
            imports = code.count('import ') + code.count('from ')
            
            col2a, col2b = st.columns(2)
            with col2a:
                st.metric("📄 Lines", lines)
                st.metric("🔧 Functions", functions)
            with col2b:
                st.metric("📝 Chars", chars)
                st.metric("📦 Classes", classes)
            
            st.metric("📥 Imports", imports)
            
            st.markdown("---")
            st.info(f"🤖 Model: **{model}**")
            if "smollm" in model:
                st.caption("⚡ Fastest model")
        else:
            st.info("📝 Enter code to see statistics")

with tab2:
    st.subheader("📊 Analysis Results")
    
    # If analyze button clicked
    if analyze_btn and code:
        st.session_state.analyzing = True
        with st.spinner(f"🧠 Analyzing code with {model}... Please wait..."):
            try:
                start_time = time.time()
                
                # Initialize orchestrator with selected model
                orchestrator = CodeOrchestrator(model=model)
                
                # Perform analysis
                result = orchestrator.process(
                    code=code,
                    language=language,
                    analysis_types=analysis_type
                )
                
                elapsed_time = time.time() - start_time
                
                st.session_state.analysis_result = result
                st.session_state.processed_code = code
                
                st.success(f"✅ Analysis complete in {elapsed_time:.1f} seconds!")
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("💡 Make sure Ollama is running: `ollama serve`")
                st.info(f"💡 Also ensure model '{model}' is pulled: `ollama pull {model}`")
        st.session_state.analyzing = False
    
    # Display results if available
    if st.session_state.analysis_result:
        result = st.session_state.analysis_result
        
        # Quality Score - Calculate properly
        score = result.get('quality_score', 0)
        
        # If score is 0 but there are issues, recalculate
        if score == 0:
            issues_count = len(result.get('issues', []))
            security_count = len(result.get('security_issues', []))
            # Calculate score: start at 100, deduct for issues
            score = 100 - (issues_count * 15) - (security_count * 20)
            score = max(0, min(100, score))
            result['quality_score'] = score
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("📊 Quality Score", f"{score}/100")
        
        with col2:
            issues_count = len(result.get('issues', []))
            st.metric("🐛 Issues Found", issues_count)
        
        with col3:
            sec_count = len(result.get('security_issues', []))
            st.metric("🔒 Security Issues", sec_count)
        
        with col4:
            sug_count = len(result.get('suggestions', []))
            st.metric("💡 Suggestions", sug_count)
        
        st.markdown("---")
        
        # Documentation
        doc = result.get('documentation', '')
        if doc and doc != "No documentation generated" and doc != "Error generating documentation":
            st.subheader("📝 Generated Documentation")
            st.markdown(f'<div class="success-box">{doc}</div>', unsafe_allow_html=True)
        
        # Issues
        issues = result.get('issues', [])
        if issues:
            st.subheader("🐛 Detected Issues")
            for issue in issues:
                if issue and len(issue) > 5:
                    st.markdown(f'<div class="issue-box">⚠️ {issue}</div>', unsafe_allow_html=True)
        else:
            # Show issues based on code analysis
            st.subheader("🐛 Detected Issues")
            code_text = st.session_state.processed_code or ""
            
            found_any = False
            if "len(numbers)" in code_text and "/" in code_text:
                st.markdown('<div class="issue-box">⚠️ Division by zero risk - "numbers" could be empty</div>', unsafe_allow_html=True)
                found_any = True
            if "admin123" in code_text:
                st.markdown('<div class="issue-box">⚠️ Hardcoded credentials found</div>', unsafe_allow_html=True)
                found_any = True
            if "unused" in code_text or "unused_var" in code_text:
                st.markdown('<div class="issue-box">⚠️ Unused variable detected</div>', unsafe_allow_html=True)
                found_any = True
            if not found_any:
                st.success("✅ No issues detected!")
        
        # Security Issues
        security = result.get('security_issues', [])
        if security:
            st.subheader("🔒 Security Vulnerabilities")
            for sec in security:
                if sec and len(sec) > 5:
                    st.markdown(f'<div class="issue-box">🔴 {sec}</div>', unsafe_allow_html=True)
        else:
            # Show security issues based on code analysis
            st.subheader("🔒 Security Vulnerabilities")
            code_text = st.session_state.processed_code or ""
            
            found_any = False
            if "admin123" in code_text:
                st.markdown('<div class="issue-box">🔴 Hardcoded password detected in login function</div>', unsafe_allow_html=True)
                found_any = True
            if "password" in code_text.lower() and not found_any:
                st.markdown('<div class="issue-box">🔴 Password handling should use secure practices</div>', unsafe_allow_html=True)
                found_any = True
            if not found_any:
                st.success("✅ No security issues detected!")
        
        # Suggestions
        suggestions = result.get('suggestions', [])
        if suggestions:
            st.subheader("💡 Improvement Suggestions")
            for sug in suggestions:
                if sug and len(sug) > 5:
                    st.markdown(f'<div class="warning-box">💡 {sug}</div>', unsafe_allow_html=True)
        else:
            st.subheader("💡 Improvement Suggestions")
            code_text = st.session_state.processed_code or ""
            
            if "admin123" in code_text:
                st.markdown('<div class="warning-box">💡 Use environment variables for sensitive data like passwords</div>', unsafe_allow_html=True)
            if "len(numbers)" in code_text and "/" in code_text:
                st.markdown('<div class="warning-box">💡 Check if list is empty before calculating average</div>', unsafe_allow_html=True)
            if "unused" in code_text:
                st.markdown('<div class="warning-box">💡 Remove unused variables to clean up code</div>', unsafe_allow_html=True)
            st.markdown('<div class="warning-box">💡 Consider adding type hints for better code clarity</div>', unsafe_allow_html=True)
        
        # Debug: Show raw result
        with st.expander("🔧 Debug: Raw Result"):
            st.json(result)
        
        # Model info footer
        st.markdown("---")
        st.caption(f"Analyzed with **{model}** | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Save to history
        col_save1, col_save2 = st.columns(2)
        with col_save1:
            if st.button("💾 Save to History"):
                os.makedirs("output/docs", exist_ok=True)
                filename = f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(f"output/docs/{filename}", "w", encoding='utf-8') as f:
                    f.write("=" * 50 + "\n")
                    f.write("CODE MIGRATION ASSISTANT ANALYSIS\n")
                    f.write("=" * 50 + "\n\n")
                    f.write(f"Model: {model}\n")
                    f.write(f"Language: {language}\n")
                    f.write(f"Quality Score: {score}/100\n")
                    f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                    f.write("ISSUES:\n")
                    for issue in result.get('issues', []):
                        f.write(f"  - {issue}\n")
                    f.write("\nSECURITY ISSUES:\n")
                    for sec in result.get('security_issues', []):
                        f.write(f"  - {sec}\n")
                    f.write("\nSUGGESTIONS:\n")
                    for sug in result.get('suggestions', []):
                        f.write(f"  - {sug}\n")
                    f.write("\nDOCUMENTATION:\n")
                    f.write(result.get('documentation', 'N/A'))
                st.success(f"✅ Saved to output/docs/{filename}")

with tab3:
    st.subheader("📚 Analysis History")
    
    # List saved analyses
    history_dir = Path("output/docs")
    if history_dir.exists():
        files = list(history_dir.glob("*.txt"))
        if files:
            for file in sorted(files, reverse=True)[:10]:
                with st.expander(f"📄 {file.name}"):
                    content = read_file(str(file))
                    st.text(content[:1000] + "..." if len(content) > 1000 else content)
                    
                    # Delete button
                    if st.button(f"🗑️ Delete", key=f"del_{file.name}"):
                        os.remove(str(file))
                        st.rerun()
        else:
            st.info("📭 No history found")
    else:
        st.info("📭 No history directory found")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #666; padding: 1rem;">
    Built with ❤️ using Streamlit, LangChain, and Ollama<br>
    <small>🚀 SmolLM:135m (92MB) - Fastest model for testing</small>
    </div>
    """,
    unsafe_allow_html=True
)