import streamlit as st


def inject_custom_css():
    """Inject custom CSS styles"""
    st.markdown("""
    <style>
    /* Main container styling */
    .main {
        padding: 0rem 1rem;
    }

    /* Header styling */
    .main-header {
        text-align: center;
        color: #2c3e50;
        font-size: 2.5rem;
        margin-bottom: 2rem;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    /* Section header styling */
    .section-header {
        color: #2c3e50;
        font-size: 1.8rem;
        margin: 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
    }

    /* Card styling */
    .card {
        background: black;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border: 1px solid #e0e0e0;
    }

    /* Metric card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        padding: 1rem;
        color: white;
        text-align: center;
        margin: 0.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }

    .metric-card h3 {
        margin: 0;
        font-size: 1rem;
        opacity: 0.9;
    }

    .metric-card h2 {
        margin: 0.5rem 0;
        font-size: 2rem;
    }

    .metric-card p {
        margin: 0;
        font-size: 0.8rem;
        opacity: 0.8;
    }

    /* Feature card styling */
    .feature-card {
        background: white;
        color: #000000;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid #e0e0e0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }

    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }

    .feature-title {
        font-size: 1.3rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
        color: #2c3e50;
    }

    .feature-description {
        color: #7f8c8d;
        line-height: 1.5;
    }

    /* Risk level styling */
    .risk-low {
        color: #27ae60;
        font-weight: bold;
        background-color: #d5f4e6;
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }

    .risk-moderate {
        color: #f39c12;
        font-weight: bold;
        background-color: #fdebd0;
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }

    .risk-high {
        color: #e74c3c;
        font-weight: bold;
        background-color: #fadbd8;
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }

    .risk-very-high {
        color: #c0392b;
        font-weight: bold;
        background-color: #f5b7b1;
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        transition: transform 0.2s ease;
    }

    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }

    /* Dataframe styling */
    .dataframe {
        font-size: 0.9rem;
    }

    .dataframe thead th {
        background-color: #667eea;
        color: white;
        padding: 0.5rem;
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: #f0f2f6;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }

    .stTabs [aria-selected="true"] {
        background-color: #667eea;
        color: white;
    }

    /* Progress bar styling */
    .stProgress > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }

    /* Alert styling */
    .stAlert {
        border-radius: 10px;
        border-left: 4px solid #667eea;
    }

    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: #f0f2f6;
        border-radius: 5px;
        font-weight: bold;
    }

    /* Chat message styling */
    .chat-message-user {
        background-color: #0078d4;
        color: white;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
        max-width: 70%;
        float: right;
        clear: both;
    }

    .chat-message-bot {
        background-color: #e8e8e8;
        color: black;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
        max-width: 70%;
        float: left;
        clear: both;
    }

    /* Responsive design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 1.8rem;
        }

        .section-header {
            font-size: 1.4rem;
        }

        .metric-card h2 {
            font-size: 1.5rem;
        }
    }

    /* Animation */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .card, .feature-card, .metric-card {
        animation: fadeIn 0.5s ease-out;
    }

    /* Loading spinner */
    .stSpinner > div {
        border-top-color: #667eea;
    }

    /* Tooltip styling */
    [data-tooltip] {
        position: relative;
        cursor: help;
    }

    [data-tooltip]:before {
        content: attr(data-tooltip);
        position: absolute;
        bottom: 100%;
        left: 50%;
        transform: translateX(-50%);
        padding: 5px;
        background-color: #333;
        color: white;
        border-radius: 5px;
        font-size: 0.8rem;
        white-space: nowrap;
        display: none;
    }

    [data-tooltip]:hover:before {
        display: block;
    }
    </style>
    """, unsafe_allow_html=True)


def create_feature_card(title, description, icon):
    """Create a feature card HTML"""
    return f"""
    <div class="feature-card">
        <div class="feature-icon">{icon}</div>
        <div class="feature-title">{title}</div>
        <div class="feature-description">{description}</div>
    </div>
    """