Chatbot
---

Conversational Chatbot with conversation history using local SQLite DB for persistence, message history trimming.
Built using Langchain and streamlit

LLM
---

Groq API is used for interact with LLM.

model: `GPT-OSS-120B`

Features
---

- Persistent Chat History (SQLite database)

- Automatic Memory Trimming (30 messages max)

- Streaming Responses

Environment Variables
--

GROQ API KEY: `GROQ_API_KEY`

Quickstart
--

run this on terminal: `pip install -r requirements.txt`

run the app: `streamlit run app.py`
