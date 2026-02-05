import os

import boto3
import streamlit as st
from dotenv import load_dotenv
try:
    from langchain_core.prompts import PromptTemplate
except ImportError:
    from langchain.prompts import PromptTemplate

try:
    from langchain_community.llms import Bedrock
except ImportError:
    from langchain.llms.bedrock import Bedrock

load_dotenv()

#Bedrock client

region = os.getenv("region")
if not region:
    st.error("Missing Bedrock region. Set 'region' in your .env file.")
    st.stop()

bedrock_client = boto3.client(
    service_name="bedrock-runtime",
    region_name=region,
)

model_id = os.getenv("model_id", "mistral.mistral-large-3-675b-instruct")


llm = Bedrock(
    model_id=model_id,
    client=bedrock_client,
    model_kwargs={"temperature": 0.9},
)


def my_chatbot(language, user_text):
    prompt = PromptTemplate(
        input_variables=["language", "user_text"],
        template="You are a chatbot. You are in {language}.\n\n{user_text}"
    )

    bedrock_chain = prompt | llm
    response = bedrock_chain.invoke({"language": language, "user_text": user_text})

    if isinstance(response, dict) and "text" in response:
        return response["text"]

    return getattr(response, "content", response)


st.title("Bedrock Chatbot Demo")

with st.sidebar.form("chat_form"):
    language = st.selectbox("Language", ["english", "spanish", "hindi"])
    user_text = st.text_area(label="what is your question?", max_chars=100)
    submitted = st.form_submit_button("Ask")

if submitted and user_text:
    response = my_chatbot(language, user_text)
    st.write(response)
elif submitted:
    st.warning("Please enter a question before submitting.")