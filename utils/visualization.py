import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def plot_graphs(df):
    fig, ax = plt.subplots()
    sns.barplot(data=df[["n", "p", "k"]], ax=ax)
    ax.set_title("NPK Levels")
    st.pyplot(fig)