# ==========================================
# BAGAS AI ASISTEN - PREMIUM LIGHT EDITION
# ==========================================
import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

# 1. TAMPILAN SUPER MODERN (LIGHT MODE)
def setup_ui():
    st.set_page_config(page_title="Bagas AI", page_icon="🚀", layout="wide")
    
    st.markdown("""
        <style>
        /* Sembunyikan Header Streamlit */
        /* header {visibility: hidden;} */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        /* Background & Font */
        .stApp {
            background-color: #F7F9FC;
            color: #1E293B;
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        }

        /* Header Bagas AI */
        .header-container {
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #6366F1 0%, #A855F7 100%);
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        }
        .header-title {
            color: white;
            font-size: 2.5rem;
            font-weight: 800;
            margin: 0;
            letter-spacing: -1px;
        }

        /* Chat Bubbles */
        [data-testid="stChatMessage"] {
            border-radius: 15px;
            padding: 15px;
            margin-bottom: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        
        /* User Bubble (Kanan) */
        [data-testid="stChatMessage"]:nth-child(even) {
            background-color: #FFFFFF !important;
            border: 1px solid #E2E8F0;
        }

        /* AI Bubble (Kiri) */
        [data-testid="stChatMessage"]:nth-child(odd) {
            background-color: #EEF2FF !important;
            border-left: 5px solid #6366F1;
        }

        /* Input Bar */
        .stChatInputContainer {
            padding-bottom: 20px;
        }
        
        /* Sidebar Cerah */
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
        }
        </style>
    """, unsafe_allow_html=True)

# 2. SISTEM MEMORI
def init_chat():
    if "messages" not in st.session_state:
        st.session_state.messages = [
            AIMessage(content="Halo bos Bagas! Saya asisten pribadi Anda. Siap membantu apa saja!")
        ]

# 3. FUNGSI UTAMA
def main():
    setup_ui()
    init_chat()

    # Header Atas
    st.markdown('<div class="header-container"><h1 class="header-title">🚀 BAGAS AI ASISTEN</h1></div>', unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.subheader("🔑 Pengaturan Kunci")
        api_key = st.text_input("Input API Key Anda:", type="password", placeholder="Paste di sini...")
        st.divider()
        if st.button("🗑️ Reset Chat"):
            st.session_state.messages = [AIMessage(content="Memory dihapus. Ada lagi yang bisa saya bantu?")]
            st.rerun()
        st.info("Dibuat khusus untuk Bagas - Versi Terbaharui 2026")

    # Tampilkan Chat
    for msg in st.session_state.messages:
        role = "assistant" if isinstance(msg, AIMessage) else "user"
        with st.chat_message(role, avatar="👤" if role == "user" else "🤖"):
            st.markdown(msg.content)

    # Input User
    if prompt := st.chat_input("Apa perintah Anda, Bagas?"):
        if not api_key:
            st.error("Waduh! Masukkan API Key dulu di sebelah kiri biar saya bisa mikir.")
            return

        # Tampilkan User Message
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        st.session_state.messages.append(HumanMessage(content=prompt))

        # Respon AI
        with st.chat_message("assistant", avatar="🤖"):
            try:
                llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=api_key)
                # Efek mengetik otomatis
                response = st.write_stream(llm.stream(st.session_state.messages))
                st.session_state.messages.append(AIMessage(content=response))
            except Exception as e:
                st.error(f"Gagal konek: Pastikan API Key benar. Error: {e}")

if __name__ == "__main__":
    main()
