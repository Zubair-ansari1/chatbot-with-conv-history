import time

import streamlit as st
from langchain_community.chat_message_histories.sql import SQLChatMessageHistory
from langchain_core.messages import HumanMessage

from chatbot import chatbot_with_history

st.title("Chatbot with conversation history")

st.info(
    "Local SQLiteDB is used for storing chat history instead of Memory for persistence. SessionId: 'abc'"
)


# retrieve all chat history to show all the chats of specific sessions in the UI
def show_chat_history(session_id: str):
    try:
        history = SQLChatMessageHistory(
            session_id, connection="sqlite:///chat_history.db"
        )

        return history.messages  # return the stored messages list
    except Exception as e:
        print("Error:", str(e))


chat_history = show_chat_history("abc")
if chat_history:
    for msg in chat_history:  # loop through all the messages and write on UI
        if isinstance(msg, HumanMessage):
            role = "human"
        else:
            role = "ai"
        with st.chat_message(role):
            st.markdown(msg.content)  # print msg content in UI


user_input = st.chat_input("Enter your query here:", max_chars=100)

if user_input:
    with st.chat_message("human"):
        st.markdown(user_input)

    config = {"configurable": {"session_id": "abc"}}

    with st.chat_message("ai"):

        def ai_message():
            for message_chunk in chatbot_with_history.stream(
                {"query": user_input}, config=config
            ):
                yield message_chunk
                time.sleep(0.02)

        st.write_stream(ai_message())
