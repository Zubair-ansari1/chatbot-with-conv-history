from dotenv import load_dotenv
from langchain_community.chat_message_histories.sql import SQLChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_groq import ChatGroq

load_dotenv()

# mention your API key in .env as GROQ_API_KEY="<API_KEY>"
llm = ChatGroq(model="openai/gpt-oss-120b")

system_prompt = """You are a helpful Assistant and good in conversation with humans.
                You can engage in conversation if user doesn't ask any specific query.
                You can answer diverse questions if user asks specifc query.
                Use the chat_history which will be useful for conversation.
                Keep your response concise, accurate, brief, and
                NOT more than 100 words."""

prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessage(content=system_prompt),
        MessagesPlaceholder(
            variable_name="chat_history"
        ),  # placeholder where chat_history will be sent while invoking chatbot
        ("human", "{query}"),
    ]
)

parser = StrOutputParser()


def get_session_id(session_id: str) -> BaseChatMessageHistory:
    try:
        history = SQLChatMessageHistory(
            session_id, connection="sqlite:///chat_history.db"
        )  # mention your local DB path
        if len(history.messages) > 30:
            history.messages = history.messages[-30:]
            # If messages list length exceeds N it will only send last N messages to LLM to orevent large number of token usage
        return history
    except Exception as e:
        print("Error:", str(e))


chain = prompt | llm | parser

chatbot_with_history = RunnableWithMessageHistory(
    chain,
    get_session_id,
    input_messages_key="query",
    history_messages_key="chat_history",
)

# ====================== Testing ==================
# config = {"configurable": {"session_id": "abc"}}

# result = chatbot_with_history.invoke(
#     {"query": [HumanMessage(content="hello my name is badmos")]}, config=config
# )
# print(result)

# while True:
#     query = input("Human:")
#     if query.lower() in ["q", "quit", "bye", "exit"]:
#         break

#     result = chatbot_with_history.invoke(
#         {"query": [HumanMessage(content=query)]}, config=config
#     )
#     print("AI:", result)

# print(get_session_id("abc"))
