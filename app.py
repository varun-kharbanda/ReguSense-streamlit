import streamlit as st

def analyze_text(text):
    if not text:
        return "Please enter some text."
    return f"✅ Analysis result: {text.upper()}"

st.set_page_config(page_title="ReguSense", layout="centered")
st.title("🔍 ReguSense")
st.markdown("AI-powered text analyzer for regulatory insights.")

user_input = st.text_area("Enter content to analyze:", height=200)

if st.button("Analyze"):
    result = analyze_text(user_input)
    st.success(result)
