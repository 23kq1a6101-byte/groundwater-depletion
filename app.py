import streamlit as st

from config import APP_NAME

# ===========================
# Import Pages
# ===========================

from pages.dashboard import show_dashboard
from pages.documents import show_documents
from pages.chat import show_chat
from pages.summary import show_summary
from pages.analytics import show_analytics
from pages.settings import show_settings

# ===========================
# Streamlit Config
# ===========================

st.set_page_config(
    page_title="Groundwater Depletion Monitoring System",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===========================
# Sidebar
# ===========================

st.sidebar.title("💧 Groundwater Depletion AI")

pages = {

    "🏠 Dashboard": show_dashboard,

    "📂 Water Resources": show_documents,

    "🤖 AI Assistant": show_chat,

    "📄 Groundwater Report": show_summary,

    "📊 Water Analytics": show_analytics,

    "⚙ Settings": show_settings
}

selected_page = st.sidebar.radio(
    "Navigation",
    list(pages.keys())
)

# ===========================
# Load Selected Page
# ===========================

pages[selected_page]()