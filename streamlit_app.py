import streamlit as st
import pandas as pd
from forex_analysis_tool import ForexAnalyzer   # your backend class

st.set_page_config(page_title="Forex Analysis Tool", layout="wide")

st.title("📈 Forex Analysis Tool")
st.write("Upload your CSV file and get analysis instantly.")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("📄 Uploaded Data Preview")
    st.dataframe(df.head())

    # Instantiate analyzer
    analyzer = ForexAnalyzer(df)

    st.subheader("📊 Descriptive Statistics")
    st.write(analyzer.get_statistics())

    st.subheader("📉 Trends & Signals")
    signals = analyzer.generate_signals()
    st.write(signals)

    st.subheader("📈 Chart")
    st.line_chart(df.set_index(df.columns[0]))
