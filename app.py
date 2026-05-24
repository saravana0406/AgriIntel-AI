import streamlit as st
import pandas as pd

from utils.visualization import plot_graphs
from utils.recommender import recommend_crop
from utils.llm_chat import ask_llm

st.set_page_config(page_title="AgriIntel AI", layout="wide")

st.title("🌾 Smart Agriculture AI System")

file = st.file_uploader("Upload Land Dataset (CSV)", type=["csv"])

if file:

    df = pd.read_csv(file)

    # clean columns
    df.columns = df.columns.str.strip().str.lower()

    st.subheader("📊 Dataset Preview")
    st.write(df.head())

    st.subheader("📌 Columns Found")
    st.write(df.columns.tolist())

    # AUTO DETECT columns
    possible_n = ["n", "nitrogen"]
    possible_p = ["p", "phosphorus"]
    possible_k = ["k", "potassium"]

    n_col = next((c for c in possible_n if c in df.columns), None)
    p_col = next((c for c in possible_p if c in df.columns), None)
    k_col = next((c for c in possible_k if c in df.columns), None)

    if n_col and p_col and k_col:

        st.subheader("📈 NPK Analysis")

        # rename temporary
        temp_df = df.rename(columns={
            n_col: "n",
            p_col: "p",
            k_col: "k"
        })

        plot_graphs(temp_df)

        st.subheader("🌱 Crop Recommendation")

        crop = recommend_crop(temp_df)

        st.success(f"Recommended Crop: {crop}")

    else:
        st.error("Could not detect N, P, K columns")

    # LLM SECTION
    st.subheader("💬 Ask Farming Questions")

    question = st.text_input("Ask here")

    if question:
        answer = ask_llm(question)
        st.write(answer)