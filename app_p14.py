%%writefile app_p14.py
# app.py
import streamlit as st
import pandas as pd
from datasets import load_dataset

st.title("SentinelLLM - Dataset Explorer")

@st.cache_data
def load():
    return pd.DataFrame(load_dataset("neuralchemy/Prompt-injection-dataset")["train"])
df = load()

choice = st.selectbox("Show prompts of type", ["All", "Benign (0)", "Malicious (1)"])   # widget 1
n = st.slider("Rows to display", 5, 50, 10)                                              # widget 2
if choice == "Benign (0)":
    df = df[df["label"] == 0]
elif choice == "Malicious (1)":
    df = df[df["label"] == 1]

st.dataframe(df[["text", "label"]].head(n))
st.bar_chart(df["label"].value_counts())
st.metric("Prompts shown", len(df))

# run with:  streamlit run app.py
