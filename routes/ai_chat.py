import streamlit as st
st.set_page_config(layout="wide", page_title="AI Chat with News", page_icon="🕵️‍♂️", initial_sidebar_state="collapsed")
from llama_index.llms.gemini import Gemini
from llama_index.embeddings.gemini import GeminiEmbedding
from llama_index.core import VectorStoreIndex
from llama_index.core import Settings
from llama_index.core.schema import Document
from routes.component.header import render_header
from api.backend import news_feed_index_search_api
import os 
import dotenv
dotenv.load_dotenv()

render_header("")


if "chat_engine" not in st.session_state.keys():
    with st.spinner(text="Loading and indexing the Documents – hang tight! This should take 1-2 minutes."):

        Settings.llm = Gemini(model="models/gemini-1.5-flash-002",api_key=os.getenv("GEMINI_API_KEY"))
        Settings.embed_model  = GeminiEmbedding(api_key=os.getenv("GEMINI_API_KEY"))  # Fix typo

        documents = []
    

        text = news_feed_index_search_api({
            "search_query": f"{st.session_state.id_for_ai}",
            "size": 1,
            "skip": 0,
            "type":"index"
        })
        
        documents.append(Document(text=text["data"][0]["content"]["original_text"], id = text["data"][0]["id"]))

        index = VectorStoreIndex.from_documents(documents=documents)

    st.session_state.chat_engine = index.as_chat_engine(chat_mode="context", verbose=True)
    

def stream_response(streaming_response):
    response_placeholder = st.empty()
    full_response = ""
    for token in streaming_response.response_gen:
        full_response += token
        response_placeholder.markdown(full_response + "▌")
    response_placeholder.markdown(full_response)
    return full_response


st.title(f"Chat With The News")

if "messages" not in st.session_state.keys():
    st.session_state.messages = [
        {"role": "assistant", "content": "Ask me questions ..."}
    ]
prompt = st.chat_input("Your question")

if prompt:  
    st.session_state.messages.append({"role": "user", "content": prompt})

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if st.session_state.messages and st.session_state.messages[-1]["role"] != "assistant":   
    with st.spinner("Thinking..."):
        response_iter = st.session_state.chat_engine.stream_chat(prompt)
        full_response = stream_response(response_iter)        
        st.session_state.messages.append({"role": "assistant", "content": full_response})
