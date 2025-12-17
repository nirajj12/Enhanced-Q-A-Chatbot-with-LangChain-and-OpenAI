import streamlit as st
import openai
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


import os
from dotenv import load_dotenv

load_dotenv()

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Q&A Chatbot App"

#Prompt Template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant.please respond to the user query as best as you can."),
        ("user","Question: {question}")
    ]
)
def generate_response(question,api_key,llm,temperature,max_tokens):
    openai.api_key = api_key
    llm=ChatOpenAI(model=llm)
    output_parser=StrOutputParser()
    chain=prompt | llm | output_parser
    answer=chain.invoke({"question":question})
    return answer

#title of the app
st.title("Enhanced Q&A Chatbot with LangChain and OpenAI")
st.sidebar.title("Settings")
api_key=st.sidebar.text_input("Enter your OpenAI API Key",type="password")

#dropdown to select model
llm=st.sidebar.selectbox("Select an open AI Model",["gpt-4o","gpt-4","gpt-3.5-turbo","gpt-3.5-turbo-16k"])
temperature=st.sidebar.slider("Select Temperature",0.0,1.0,0.7,0.1)
max_tokens=st.sidebar.slider("Select Max Tokens",min_value=50,max_value=300,value=150)

st.write("Go ahead and ask any question!")
user_inputs=st.text_input("You:")

if user_inputs:
    response=generate_response(user_inputs,api_key,llm,temperature,max_tokens)
    st.write("response:",response)
else:
    st.write("Please provide query")    
    