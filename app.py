import streamlit as st
from rag_pipeline import ask_question

st.title("📄 Local Document Question Answering (RAG)")

# store chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

question = st.text_input("Ask a question about the document")

if question:
    answer = ask_question(question)

    st.session_state.chat_history.append(("You", question))
    st.session_state.chat_history.append(("AI", answer))

# display conversation
for role, text in st.session_state.chat_history:
    if role == "You":
        st.write(f"🧑 **You:** {text}")
    else:
        st.write(f"🤖 **AI:** {text}")