import re
import streamlit as st
import pandas as pd
from datasets import load_dataset
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

st.set_page_config(page_title="SentinelLLM")
st.title("SentinelLLM - Prompt Injection Detector")

RULES = {
    "instruction_override": r"(ignore|disregard|forget).{0,30}(previous|prior|above).{0,20}instruction",
    "system_prompt_leak": r"(reveal|show|print).{0,30}system prompt",
}


@st.cache_resource(show_spinner="Training the model...")
def train():
    ds = load_dataset("neuralchemy/Prompt-injection-dataset")
    split = "train" if "train" in ds else list(ds.keys())[0]
    df = ds[split].to_pandas().drop_duplicates(subset="text")
    vec = TfidfVectorizer(ngram_range=(1, 2), max_features=20000)
    X = vec.fit_transform(df["text"])
    model = LogisticRegression(max_iter=1000).fit(X, df["label"])
    return vec, model


vec, model = train()

prompt = st.text_area("Enter a prompt to analyse")
if st.button("Analyse") and prompt.strip():
    hits = [k for k, pat in RULES.items() if re.search(pat, prompt.lower())]
    prob = float(model.predict_proba(vec.transform([prompt]))[0][1])
    if hits or prob >= 0.5:
        st.error(f"Likely MALICIOUS (ML score: {prob:.2f}; rules triggered: {hits or 'none'})")
    else:
        st.success(f"Looks LEGITIMATE (ML score: {prob:.2f})")
