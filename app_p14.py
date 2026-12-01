import streamlit as st
import pandas as pd
from datasets import load_dataset

st.set_page_config(page_title="SentinelLLM Explorer")
st.title("SentinelLLM - Dataset Explorer")


@st.cache_data(show_spinner="Loading dataset...")
def load():
    ds = load_dataset("neuralchemy/Prompt-injection-dataset")
    split = "train" if "train" in ds else list(ds.keys())[0]
    return ds[split].to_pandas()


try:
    df = load()
except Exception as e:
    st.error(f"Could not load the dataset: {e}")
    st.stop()

if "text" not in df.columns or "label" not in df.columns:
    st.error(f"Expected columns 'text' and 'label'. Found: {list(df.columns)}")
    st.stop()

choice = st.selectbox("Show prompts of type", ["All", "Benign (0)", "Malicious (1)"])  # widget 1
n = st.slider("Rows to display", 5, 50, 10)                                             # widget 2

if choice == "Benign (0)":
    df = df[df["label"] == 0]
elif choice == "Malicious (1)":
    df = df[df["label"] == 1]

st.dataframe(df[["text", "label"]].head(n))

counts = df["label"].astype(str).value_counts().rename_axis("label").reset_index(name="count")
st.bar_chart(counts.set_index("label"))

st.metric("Prompts shown", len(df))
