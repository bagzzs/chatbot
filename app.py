import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

# ==========================================
# 🔑 TANAM API KEY DI SINI BIAR GAK RIBET
# ==========================================
MY_SECRET_API_KEY = "AIzaSyAFywdiRdSUECaxjefvelGkhX6JqBKbkcI" 

def setup_ui():
    st.set_page_config(page_title="Bagas AI", page_icon="🚀", layout="wide")
    st.markdown("""
        <style>
        .stApp { background-color: #F7F9FC; color: #1E293B; }
        .header-container {
            text-align: center; padding: 25px;
            background: linear-gradient(135deg, #6366F1 0%, #A855F7 100%);
            border-radius: 15px; margin-bottom: 25px; color: white;
        }
        [data-testid="stChatMessage"] { border-radius: 15px; margin-bottom: 10px; }
        /* Chat Bagas (User) */
        [data-testid="stChatMessage"]:nth-child(even) { background-color: #FFFFFF !important; border: 1px solid #E2E8F0; }
        /* Chat Asisten (AI) */
        [data-testid="stChatMessage"]:nth-child(odd) { background-color: #EEF2FF !important; border-left: 5px solid #6366F1; }
        </style>
    """, unsafe_allow_html=True)

def main():
    setup_ui()
    
    if "messages" not in st.session_state:
        st.session_state.messages = [AIMessage(content="Halo bos Bagas! Saya sudah aktif. Mau tanya apa hari ini?")]

    st.markdown('<div class="header-container"><h1>🚀 BAGAS AI ASISTEN</h1></div>', unsafe_allow_html=True)

    # Tampilkan History
    for msg in st.session_state.messages:
        role = "assistant" if isinstance(msg, AIMessage) else "user"
        with st.chat_message(role, avatar="👤" if role == "user" else "🤖"):
            st.markdown(msg.content)

    # Input Chat
    if prompt := st.chat_input("Apa perintah Anda, Bagas?"):
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        st.session_state.messages.append(HumanMessage(content=prompt))

        with st.chat_message("assistant", avatar="🤖"):
            try:
                # MENGGUNAKAN MODEL 'gemini-pro' BIAR LEBIH STABIL DARI ERROR 404
                llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=MY_SECRET_API_KEY)
                response = st.write_stream(llm.stream(st.session_state.messages))
                st.session_state.messages.append(AIMessage(content=response))
            except Exception as e:
                st.error(f"Aduh Bos, ada kendala: {e}")

if __name__ == "__main__":
    main()
    
