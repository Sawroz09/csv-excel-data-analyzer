import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Data Analysis System", layout="wide")

st.title("📊 CSV / Excel Data Analyzer")

# Upload File
uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:

    try:
        # Read File
        if uploaded_file.name.endswith(("xlsx", "xls")):
            df = pd.read_excel(uploaded_file)
            st.success("Excel file loaded successfully!")
        else:
            df = pd.read_csv(uploaded_file)
            st.success("CSV file loaded successfully!")

        # Show Data Preview
        st.subheader("📌 Dataset Preview")
        st.dataframe(df.head())

        # Dataset Info
        st.subheader("📊 Dataset Info")
        st.write("Rows:", df.shape[0])
        st.write("Columns:", df.shape[1])
        st.write("Column Names:", list(df.columns))

        # Numeric Columns
        numeric_columns = df.select_dtypes(include="number").columns.tolist()

        if numeric_columns:

            st.subheader("📈 Statistical Analysis")

            selected_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns
            )

            col1, col2, col3 = st.columns(3)

            # Mean
            with col1:
                if st.button("Mean"):
                    result = df[selected_column].mean()
                    st.success(
                        f"Mean of '{selected_column}' = {round(result,4)}"
                    )

            # Median
            with col2:
                if st.button("Median"):
                    result = df[selected_column].median()
                    st.success(
                        f"Median of '{selected_column}' = {round(result,4)}"
                    )

            # Standard Deviation
            with col3:
                if st.button("Standard Deviation"):
                    result = df[selected_column].std()
                    st.success(
                        f"Standard Deviation of '{selected_column}' = {round(result,4)}"
                    )

        else:
            st.warning("No numeric columns found!")

    except Exception as e:
        st.error(f"Error: {str(e)}")