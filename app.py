import streamlit as st
import pandas as pd

st.set_page_config(page_title="AutoML — Phase 1 (Step 1)", layout="wide")
st.title("AutoML — Phase 1 (Step 1): Upload & Preview")
st.caption("Baby steps: upload your CSV and explore it. We'll add preprocessing and models next.")

# Sidebar
st.sidebar.header("Steps")
st.sidebar.markdown("1. Upload CSV")
st.sidebar.markdown("2. Preview data")
st.sidebar.markdown("3. (Coming next) Preprocess")
st.sidebar.markdown("4. (Coming next) Train & Compare Models")
st.sidebar.markdown("5. (Coming next) Results")

uploaded = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded is None:
    st.info("⬆️ Upload a CSV to get started.")
    st.stop()

# Read CSV safely
try:
    df = pd.read_csv(uploaded)
except Exception as e:
    st.error(f"Couldn't read the file as CSV. Error: {e}")
    st.stop()

st.subheader("👀 Data Preview")
st.dataframe(df.head(), use_container_width=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Rows", df.shape[0])
with col2:
    st.metric("Columns", df.shape[1])
with col3:
    missing_total = int(df.isna().sum().sum())
    st.metric("Total Missing", missing_total)

st.subheader("🧩 Column Types")
dtypes_df = pd.DataFrame({
    "column": df.columns,
    "dtype": [str(t) for t in df.dtypes.values],
    "missing": df.isna().sum().values
})
st.dataframe(dtypes_df, use_container_width=True)

st.subheader("📊 Basic Stats (Numeric Columns)")
if df.select_dtypes(include="number").shape[1] == 0:
    st.write("No numeric columns found.")
else:
    st.dataframe(df.describe().T, use_container_width=True)

st.caption("✅ Nice! You can see your data. Next we'll add preprocessing + model training.")
