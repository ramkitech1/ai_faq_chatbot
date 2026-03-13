import sys
from pathlib import Path
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))

from src.chatbot import FAQChatbot


chatbot = FAQChatbot("dataset/faq.csv")

st.title("AI FAQ Chatbot")

st.write("Ask a question related to account, orders, or payments.")


user_question = st.text_input("Enter your question")

if user_question:

    response = chatbot.get_response(user_question)

    st.success(response)