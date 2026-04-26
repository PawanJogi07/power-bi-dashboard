import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Sales Dashboard")

# Load data
df = pd.read_csv("Customer_Data.csv")

# Clean columns
df.columns = df.columns.str.strip()

st.write("Columns:", df.columns)

# Select columns
col1 = st.selectbox("Select Category Column", df.columns)
col2 = st.selectbox("Select Value Column", df.columns)

# Convert to numeric safely
df[col2] = pd.to_numeric(df[col2], errors='coerce')

# Drop null values
df_clean = df.dropna(subset=[col1, col2])

# Check if empty
if df_clean.empty:
    st.error("No valid data available for plotting ❌")
else:
    grouped = df_clean.groupby(col1)[col2].sum()

    if grouped.empty:
        st.error("Grouping resulted in empty data ❌")
    else:
        st.subheader("Chart")

        fig, ax = plt.subplots()
        grouped.plot(kind='bar', ax=ax)

        st.pyplot(fig)