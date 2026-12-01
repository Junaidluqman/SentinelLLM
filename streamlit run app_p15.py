%%writefile app_p15.py
# NOTE: needs vectorizer.pkl and model.pkl saved from your trained model; replace with your final app.py
import re, joblib
import streamlit as st

vec = joblib.load("vectorizer.pkl")      # TF-IDF vectoriser saved after training
model = joblib.load("model.pkl")         # trained classifier
RULES = {"instruction_override": r"(ignore|disregard|forget).{0,30}(previous|prior|above).{0,20}instruction",
         "system_prompt_leak":   r"(reveal|show|print).{0,30}system prompt"}

st.title("SentinelLLM - Prompt Injection Detector")
prompt = st.text_area("Enter a prompt to analyse")
if st.button("Analyse") and prompt.strip():
    hits = [k for k, pat in RULES.items() if re.search(pat, prompt.lower())]
    prob = model.predict_proba(vec.transform([prompt]))[0][1]
    if hits or prob >= 0.5:
        st.error(f"Likely MALICIOUS (ML score: {prob:.2f}; rules triggered: {hits or 'none'})")
    else:
        st.success(f"Looks LEGITIMATE (ML score: {prob:.2f})")
