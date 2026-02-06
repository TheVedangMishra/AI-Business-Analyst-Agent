
CUSTOM_CSS = """
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Fira+Code&display=swap');

    /* -------------------------------------------------------------------------
       ANIMATION KEYFRAMES
       ------------------------------------------------------------------------- */
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes fadeInScale {
        from {
            opacity: 0;
            transform: scale(0.95);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }

    @keyframes pulse {
        0%, 100% {
            box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.7);
        }
        50% {
            box-shadow: 0 0 0 10px rgba(34, 197, 94, 0);
        }
    }

    @keyframes shimmer {
        0% {
            background-position: -1000px 0;
        }
        100% {
            background-position: 1000px 0;
        }
    }

    @keyframes glow {
        0%, 100% {
            box-shadow: 0 0 5px rgba(34, 197, 94, 0.3), 0 0 10px rgba(202, 138, 4, 0.1);
        }
        50% {
            box-shadow: 0 0 20px rgba(34, 197, 94, 0.5), 0 0 30px rgba(202, 138, 4, 0.2);
        }
    }

    @keyframes float {
        0%, 100% {
            transform: translateY(0px);
        }
        50% {
            transform: translateY(-10px);
        }
    }

    @keyframes brightGlow {
        0%, 100% {
            box-shadow: 0 0 10px rgba(34, 197, 94, 0.4), 0 0 20px rgba(34, 197, 94, 0.2);
            transform: scale(1);
        }
        50% {
            box-shadow: 0 0 20px rgba(34, 197, 94, 0.8), 0 0 40px rgba(34, 197, 94, 0.4);
            transform: scale(1.05);
        }
    }

    @keyframes textFlicker {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.8;
        }
    }

    @keyframes bounce {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-5px);
        }
    }

    @keyframes rotate {
        0% {
            transform: rotate(0deg);
        }
        100% {
            transform: rotate(360deg);
        }
    }

    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    @keyframes popIn {
        0% {
            opacity: 0;
            transform: scale(0.6) rotate(-10deg);
        }
        100% {
            opacity: 1;
            transform: scale(1) rotate(0deg);
        }
    }

    @keyframes float2 {
        0%, 100% {
            transform: translateY(0px) rotate(0deg);
        }
        25% {
            transform: translateY(-8px) rotate(5deg);
        }
        50% {
            transform: translateY(-12px) rotate(0deg);
        }
        75% {
            transform: translateY(-6px) rotate(-5deg);
        }
    }

    /* -------------------------------------------------------------------------
       1. GLOBAL RESET & TYPOGRAPHY
       ------------------------------------------------------------------------- */
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
        color: #2D5016; /* Deep forest green */
        font-weight: 400;
        line-height: 1.6;
        -webkit-font-smoothing: antialiased;
    }

    /* -------------------------------------------------------------------------
       2. DYNAMIC BACKGROUND
       Cream base with green and yellow accents
       ------------------------------------------------------------------------- */
    .stApp {
        background-color: #F5F1E8; /* Cream background */
        background-image: 
            radial-gradient(circle at 10% 40%, rgba(34, 197, 94, 0.08), transparent 30%), 
            radial-gradient(circle at 90% 60%, rgba(202, 138, 4, 0.06), transparent 35%);
        background-attachment: fixed;
        background-size: cover;
    }

    /* -------------------------------------------------------------------------
       3. CUSTOM HEADER COMPONENT - Vibrant Green & Yellow
       ------------------------------------------------------------------------- */
    .custom-header-container {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: linear-gradient(135deg, rgba(74, 222, 128, 0.1) 0%, rgba(191, 144, 0, 0.08) 100%);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 2px solid rgba(34, 197, 94, 0.3);
        border-radius: 20px;
        padding: clamp(1rem, 3vw, 2.5rem);
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(34, 197, 94, 0.1), 0 0 20px rgba(202, 138, 4, 0.05);
        flex-wrap: wrap;
        gap: 1.5rem;
        animation: slideDown 0.8s ease-out;
    }

    .header-content {
        flex: 1;
        min-width: 300px;
    }

    .header-title {
        font-size: clamp(1.8rem, 5vw, 2.5rem);
        font-weight: 800;
        background: linear-gradient(135deg, #22C55E 0%, #CA8A04 50%, #16A34A 100%); 
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        line-height: 1.2;
        letter-spacing: -0.5px;
        animation: fadeInScale 1s ease-out;
        text-align: center;
        word-spacing: 0.2em;
        max-width: 100%;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    
    .header-badge {
        background: linear-gradient(135deg, #22C55E, #FBBF24);
        color: #FFFFFF;
        padding: 0.4rem 1rem;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        border: 2px solid rgba(34, 197, 94, 0.5);
        margin-left: 0.8rem;
        vertical-align: middle;
        transform: translateY(-4px);
        animation: pulse 2s infinite;
        box-shadow: 0 4px 15px rgba(34, 197, 94, 0.3);
    }

    /* Glowing Gemini Version Badge */
    .gemini-version-badge {
        background: linear-gradient(135deg, #22C55E 0%, #84CC16 100%);
        color: #FFFFFF;
        padding: 0.8rem 1.8rem;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 800;
        border: 2px solid rgba(34, 197, 94, 0.7);
        animation: brightGlow 2s ease-in-out infinite;
        box-shadow: 0 0 20px rgba(34, 197, 94, 0.5), inset 0 0 10px rgba(255, 255, 255, 0.2);
        letter-spacing: 1px;
        text-transform: uppercase;
        display: inline-flex;
        align-items: center;
        gap: 0.8rem;
        margin-top: 1rem;
    }

    .gemini-version-badge::before {
        content: '✨';
        display: inline-block;
        animation: bounce 1s ease-in-out infinite;
        font-size: 1.2rem;
    }

    .gemini-version-badge::after {
        content: '';
        display: inline-block;
        width: 10px;
        height: 10px;
        background: #FBBF24;
        border-radius: 50%;
        animation: pulse 1.5s ease-in-out infinite;
    }

    /* Tech Stack Container */
    .tech-stack-container {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.08), rgba(191, 144, 0, 0.05));
        border: 1px solid rgba(34, 197, 94, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin-top: 1.5rem;
        animation: slideInRight 1s ease-out;
    }

    .tech-stack-title {
        color: #22C55E;
        font-weight: 800;
        font-size: 0.9rem;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 1rem;
        animation: textFlicker 2s ease-in-out infinite;
    }

    .tech-stack-logos {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        align-items: center;
        justify-content: flex-start;
    }

    .tech-logo {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 50px;
        height: 50px;
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.15), rgba(191, 144, 0, 0.1));
        border: 2px solid rgba(34, 197, 94, 0.3);
        border-radius: 12px;
        font-size: 1.8rem;
        transition: all 0.3s ease;
        animation: popIn 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55) both;
    }

    .tech-logo:nth-child(1) { animation-delay: 0.1s; }
    .tech-logo:nth-child(2) { animation-delay: 0.2s; }
    .tech-logo:nth-child(3) { animation-delay: 0.3s; }
    .tech-logo:nth-child(4) { animation-delay: 0.4s; }
    .tech-logo:nth-child(5) { animation-delay: 0.5s; }
    .tech-logo:nth-child(6) { animation-delay: 0.6s; }
    .tech-logo:nth-child(7) { animation-delay: 0.7s; }
    .tech-logo:nth-child(8) { animation-delay: 0.8s; }

    .tech-logo:hover {
        transform: scale(1.15) rotate(10deg);
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.25), rgba(191, 144, 0, 0.2));
        border-color: rgba(34, 197, 94, 0.6);
        box-shadow: 0 0 15px rgba(34, 197, 94, 0.3);
    }

    .tech-logo.active {
        animation: float2 3s ease-in-out infinite;
    }

    .tech-label {
        font-size: 0.7rem;
        color: #6B8E23;
        font-weight: 600;
        text-align: center;
        margin-top: 0.4rem;
        letter-spacing: 0.5px;
    }

    /* One Step Analyst Badge */
    .one-step-badge {
        background: linear-gradient(135deg, #22C55E 0%, #84CC16 50%, #FBBF24 100%);
        color: #FFFFFF;
        padding: 1.2rem 1.8rem;
        border-radius: 16px;
        font-weight: 800;
        font-size: 1rem;
        text-align: center;
        border: 2px solid rgba(34, 197, 94, 0.5);
        animation: slideDown 0.8s ease-out;
        box-shadow: 0 6px 20px rgba(34, 197, 94, 0.35);
        letter-spacing: 0.7px;
        min-width: 220px;
        transition: all 0.3s ease;
    }

    .one-step-badge:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(34, 197, 94, 0.45);
    }

    .one-step-badge span {
        display: block;
        font-size: 1.8rem;
        margin-bottom: 0.6rem;
        animation: bounce 1.5s ease-in-out infinite;
    }

    .header-subtitle {
        font-size: 1.1rem;
        color: #65A30D; /* Lime green */
        margin-top: 0.5rem;
        font-weight: 500;
        letter-spacing: 0.3px;
    }
    
    .header-meta {
        display: flex;
        gap: 2rem;
        color: #6B8E23; /* Olive */
        font-size: 0.95rem;
        font-weight: 600;
        flex-wrap: wrap;
        align-items: center;
    }

    .meta-item {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        padding: 0.6rem 1.2rem;
        background: rgba(34, 197, 94, 0.08);
        border-radius: 20px;
        border: 1px solid rgba(34, 197, 94, 0.2);
        animation: fadeInScale 1s ease-out;
    }
    
    .live-dot {
        height: 10px;
        width: 10px;
        background-color: #22C55E; /* Bright green */
        border-radius: 50%;
        display: inline-block;
        animation: pulse 2s infinite;
        box-shadow: 0 0 15px #22C55E;
    }

    /* -------------------------------------------------------------------------
       4. CONTAINER VISIBILITY
       ------------------------------------------------------------------------- */
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #F9F5F0 0%, #F5F1E8 100%);
        border-right: 2px solid rgba(34, 197, 94, 0.2);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input, 
    .stTextArea > div > div > textarea,
    div[data-baseweb="select"] > div {
        background-color: #FFFEF9 !important;
        color: #2D5016 !important;
        border: 2px solid rgba(34, 197, 94, 0.3) !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
        font-weight: 500;
    }
    
    .stTextInput > div > div > input:focus, 
    .stTextArea > div > div > textarea:focus {
        border-color: #22C55E !important;
        box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1), 0 0 15px rgba(34, 197, 94, 0.3) !important;
        background-color: #FFFEF9 !important;
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: linear-gradient(135deg, rgba(74, 222, 128, 0.05) 0%, rgba(191, 144, 0, 0.03) 100%);
        border: 2px dashed rgba(34, 197, 94, 0.4);
        border-radius: 16px;
        padding: 2.5rem;
        transition: all 0.3s ease;
        animation: fadeInScale 0.6s ease-out;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: rgba(34, 197, 94, 0.7);
        box-shadow: 0 0 20px rgba(34, 197, 94, 0.15);
    }

    /* DataFrames */
    [data-testid="stDataFrame"] {
        border: 2px solid rgba(34, 197, 94, 0.2);
        border-radius: 12px;
        background-color: #FFFEF9;
        animation: fadeInScale 0.6s ease-out;
        box-shadow: 0 4px 12px rgba(34, 197, 94, 0.08);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: rgba(74, 222, 128, 0.05);
        border-bottom: 2px solid rgba(34, 197, 94, 0.2);
    }

    .stTabs [data-baseweb="tab"] {
        color: #6B8E23;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        color: #22C55E;
    }

    .stTabs [aria-selected="true"] {
        background-color: linear-gradient(135deg, rgba(34, 197, 94, 0.15), rgba(191, 144, 0, 0.1));
        color: #22C55E;
        font-weight: 700;
        border-bottom: 3px solid #22C55E;
        box-shadow: 0 -2px 8px rgba(34, 197, 94, 0.1);
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-family: 'Fira Code', monospace;
        color: #22C55E;
        font-weight: 800;
        animation: fadeInScale 0.6s ease-out;
    }

    [data-testid="stMetricLabel"] {
        color: #6B8E23;
        font-weight: 600;
    }
    
    /* Markdown headers */
    h1, h2, h3, h4, h5, h6 {
        color: #22C55E !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px;
    }

    h2 {
        animation: slideDown 0.6s ease-out;
    }

    /* -------------------------------------------------------------------------
       5. BUTTONS & INTERACTIVE ELEMENTS
       ------------------------------------------------------------------------- */
    .stButton > button {
        background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%);
        color: #FFFFFF !important;
        border: none;
        border-radius: 12px;
        font-weight: 700;
        padding: 0.75rem 2rem;
        transition: all 0.3s ease;
        animation: fadeInScale 0.6s ease-out;
        box-shadow: 0 4px 15px rgba(34, 197, 94, 0.3);
        letter-spacing: 0.5px;
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(34, 197, 94, 0.4);
        background: linear-gradient(135deg, #16A34A 0%, #15803D 100%);
    }

    .stButton > button:active {
        transform: translateY(-1px);
    }

    /* -------------------------------------------------------------------------
       6. MESSAGES & ALERTS
       ------------------------------------------------------------------------- */
    [data-testid="stWarning"] {
        background-color: rgba(191, 144, 0, 0.1) !important;
        border-left: 4px solid #FBBF24 !important;
        color: #92400E !important;
    }

    [data-testid="stError"] {
        background-color: rgba(220, 38, 38, 0.08) !important;
        border-left: 4px solid #EF4444 !important;
    }

    [data-testid="stSuccess"] {
        background-color: rgba(34, 197, 94, 0.08) !important;
        border-left: 4px solid #22C55E !important;
        color: #166534 !important;
    }

    [data-testid="stInfo"] {
        background-color: rgba(34, 197, 94, 0.05) !important;
        border-left: 4px solid #65A30D !important;
        color: #3D5213 !important;
    }

    /* -------------------------------------------------------------------------
       7. STATUS & PROGRESS
       ------------------------------------------------------------------------- */
    [data-testid="stStatusWidget"] {
        background: linear-gradient(135deg, rgba(74, 222, 128, 0.1) 0%, rgba(191, 144, 0, 0.08) 100%);
        border: 2px solid rgba(34, 197, 94, 0.2);
        border-radius: 12px;
        animation: glow 3s ease-in-out infinite;
    }

    /* -------------------------------------------------------------------------
       8. CAPTIONS & SMALL TEXT
       ------------------------------------------------------------------------- */
    .stCaption {
        color: #6B8E23 !important;
        font-weight: 500;
        font-size: 0.9rem;
    }

    /* -------------------------------------------------------------------------
       9. DIVIDER STYLING
       ------------------------------------------------------------------------- */
    hr {
        border: none;
        border-top: 2px solid rgba(34, 197, 94, 0.2);
        margin: 2rem 0;
    }

    /* -------------------------------------------------------------------------
       10. SCROLLBAR STYLING
       ------------------------------------------------------------------------- */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(34, 197, 94, 0.05);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #22C55E, #CA8A04);
        border-radius: 10px;
        transition: all 0.3s ease;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #16A34A, #B8860B);
        box-shadow: 0 0 10px rgba(34, 197, 94, 0.3);
    }

    /* -------------------------------------------------------------------------
       11. CARD STYLING FOR DATA SECTIONS
       ------------------------------------------------------------------------- */
    .data-card {
        background: linear-gradient(135deg, rgba(74, 222, 128, 0.05), rgba(191, 144, 0, 0.02));
        border: 2px solid rgba(34, 197, 94, 0.2);
        border-radius: 16px;
        padding: 2rem;
        margin: 1.5rem 0;
        animation: fadeInScale 0.7s ease-out;
        box-shadow: 0 4px 15px rgba(34, 197, 94, 0.08);
        transition: all 0.3s ease;
    }

    .data-card:hover {
        border-color: rgba(34, 197, 94, 0.4);
        box-shadow: 0 8px 25px rgba(34, 197, 94, 0.15);
        transform: translateY(-2px);
    }

    .card-title {
        color: #22C55E;
        font-weight: 800;
        font-size: 1.2rem;
        margin-bottom: 1rem;
        letter-spacing: 0.5px;
    }

    .feature-badge {
        background: linear-gradient(135deg, #22C55E 0%, #84CC16 100%);
        color: #FFFFFF;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        display: inline-block;
        margin-right: 0.8rem;
        margin-bottom: 0.5rem;
        animation: popIn 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        box-shadow: 0 2px 8px rgba(34, 197, 94, 0.2);
    }

    .stat-box {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(191, 144, 0, 0.05));
        border: 2px solid rgba(34, 197, 94, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.3s ease;
        animation: slideDown 0.6s ease-out;
    }

    .stat-box:hover {
        transform: translateY(-5px);
        border-color: rgba(34, 197, 94, 0.5);
        box-shadow: 0 8px 20px rgba(34, 197, 94, 0.15);
    }

    .stat-value {
        color: #22C55E;
        font-size: 2rem;
        font-weight: 800;
        font-family: 'Fira Code', monospace;
    }

    .stat-label {
        color: #6B8E23;
        font-size: 0.9rem;
        font-weight: 600;
        margin-top: 0.6rem;
    }

    .progress-bar {
        height: 4px;
        background: linear-gradient(90deg, #22C55E 0%, #84CC16 50%, #FBBF24 100%);
        border-radius: 2px;
        margin: 1rem 0;
        animation: shimmer 2s infinite;
        background-size: 200% 100%;
    }

    .feature-list {
        list-style: none;
        padding: 0;
        margin: 1rem 0;
    }

    .feature-list li {
        padding: 0.8rem 0;
        color: #6B8E23;
        font-weight: 500;
        border-bottom: 1px solid rgba(34, 197, 94, 0.1);
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }

    .feature-list li:last-child {
        border-bottom: none;
    }

    .feature-list li::before {
        content: '✓';
        color: #22C55E;
        font-weight: 800;
        font-size: 1.2rem;
    }

    /* -------------------------------------------------------------------------
       12. RESPONSIVE DESIGN
       ------------------------------------------------------------------------- */
    @media (max-width: 768px) {
        .header-title {
            font-size: 1.8rem;
        }

        .header-subtitle {
            font-size: 0.95rem;
        }

        .custom-header-container {
            padding: 1.5rem 1.5rem;
            gap: 1rem;
        }

        .header-meta {
            flex-direction: column;
            gap: 0.8rem;
        }

        .meta-item {
            width: 100%;
        }

        .one-step-badge {
            padding: 0.8rem 1.2rem;
            font-size: 0.85rem;
            min-width: auto;
        }

        .one-step-badge span {
            font-size: 1.4rem;
        }

        .data-card {
            padding: 1.5rem;
            border-radius: 12px;
        }

        .gemini-version-badge {
            padding: 0.6rem 1.2rem;
            font-size: 0.8rem;
        }
    }

    /* -------------------------------------------------------------------------
       13. ENHANCED BUTTONS
       ------------------------------------------------------------------------- */
    .stButton > button {
        background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%);
        color: #FFFFFF !important;
        border: none;
        border-radius: 12px;
        font-weight: 700;
        padding: 0.85rem 2.5rem;
        transition: all 0.3s ease;
        animation: fadeInScale 0.6s ease-out;
        box-shadow: 0 4px 15px rgba(34, 197, 94, 0.3);
        letter-spacing: 0.5px;
        font-size: 1rem;
        position: relative;
        overflow: hidden;
    }

    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
        transition: left 0.5s ease;
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(34, 197, 94, 0.45);
        background: linear-gradient(135deg, #16A34A 0%, #15803D 100%);
    }

    .stButton > button:hover::before {
        left: 100%;
    }

    .stButton > button:active {
        transform: translateY(-1px);
    }

    /* -------------------------------------------------------------------------
       15. FOOTER STYLING
       ------------------------------------------------------------------------- */
    .footer-container {
        text-align: center;
        padding: 2rem 1rem;
        margin-top: 4rem;
        border-top: 2px solid rgba(34, 197, 94, 0.2);
        background: linear-gradient(180deg, rgba(74, 222, 128, 0.02) 0%, rgba(191, 144, 0, 0.02) 100%);
    }

    .footer-text {
        color: #6B8E23;
        font-size: 0.95rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        animation: fadeInScale 1.2s ease-out;
    }

    .footer-credit {
        color: #22C55E;
        font-size: 1rem;
        font-weight: 800;
        background: linear-gradient(135deg, #22C55E 0%, #CA8A04 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0.5rem 0;
        animation: textFlicker 2s ease-in-out infinite;
    }

    .footer-divider {
        width: 100px;
        height: 3px;
        background: linear-gradient(90deg, #22C55E 0%, #CA8A04 50%, #FBBF24 100%);
        margin: 1rem auto;
        border-radius: 2px;
        animation: shimmer 2s infinite;
        background-size: 200% 100%;
    }
</style>
"""
