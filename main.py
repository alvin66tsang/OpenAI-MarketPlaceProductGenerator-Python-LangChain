import streamlit as st
import os
from dotenv import load_dotenv
from marketplace_product_generator import generate_marketplace_product

load_dotenv()

st.title("Marketplace Product Assistant")

with st.sidebar:
    openai_api_key = st.text_input("Enter OpenAI API key:" , type="password", value=os.getenv("OPENAI_API_KEY"))
    st.markdown("[Get you API key here](https://platform.openai.com/api-keys)")

product_title = st.text_input("Enter your product title here")

submit = st.button("Generate")


if submit and not openai_api_key:
    st.info("Openai API Key is required!")
    st.stop()

if submit and not product_title:
    st.info("Product title is required!")
    st.stop()

if submit:
    with st.spinner("Generating product data for you..."):
        result = generate_marketplace_product(product_title, openai_api_key)
    st.divider()
    left_column, right_column = st.columns(2)
    with left_column:
        for idx, title in enumerate(result.titles):
            st.markdown(f"##### Marketplace Product Title {idx+1}")
            st.write(title)
    with right_column:
        st.markdown("##### Marketplace Product Description")
        st.write(result.content)