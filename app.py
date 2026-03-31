import streamlit as st
import pandas as pd
import requests

st.title("Oil Analysis Decision System")

# Upload file
uploaded_file = st.file_uploader("Upload Excel file", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.subheader("Original Data")
    st.dataframe(df)

    # Convert data to API format
    def convert_row(row):
        return {
            "ferro": row["Ferro"],
            "cobre": row["Cobre"],
            "silicio": row["Silício"],
            "sodio": row["Sódio"],
            "pq_index": row["PQ Index"],
            "kf_volumetrico": row["KF Volumétrico"],
            "visual": str(row["Visual"])
        }

    samples = df.apply(convert_row, axis=1).tolist()

    if st.button("Analyze Data"):
        response = requests.post(
            "http://127.0.0.1:8000/analyze-batch",
            json=samples
        )

        results = response.json()

        results_df = pd.DataFrame(results)

        final_df = pd.concat([df, results_df], axis=1)

        st.subheader("Results")
        st.dataframe(final_df)

        # Download option
        st.download_button(
            "Download Results",
            final_df.to_csv(index=False),
            "results.csv",
            "text/csv"
        )