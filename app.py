import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai

from reviewer import build_review_prompt, validate_code

load_dotenv()

APP_TITLE = "AI Code Reviewer"
DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0b1020 0%, #111827 55%, #172554 100%); }
    [data-testid="stHeader"] { background: rgba(0,0,0,0); }
    .hero {
        padding: 1.6rem 1.8rem; border: 1px solid #334155; border-radius: 18px;
        background: linear-gradient(120deg, rgba(30,41,59,.95), rgba(30,58,138,.55));
        margin-bottom: 1.3rem;
    }
    .hero h1 { margin: 0; color: #f8fafc; font-size: 2.25rem; }
    .hero p { color: #cbd5e1; margin: .45rem 0 0 0; }
    .small-note { color: #94a3b8; font-size: .88rem; }
    div[data-testid="stMarkdownContainer"] { color: #e2e8f0; }
    .stTextArea textarea { font-family: ui-monospace, SFMono-Regular, Consolas, monospace; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🧠 AI Code Reviewer</h1>
  <p>Get clear, practical feedback on code quality, bugs, security, and performance.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Review settings")
    review_type = st.selectbox(
        "Review focus",
        ["Complete review", "Bug detection", "Security review", "Performance review", "Code quality & readability"],
    )
    language = st.selectbox(
        "Programming language",
        ["Auto-detect", "Python", "JavaScript", "TypeScript", "Java", "C", "C++", "C#", "HTML/CSS", "SQL", "Other"],
    )
    detail = st.select_slider("Feedback detail", options=["Quick", "Standard", "Detailed"], value="Detailed")
    model_name = st.text_input("Gemini model", value=DEFAULT_MODEL, help="Change this only if your API account supports another model.")
    st.divider()
    st.caption("🔐 Your API key is read from the local .env file. Never commit it to GitHub.")
    st.markdown("[Gemini API documentation](https://ai.google.dev/gemini-api/docs)")

left, right = st.columns([1.15, 0.85], gap="large")

with left:
    st.subheader("1. Add your code")
    uploaded = st.file_uploader("Upload a source file (optional)", type=[
        "py", "js", "ts", "java", "c", "cpp", "cs", "html", "css", "sql", "txt"
    ])
    uploaded_text = ""
    if uploaded is not None:
        try:
            uploaded_text = uploaded.getvalue().decode("utf-8")
            st.success(f"Loaded: {uploaded.name}")
        except UnicodeDecodeError:
            st.error("This file is not valid UTF-8 text. Please upload a plain-text source file.")

    code = st.text_area(
        "Paste code here",
        value=uploaded_text,
        height=390,
        placeholder="Paste a function, class, or source file...",
        help="For best results, review one file or a focused code section at a time.",
    )
    context = st.text_input(
        "Optional context",
        placeholder="e.g. This function validates user registration data",
    )
    review_button = st.button("🔍 Review my code", type="primary", use_container_width=True)

with right:
    st.subheader("2. What you'll receive")
    st.markdown("""
    - **Summary** — what the code is doing
    - **Potential bugs** — issues and edge cases
    - **Security** — risky patterns to investigate
    - **Performance** — possible inefficiencies
    - **Code quality** — readability and maintainability
    - **Suggested improvements** — practical next steps
    """)
    st.info("The reviewer analyzes code as text. It does not run, compile, or execute uploaded code.")
    st.markdown('<p class="small-note">Tip: Remove passwords, API keys, personal data, and private company code before submitting.</p>', unsafe_allow_html=True)

if review_button:
    valid, message = validate_code(code)
    if not valid:
        st.warning(message)
    elif not os.getenv("GEMINI_API_KEY"):
        st.error("GEMINI_API_KEY is missing. Copy .env.example to .env and add your Gemini API key.")
    elif not model_name.strip():
        st.warning("Enter a Gemini model name in the sidebar.")
    else:
        prompt = build_review_prompt(
            code=code,
            language=language,
            review_type=review_type,
            detail=detail,
            context=context,
        )
        try:
            with st.spinner("Reviewing your code..."):
                client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
                response = client.models.generate_content(
                    model=model_name.strip(),
                    contents=prompt,
                )
                result = (response.text or "").strip()
                client.close()

            if not result:
                st.error("The AI returned an empty response. Please try again.")
            else:
                st.session_state["latest_review"] = result
                st.session_state["latest_code"] = code
        except Exception as exc:
            st.error(f"Review failed: {exc}")
            st.caption("Check your internet connection, API key, model name, and API quota.")

if st.session_state.get("latest_review"):
    st.divider()
    st.subheader("📋 Review results")
    st.markdown(st.session_state["latest_review"])
    st.download_button(
        "⬇️ Download review as Markdown",
        data=st.session_state["latest_review"],
        file_name="code-review.md",
        mime="text/markdown",
    )

st.divider()
st.caption("Built with Python, Streamlit, and Google Gemini. AI suggestions should be checked before applying.")
