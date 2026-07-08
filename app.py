from ai.assistant import StudentAssistant
import streamlit as st

st.set_page_config(
    page_title = "AI Student Assistant",
    page_icon = "🎓",
)

st.title("AI Student Assistant")

if "assistant" not in st.session_state:
    st.session_state.assistant = StudentAssistant()

assistant = st.session_state.assistant

for message in assistant.get_chat_history():
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_prompt = st.chat_input("Ask me anything....")

if user_prompt:
    with st.chat_message("user"):
        st.markdown(user_prompt)

    response = assistant.send_message(user_prompt)

    with st.chat_message("assistant"):
        st.markdown(response)