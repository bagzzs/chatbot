# ==========================================
# MODERN AI CHATBOT INTERFACE (STREAMLIT + LANGCHAIN + GEMINI)
# Author: Senior Python Developer
# ==========================================

import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# -----------------------------------------------------------------------------
# 1. KONFIGURASI HALAMAN & CSS (UI/UX)
# -----------------------------------------------------------------------------
def setup_page_config():
    """Mengatur konfigurasi halaman Streamlit dan injeksi CSS kustom."""
    st.set_page_config(
        page_title="Gemini Pro Chat",
        page_icon="✨",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS untuk tampilan Dark Mode Elegan & Menyembunyikan elemen default
    st.markdown("""
        <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');
        
        /* Base Styles */
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        
        /* Background & Main Container */
        .stApp {
            background-color: #0E1117; /* Dark background */
            color: #FAFAFA;
        }
        
        /* Hide Streamlit Default Elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .stDeployButton {display:none;}
        
        /* Custom Header Styling */
        .main-header {
            text-align: center;
            padding: 2rem 0;
            background: linear-gradient(90deg, #4776E6 0%, #8E54E9 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
            font-size: 3rem;
            margin-bottom: 2rem;
        }
        
        /* Chat Input Styling */
        .stChatInputContainer textarea {
            background-color: #262730;
            color: #ffffff;
            border: 1px solid #4A4A4A;
        }
        
        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: #161B22;
            border-right: 1px solid #30363D;
        }
        
        /* Chat Message Styling Enhancements */
        .stChatMessage {
            background-color: transparent;
        }
        </style>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. MANAJEMEN SESSION STATE (MEMORY)
# -----------------------------------------------------------------------------
def init_session_state():
    """Inisialisasi history chat di session state jika belum ada."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Pesan pembuka default (opsional, agar tidak kosong saat pertama buka)
    if len(st.session_state.messages) == 0:
        st.session_state.messages.append(
            AIMessage(content="Halo! Saya adalah asisten AI Anda. Ada yang bisa saya bantu hari ini?")
        )

# -----------------------------------------------------------------------------
# 3. LOGIKA SIDEBAR & API SETUP
# -----------------------------------------------------------------------------
def render_sidebar():
    """Merender sidebar untuk input API Key dan kontrol."""
    with st.sidebar:
        st.title("⚙️ Konfigurasi")
        st.markdown("---")
        
        api_key = st.text_input(
            "Google Gemini API Key",
            type="password",
            placeholder="Tempel API Key di sini...",
            help="Dapatkan API Key di: https://aistudio.google.com/"
        )
        
        st.markdown("---")
        
        # Tombol Clear Chat
        if st.button("🗑️ Hapus Percakapan", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
            
        st.markdown("### Info")
        st.info(
            "Website ini menggunakan model **Gemini 1.5 Flash** "
            "untuk respons yang cepat dan akurat."
        )
        
    return api_key

# -----------------------------------------------------------------------------
# 4. FUNGSI UTAMA LLM (LANGCHAIN)
# -----------------------------------------------------------------------------
def get_llm_response(messages, api_key):
    """
    Menginisialisasi model dan menghasilkan respons streaming.
    
    Args:
        messages: List riwayat pesan.
        api_key: Kunci API Google.
        
    Yields:
        Chunks teks dari respons AI.
    """
    try:
        # Inisialisasi Model Gemini via LangChain
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash", 
            google_api_key=api_key,
            temperature=0.7,
            convert_system_message_to_human=True 
        )
        
        # Streaming response
        # Kita pass history pesan langsung ke model
        return llm.stream(messages)
        
    except Exception as e:
        return f"Error: {str(e)}"

# -----------------------------------------------------------------------------
# 5. MAIN APPLICATION LOOP
# -----------------------------------------------------------------------------
def main():
    setup_page_config()
    init_session_state()
    
    # 1. Judul Halaman
    st.markdown('<h1 class="main-header">✨ Gemini AI Assistant</h1>', unsafe_allow_html=True)
    
    # 2. Render Sidebar & Ambil API Key
    google_api_key = render_sidebar()
    
    # 3. Render Chat History (Pesan Sebelumnya)
    for msg in st.session_state.messages:
        # Menentukan avatar dan role berdasarkan tipe pesan
        if isinstance(msg, HumanMessage):
            with st.chat_message("user", avatar="👤"):
                st.markdown(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant", avatar="✨"):
                st.markdown(msg.content)

    # 4. Handle User Input
    if user_input := st.chat_input("Ketik pesan Anda di sini..."):
        
        # Validasi API Key
        if not google_api_key:
            st.warning("⚠️ Silakan masukkan Google API Key di sidebar terlebih dahulu.")
            st.stop()
            
        # Tampilkan pesan user segera
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_input)
        
        # Simpan pesan user ke session state (Memory)
        st.session_state.messages.append(HumanMessage(content=user_input))
        
        # 5. Generate & Stream AI Response
        with st.chat_message("assistant", avatar="✨"):
            # Placeholder untuk efek mengetik
            response_placeholder = st.empty()
            full_response = ""
            
            try:
                # Memanggil fungsi generator
                stream_generator = get_llm_response(st.session_state.messages, google_api_key)
                
                # Menggunakan st.write_stream untuk handling stream otomatis (Streamlit 1.32+)
                # Namun untuk kontrol penuh, kita iterasi manual agar bisa update session state dengan bersih
                
                if isinstance(stream_generator, str): # Jika error mengembalikan string
                    st.error(stream_generator)
                else:
                    full_response = st.write_stream(stream_generator)
            
            except Exception as e:
                st.error(f"Terjadi kesalahan koneksi: {e}")
        
        # Simpan respons AI ke session state (Memory)
        if full_response:
            st.session_state.messages.append(AIMessage(content=full_response))

if __name__ == "__main__":
    main()

