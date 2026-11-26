import os
import streamlit as st
from langchain_openai import ChatOpenAI

# Set your actual OpenAI API key (or set it in your environment variables)
os.environ["OPENAI_API_KEY"] = "your-actual-api-key-here"

st.title("LangChain Demo with OpenAI")
input_text = st.text_input("Enter your prompt:")

# Initialize modern chat model
llm = ChatOpenAI(temperature=0.8, model="gpt-4o-mini")

if input_text:
    response = llm.invoke(input_text)
    st.write(response.content)
