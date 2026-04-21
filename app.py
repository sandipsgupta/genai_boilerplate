import streamlit as st
import json
import time
from service import GenAIService

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="GenAI Assistant",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- LOAD CONFIG & SERVICE ---
@st.cache_resource
def load_config():
    with open("config.json", "r") as config_file:
        return json.load(config_file)

@st.cache_resource
def get_service():
    return GenAIService(load_config())

ai_service = get_service()

# --- SIDEBAR (SETTINGS & RAG) ---
# We keep all sidebar elements in one single block so they render nicely together
with st.sidebar:
    st.title("⚙️ Settings")
    st.selectbox("Select Model", ["Model A", "Model B", "Model C"])
    st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
    
    st.divider()
    st.subheader("📚 Knowledge Base (RAG)")
    
    # 1. File Uploader for RAG
    uploaded_file = st.file_uploader("Upload a text file", type=["txt"])
    if uploaded_file is not None:
        text_content = uploaded_file.read().decode("utf-8")
        with st.spinner("Embedding document..."):
            result_msg = ai_service.ingest_text(text_content)
            st.success(result_msg)
            
    # 2. Toggle to use the uploaded knowledge
    # This defines the variable BEFORE the chat input needs it
    use_rag = st.toggle("Enable RAG (Use uploaded files)", value=False)
    
    st.divider()
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = [{"role": "assistant", "content": "Chat cleared! How can I help?"}]
        st.rerun()

# --- MAIN CHAT INTERFACE ---
st.title("✨ GenAI Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! How can I help you build something amazing today?"}]

# Display previous chat messages
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "✨"
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])

# Chat input block
if prompt := st.chat_input("Type your message here..."):
    # 1. Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.write(prompt)

    # 2. Fetch and show AI response
    with st.chat_message("assistant", avatar="✨"):
        with st.spinner("Thinking..."):
            # Notice we are now safely passing the use_rag variable here!
            response = ai_service.generate_response(prompt, use_rag=use_rag)
            
        def stream_text():
            for word in response.split(" "):
                yield word + " "
                time.sleep(0.05)
                
        full_response = st.write_stream(stream_text)
    
    # 3. Save AI response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})