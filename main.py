import streamlit as st
import pandas as pd
from io import BytesIO

st.title("Excel Processing App")

st.write("Upload an Excel file → Process → Download Output")

# Upload section
uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:
    # Read file
    df = pd.read_excel(uploaded_file)

    st.write("### Preview of uploaded file")
    st.dataframe(df.head())

    # -----------------------------------
    #   PROCESSING LOGIC GOES HERE
    # -----------------------------------
    # Example: Add a new column
    df["New_Column"] = df[df.columns[0]] * 2

    # Convert processed dataframe to excel for download
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name="Output")

    processed_data = output.getvalue()

    st.download_button(
        label="Download Processed Excel",
        data=processed_data,
        file_name="processed_output.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
