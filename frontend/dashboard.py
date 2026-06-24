import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.keygen import generate_keys
from src.signer import sign_data

st.title("Digital Signature System")

menu = st.sidebar.selectbox(
    "Action",
    ["Generate Keys", "Sign File"]
)

if menu == "Generate Keys":

    st.header("Generate RSA Keys")

    if st.button("Generate Keys"):
        generate_keys()
        st.success("Keys generated successfully.")

elif menu == "Sign File":

    st.header("Sign File")

    uploaded_file = st.file_uploader(
        "Upload a file"
    )

    if uploaded_file:

        file_data = uploaded_file.read()

        if st.button("Sign File"):

            signature = sign_data(file_data)

            st.success("File signed successfully.")

            st.download_button(
                label="Download Signature",
                data=signature,
                file_name=f"{uploaded_file.name}.sig",
                mime="application/octet-stream"
            )