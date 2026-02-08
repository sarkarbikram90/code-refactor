import streamlit as st

from llm.client import call_llm
from llm.prompt import build_refactor_prompt
from analysis.parser import detect_language, normalize_code
from analysis.formatter import generate_diff
from utils.validators import validate_code
from utils.constants import SUPPORTED_LANGUAGES
from utils.constants import DEFAULT_MODEL


st.set_page_config(
    page_title="Code Refactor",
    layout="wide",
)

st.title("🛠️ Code Refactor")
st.caption("Open-source LLM powered code improvement assistant")

language_label = st.selectbox(
    "Select Programming Language",
    list(SUPPORTED_LANGUAGES.keys()),
)

code_input = st.text_area(
    "Paste your code here",
    height=300,
    placeholder="Paste your code snippet here...",
)

analyze = st.button("Analyze Code")

if analyze:
    st.write("✅ Analyze button clicked")

    is_valid, error = validate_code(code_input)
    if not is_valid:
        st.error(error)
        st.stop()

    with st.spinner("Analyzing code..."):
        language = detect_language(language_label)
        normalized_code = normalize_code(code_input)
        prompt = build_refactor_prompt(normalized_code, language)

        try:
            llm_output = call_llm(prompt, DEFAULT_MODEL)
        except Exception as e:
            st.error("LLM failed")
            st.exception(e)
            st.stop()

    st.success("Analysis complete")
    st.subheader("📋 Suggestions")
    st.markdown(llm_output)
    st.subheader("🔍 Code Diff")