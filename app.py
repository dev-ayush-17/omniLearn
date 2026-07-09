from ai.assistant import StudentAssistant
import streamlit as st
import os, tempfile
from rag import ingest_document


st.set_page_config(
    page_title = "AI Student Assistant",
    page_icon = "🎓",
    layout = "wide"
)

@st.cache_resource
def get_assistant():
    return StudentAssistant()

assistant = get_assistant()


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:
    st.header("📚 Knowledge Base")
    st.markdown("Upload PDFs to let the AI learn from your documents")

    uploaded_file = st.file_uploader("Choose a PDF File", type=["pdf"])

    if uploaded_file is not None:
        if st.button("Process Document"):
            with st.spinner("Ingesting document into vector  database..."):

                with tempfile.NamedTemporaryFile(
                    delete= False, suffix= ".pdf"
                ) as tmp_file:
                    tmp_file.write(uploaded_file.getvalue())
                    tmp_path = tmp_file.name

                result_msg = ingest_document(tmp_path, uploaded_file.name)

                os.unlink(tmp_path)

                st.success(result_msg)


    st.divider()
    st.markdown("### How it works")
    st.markdown("1. Documents are split into chunks.\n2. Chunks are converted to embeddings.\n3. The Agent searches the DB when you ask questions.")



st.title("🎓 AI Student Assistant")
st.markdown("Welcome! I'm your AI assistant. I can calculate things, check the time, read files, summarize text, and **search your uploaded documents**.")


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("What can I help you with today?"):

    st.chat_message("user").markdown(prompt)

    with st.spinner("Thinking and potentially using tools...."):
        response_content = assistant.process_chat(prompt, st.session_state.messages)

    st.session_state.messages.append({"role": "user", "content": "prompt"})

    with st.chat_message("assistant"):
        st.markdown(response_content)


    st.session_state.messages.append({"role": "assistant", "content": response_content})