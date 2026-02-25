from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

##env variables call
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
##Langsmith tracking

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"

##creating chatbot

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant that helps people find information."),
        ("user","Question:{question}"),
    ]
)

#streamlit
st.title("Simple Chatbot with Langchain and OpenAI")
user_input=st.text_input("Ask a question:")

#open AI LLM model
llm=ChatOpenAI(model_name="gpt-3.5-turbo",temperature=0)
output_parser=StrOutputParser()

##chain
chain=prompt | llm | output_parser

if user_input:
    response=chain.invoke({"question":user_input})
    st.write("Answer:",response)
