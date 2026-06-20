import pandas as pd
# pyrefly: ignore [missing-import]
import streamlit as st

@st.cache_data
def load_data(uploaded_file):
    uploaded_file.seek(0)
    
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception:
        # If the file is completely empty or corrupted
        return pd.DataFrame()

    # Just strip whitespace to clean headers, but leave casing as user intended
    df.columns = df.columns.str.strip()

    return df