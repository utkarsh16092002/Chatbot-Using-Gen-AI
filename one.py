import os
from langchain.llms import OpenAI


import streamlit as st

os.environ["OPENAI_API_KEY"]="sk"# Enter your API Key 

st.title("Langcahin Demo with OPEN AI")
input_text=st.text_input("sreach the  topi is used")

llm= OpenAI(openai_api_key =os.environ["OPENAI_API_KEY"],temperature=0.8)

if input_text:
    st.write(llm(input_text))
