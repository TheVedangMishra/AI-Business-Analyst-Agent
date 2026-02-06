from ui.styles import CUSTOM_CSS 
import streamlit as st

# DEPRECATED: Header is now handled in app.py main() to ensure set_page_config is first
def render_header():
    pass 

def render_sidebar():
    with st.sidebar:
        st.markdown("""
            <h2 style='color: #22C55E; font-weight: 800; text-align: center; margin-bottom: 1.5rem;'>
                ⚙️ Control Hub
            </h2>
        """, unsafe_allow_html=True)
        
        # Check if key exists in env
        import os
        key_in_env = os.getenv("GOOGLE_API_KEY")
        
        if not key_in_env:
            st.warning("🔑 Google API Key Required")
            api_key = st.text_input("Enter Google Gemini Key", type="password")
        else:
            st.success("✅ Gemini Connected")
            api_key = key_in_env
            
        st.markdown("---")
        st.markdown("### 📈 **System Status**")
        col1, col2 = st.columns(2)
        with col1:
            st.caption("🟢 **Core Engine**")
            st.caption("Online")
        with col2:
            st.caption("🟢 **Gemini AI**")
            st.caption("Active")
        
        st.markdown("---")
        st.markdown("### 🚀 **Features**")
        st.caption("✨ Automated Analysis")
        st.caption("📊 Data Visualization")
        st.caption("💡 Smart Insights")
        st.caption("📈 Strategic Planning")
        
        st.markdown("---")
        st.markdown("""
            <div style='text-align: center; margin-top: 2rem; padding: 1rem; 
                        background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(191, 144, 0, 0.08));
                        border-radius: 12px; border: 1px solid rgba(34, 197, 94, 0.2);'>
                <p style='color: #22C55E; font-weight: 700; margin: 0;'>Version 2.3.0</p>
                <p style='color: #6B8E23; font-size: 0.85rem; margin: 0.25rem 0 0 0;'>Gemini Edition</p>
            </div>
        """, unsafe_allow_html=True)
        
        return api_key
