import streamlit as st
import pandas as pd
import os
import sys

# Add parent directory to path to import agents
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.orchestrator import Orchestrator
from ui.components import render_header, render_sidebar

# Set page config
st.set_page_config(page_title="AI Business Analyst", layout="wide", page_icon="🌿")

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "home"
if "uploaded_df" not in st.session_state:
    st.session_state.uploaded_df = None
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = None
if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

def render_footer():
    """Render the footer with made by Vedang"""
    st.markdown("""
        <div class='footer-container'>
            <div class='footer-divider'></div>
            <div class='footer-text'>Powered by Advanced AI Intelligence</div>
            <div class='footer-credit'>✨ Made by Vedang ✨</div>
            <div class='footer-divider'></div>
            <div class='footer-text' style='font-size: 0.85rem; margin-top: 1rem;'>
                © 2026 AI Business Analyst Agent | Transforming Data Into Decisions
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_header_main():
    """Render the main header"""
    gemini_model = "gemini-1.5-flash"
    gemini_display = "Gemini 1.5 Flash"
    
    st.markdown(f"""
        <div class="custom-header-container">
            <div class="header-content">
                <h1 class="header-title">
                    🌿 AI Business Analyst
                </h1>
                <p class="header-subtitle">
                    🚀 Advanced Data Analysis & Strategic Intelligence Platform
                </p>
                <div class="gemini-version-badge">
                    {gemini_display}
                </div>
            </div>
            <div class="header-meta">
                <div class="one-step-badge">
                    <span>🎯</span>
                    One Step Analyst Solution
                </div>
                <div class="meta-item">
                    <span class="live-dot"></span> System Active
                </div>
                <div class="meta-item">
                    ✨ Real-time Processing
                </div>
                <div class="meta-item">
                    🎯 ML-Powered Analytics
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def show_home_page():
    """Display the home/main page"""
    render_header_main()
    
    # Add feature badges and quick action button
    col_badges, col_btn = st.columns([3, 1])
    with col_badges:
        st.markdown("""
            <div style='margin: 1.5rem 0;'>
                <span class='feature-badge'>⚡ Real-time Processing</span>
                <span class='feature-badge'>🔒 Secure Analysis</span>
                <span class='feature-badge'>📊 Multi-format Support</span>
            </div>
        """, unsafe_allow_html=True)
    with col_btn:
        st.write("##")
        if st.button("📤 Upload Files", use_container_width=True, key="quick_upload"):
            st.session_state.page = "upload"
            st.rerun()

    # Add informational section with expander
    with st.expander("ℹ️ **About AI Business Analyst Agent**", expanded=True):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
                <div class='data-card'>
                    <div class='card-title'>🎯 What is This?</div>
                    <div class='progress-bar'></div>
                    <p style='color: #6B8E23; line-height: 1.8; font-size: 0.95rem;'>
                    The <strong>AI Business Analyst Agent</strong> is an intelligent platform that leverages 
                    <strong>Google Gemini 1.5 Flash</strong> AI to automatically analyze your business data, 
                    generate actionable insights, and provide strategic recommendations in minutes—not days.
                    </p>
                    <ul class='feature-list'>
                        <li>Instant Data Analysis</li>
                        <li>AI-Powered Insights</li>
                        <li>Automated Reports</li>
                        <li>Visual Analytics</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div class='data-card'>
                    <div class='card-title'>💡 Why Use This Agent?</div>
                    <div class='progress-bar'></div>
                    <ul class='feature-list'>
                        <li><strong>Save Time:</strong> Minutes instead of hours</li>
                        <li><strong>AI Intelligence:</strong> Advanced pattern recognition</li>
                        <li><strong>Data-Driven:</strong> Decisions backed by analytics</li>
                        <li><strong>Easy to Use:</strong> No coding required</li>
                        <li><strong>Scalable:</strong> Handle large datasets</li>
                        <li><strong>Cost-Effective:</strong> Replace multiple tools</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
    
    # Add quick benefits section
    st.markdown("""
        <div class='data-card' style='background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(191, 144, 0, 0.05)); margin: 1.5rem 0;'>
            <div class='card-title'>🚀 Key Benefits</div>
            <div class='progress-bar'></div>
    """, unsafe_allow_html=True)
    
    col_b1, col_b2, col_b3, col_b4 = st.columns(4)
    
    with col_b1:
        st.markdown("""
            <div style='text-align: center; padding: 1.5rem; background: rgba(34, 197, 94, 0.08); border-radius: 12px; border: 1px solid rgba(34, 197, 94, 0.2);'>
                <div style='font-size: 2rem; margin-bottom: 0.5rem;'>🔐</div>
                <div style='color: #22C55E; font-weight: 800; font-size: 0.95rem;'>Enterprise Grade</div>
                <div style='color: #6B8E23; font-size: 0.85rem; margin-top: 0.5rem;'>Professional insights</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col_b2:
        st.markdown("""
            <div style='text-align: center; padding: 1.5rem; background: rgba(34, 197, 94, 0.08); border-radius: 12px; border: 1px solid rgba(34, 197, 94, 0.2);'>
                <div style='font-size: 2rem; margin-bottom: 0.5rem;'>🧠</div>
                <div style='color: #22C55E; font-weight: 800; font-size: 0.95rem;'>Smart AI</div>
                <div style='color: #6B8E23; font-size: 0.85rem; margin-top: 0.5rem;'>Powered by Gemini</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col_b3:
        st.markdown("""
            <div style='text-align: center; padding: 1.5rem; background: rgba(34, 197, 94, 0.08); border-radius: 12px; border: 1px solid rgba(34, 197, 94, 0.2);'>
                <div style='font-size: 2rem; margin-bottom: 0.5rem;'>📊</div>
                <div style='color: #22C55E; font-weight: 800; font-size: 0.95rem;'>Visual Reports</div>
                <div style='color: #6B8E23; font-size: 0.85rem; margin-top: 0.5rem;'>Beautiful charts & graphs</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col_b4:
        st.markdown("""
            <div style='text-align: center; padding: 1.5rem; background: rgba(34, 197, 94, 0.08); border-radius: 12px; border: 1px solid rgba(34, 197, 94, 0.2);'>
                <div style='font-size: 2rem; margin-bottom: 0.5rem;'>🎯</div>
                <div style='color: #22C55E; font-weight: 800; font-size: 0.95rem;'>Actionable</div>
                <div style='color: #6B8E23; font-size: 0.85rem; margin-top: 0.5rem;'>Ready-to-use insights</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Add use cases section
    st.markdown("""
        <div class='data-card' style='margin: 1.5rem 0;'>
            <div class='card-title'>💼 Use Cases</div>
            <div class='progress-bar'></div>
    """, unsafe_allow_html=True)
    
    use_cases = {
        "📈 Sales Analytics": "Analyze sales trends, identify top performers, forecast revenue",
        "🛍️ Customer Insights": "Understand customer behavior, segment markets, improve retention",
        "📊 Financial Analysis": "Track financial metrics, budget planning, cost optimization",
        "🎯 Marketing Performance": "Measure campaign effectiveness, ROI analysis, audience insights",
        "🏭 Operations": "Efficiency metrics, resource optimization, process improvement",
        "📉 Risk Assessment": "Identify risks, anomaly detection, predictive analysis"
    }
    
    cols = st.columns(3)
    for idx, (title, desc) in enumerate(use_cases.items()):
        with cols[idx % 3]:
            st.markdown(f"""
                <div style='padding: 1rem; background: rgba(34, 197, 94, 0.05); border-left: 4px solid #22C55E; border-radius: 8px; margin-bottom: 0.8rem;'>
                    <div style='color: #22C55E; font-weight: 800; margin-bottom: 0.5rem;'>{title}</div>
                    <div style='color: #6B8E23; font-size: 0.9rem;'>{desc}</div>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def show_upload_page():
    """Display the upload and analysis page"""
    # Header with back button
    col_back, col_title = st.columns([1, 5])
    with col_back:
        if st.button("← Back", use_container_width=True, key="back_to_home"):
            st.session_state.page = "home"
            st.session_state.uploaded_df = None
            st.session_state.uploaded_files = None
            st.session_state.analysis_results = None
            st.rerun()
    
    with col_title:
        st.markdown("""
            <div style='text-align: center; margin: 1rem 0;'>
                <h2 style='color: #22C55E; font-size: 2rem; font-weight: 800; margin: 0;'>
                    📊 Analysis & Insights
                </h2>
                <p style='color: #6B8E23; margin: 0.5rem 0 0 0;'>Upload data to get started with intelligent analysis</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.write("---")
    
    # Data Ingestion Section
    st.markdown("""
        <div class='data-card'>
            <div class='card-title'>📥 Data Ingestion Hub</div>
            <div class='progress-bar'></div>
    """, unsafe_allow_html=True)
    
    col_input, col_meta = st.columns([2, 1], gap="medium")
    
    with col_input:
        st.markdown("**📤 Upload your data files** (CSV, Excel, or XLS format)")
        uploaded_files = st.file_uploader(
            "Upload Data Files",
            type=["csv", "xlsx", "xls"], 
            accept_multiple_files=True,
            label_visibility="collapsed"
        )
    
    # DataFrame Holder
    df = None
    if uploaded_files:
        try:
            df_list = []
            for f in uploaded_files:
                # Check file extension
                if f.name.endswith('.csv'):
                    df_list.append(pd.read_csv(f))
                elif f.name.endswith(('.xlsx', '.xls')):
                    df_list.append(pd.read_excel(f))
            
            if len(df_list) > 1:
                df = pd.concat(df_list, ignore_index=True)
                merge_msg = f"✓ Merged {len(df_list)} sources"
            elif len(df_list) == 1:
                df = df_list[0]
                merge_msg = "✓ Single source loaded"
            
            st.session_state.uploaded_df = df
            st.session_state.uploaded_files = uploaded_files
        except Exception as e:
            st.error(f"Error loading files: {e}")
            
    with col_meta:
        st.markdown("### 📊 **Dataset Scope**")
        if df is not None or st.session_state.uploaded_df is not None:
            display_df = df if df is not None else st.session_state.uploaded_df
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"""
                    <div class='stat-box'>
                        <div class='stat-value'>{len(display_df):,}</div>
                        <div class='stat-label'>Rows</div>
                    </div>
                """, unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                    <div class='stat-box'>
                        <div class='stat-value'>{len(display_df.columns)}</div>
                        <div class='stat-label'>Columns</div>
                    </div>
                """, unsafe_allow_html=True)
            st.caption(f"Status: {merge_msg}")
        else:
            st.info("📌 Upload CSV/Excel files to begin analysis...")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Analysis Section
    if st.session_state.uploaded_df is not None:
        st.write("---")
        st.markdown("""
            <div class='data-card' style='margin-top: 2rem;'>
                <div class='card-title'>🎯 Intelligence Directive</div>
                <div class='progress-bar'></div>
        """, unsafe_allow_html=True)
        
        c_obj, c_act = st.columns([3, 1], gap="large")
        
        with c_obj:
            st.markdown("**Define your analysis objective:**")
            business_problem = st.text_area(
                "Define Objective", 
                "Analyze monthly sales performance, identify high-margin product categories, and forecast growth opportunities.",
                height=120,
                label_visibility="collapsed"
            )
            
        with c_act:
            st.write("##")
            st.write("##")
            start_btn = st.button("🚀 GENERATE REPORT", use_container_width=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Execution & Results
        if start_btn:
            # Generate Report with waiting indicator
            with st.status("⚙️ **Generating Comprehensive Analysis Report**", expanded=True) as status:
                st.write("🔹 **Step 1/6**: Decoding business objectives...")
                st.write("🔹 **Step 2/6**: Constructing analytical strategies...")
                st.write("🔹 **Step 3/6**: Executing data analysis kernels...")
                st.write("🔹 **Step 4/6**: Generating visualization artifacts...")
                st.write("🔹 **Step 5/6**: Synthesizing insights and patterns...")
                st.write("🔹 **Step 6/6**: Formulating strategic recommendations...")
                
                # Get API key from sidebar
                api_key = st.session_state.get("api_key")
                if not api_key:
                    api_key = os.getenv("GOOGLE_API_KEY")
                
                if api_key:
                    os.environ["GOOGLE_API_KEY"] = api_key
                    try:
                        orchestrator = Orchestrator()
                        results = orchestrator.run(business_problem, st.session_state.uploaded_df)
                        st.session_state.analysis_results = results
                        status.update(label="✅ **Report Generated Successfully**", state="complete", expanded=False)
                    except Exception as e:
                        status.update(label="❌ **Report Generation Failed**", state="error", expanded=True)
                        st.error(f"Error during analysis: {str(e)}")
                else:
                    status.update(label="❌ **API Key Missing**", state="error", expanded=True)
                    st.error("API Key not found. Please check your sidebar settings.")
        
        # Display Results if Available
        if st.session_state.analysis_results:
            results = st.session_state.analysis_results
            
            st.write("##")
            st.markdown("""
                <div style='text-align: center; margin: 2rem 0;'>
                    <h2 style='color: #22C55E; font-size: 1.8rem; font-weight: 800;'>
                        📊 Intelligence Report
                    </h2>
                    <div class='progress-bar'></div>
                </div>
            """, unsafe_allow_html=True)
            
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📋 Strategy", "💻 Code", "📉 Visuals", "💡 Insights", "🚀 Actions"
            ])
            
            with tab1:
                st.markdown("""
                    <div class='data-card'>
                        <div class='card-title'>🎯 Strategic Objective</div>
                        <div class='progress-bar'></div>
                """, unsafe_allow_html=True)
                st.info(f"**Objective:** {results['business_objective']}")
                st.markdown(results["analysis_plan"])
                st.markdown("</div>", unsafe_allow_html=True)
            
            with tab2:
                st.markdown("""
                    <div class='data-card'>
                        <div class='card-title'>💻 Generated Analysis Code</div>
                        <div class='progress-bar'></div>
                """, unsafe_allow_html=True)
                st.code(results["analysis_results"], language="text")
                st.markdown("</div>", unsafe_allow_html=True)
                
            with tab3:
                st.markdown("""
                    <div class='data-card'>
                        <div class='card-title'>📉 Visualization Results</div>
                        <div class='progress-bar'></div>
                """, unsafe_allow_html=True)
                if isinstance(results["viz_paths"], list) and results["viz_paths"]:
                    st.success(f"✅ Generated {len(results['viz_paths'])} visualization(s)")
                    cols = st.columns(2) 
                    for i, path in enumerate(results["viz_paths"]):
                        try:
                            with cols[i % 2]:
                                if os.path.exists(path):
                                    st.image(path, use_container_width=True, caption=f"📊 Figure {i+1}")
                                else:
                                    st.warning(f"Chart file not found: {path}")
                        except Exception as e:
                            st.error(f"Error displaying chart {i+1}: {str(e)}")
                else:
                    st.info("📊 No visualizations were generated for this analysis. Try refining your objective.")
                st.markdown("</div>", unsafe_allow_html=True)
            
            with tab4:
                st.markdown("""
                    <div class='data-card'>
                        <div class='card-title'>💡 Key Insights & Patterns</div>
                        <div class='progress-bar'></div>
                """, unsafe_allow_html=True)
                st.markdown(results["insights"])
                st.markdown("</div>", unsafe_allow_html=True)
                
            with tab5:
                st.markdown("""
                    <div class='data-card'>
                        <div class='card-title'>🚀 Strategic Recommendations</div>
                        <div class='progress-bar'></div>
                """, unsafe_allow_html=True)
                st.success(results["recommendations"])
                st.markdown("</div>", unsafe_allow_html=True)
            
            # Back to Home Button
            st.write("---")
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                if st.button("← Back to Home", use_container_width=True, key="back_from_analysis"):
                    st.session_state.page = "home"
                    st.session_state.uploaded_df = None
                    st.session_state.uploaded_files = None
                    st.session_state.analysis_results = None
                    st.rerun()

def main():
    # Load Styles
    from ui.styles import CUSTOM_CSS
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    # Sidebar
    api_key = render_sidebar()
    
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
        st.session_state.api_key = api_key
    elif os.getenv("GOOGLE_API_KEY"):
        st.session_state.api_key = os.getenv("GOOGLE_API_KEY")
    else:
        st.warning("⚠️ Access Restricted. Please verify your Google API Key in the sidebar.")
        return
    
    # Route to appropriate page
    if st.session_state.page == "home":
        show_home_page()
    elif st.session_state.page == "upload":
        show_upload_page()
    
    # Add footer to all pages
    render_footer()

if __name__ == "__main__":
    main()
