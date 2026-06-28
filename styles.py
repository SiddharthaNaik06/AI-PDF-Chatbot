import streamlit as st

def load_css():
    st.markdown("""
    <style>

    /* Background */
    .stApp{
        background: #0f1117;
        color: white;
    }

    /* Sidebar */
    section[data-testid="stSidebar"]{
        background:#151924;
        border-right:1px solid rgba(255,255,255,.08);
    }

    /* Buttons */
    .stButton>button{
        width:100%;
        border-radius:14px;
        background:linear-gradient(90deg,#7c3aed,#8b5cf6);
        color:white;
        border:none;
        font-weight:600;
        padding:12px;
        transition:.25s;
    }

    .stButton>button:hover{
        transform:translateY(-2px);
        box-shadow:0 0 18px rgba(124,58,237,.45);
    }

    /* File uploader */
    [data-testid="stFileUploader"]{
        border:2px dashed #7c3aed;
        border-radius:18px;
        padding:20px;
        background:#181d2b;
    }

    /* Chat input */
    [data-testid="stChatInput"]{
        border-radius:18px;
    }

    /* Text input */
    input{
        border-radius:12px !important;
    }

    /* Success box */
    .stSuccess{
        border-radius:12px;
    }

    /* Error box */
    .stError{
        border-radius:12px;
    }

    /* Headers */
    h1{
        color:white;
        font-weight:800;
    }

    h2,h3{
        color:#c4b5fd;
    }

    </style>
    """, unsafe_allow_html=True)