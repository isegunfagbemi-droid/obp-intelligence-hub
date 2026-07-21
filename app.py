import streamlit as st

# ── Page Configuration ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="OBP Intelligence Hub",
    page_icon="🧠",
    layout="wide"
)

# ── Custom Styling ──────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #F8F9FC; }
    .stApp { background-color: #F8F9FC; }
    .obp-header {
        background: linear-gradient(135deg, #1F3864 0%, #2E5090 100%);
        padding: 40px;
        border-radius: 12px;
        margin-bottom: 24px;
        text-align: center;
    }
    .obp-header h1 { color: white; font-size: 2.4rem; font-weight: 700; margin: 0; }
    .obp-header p { color: #B8C8E8; font-size: 1rem; margin-top: 8px; }
    .suggestion-card {
        background: white;
        border: 1px solid #E5E7EB;
        border-left: 4px solid #2E5090;
        border-radius: 8px;
        padding: 14px 16px;
        margin-bottom: 10px;
        cursor: pointer;
        font-size: 0.9rem;
        color: #1F3864;
        font-weight: 500;
    }
    .chat-message-user {
        background: #2E5090;
        color: white;
        padding: 12px 16px;
        border-radius: 12px 12px 2px 12px;
        margin: 8px 0;
        margin-left: 20%;
        font-size: 0.9rem;
    }
    .chat-message-ai {
        background: white;
        border: 1px solid #E5E7EB;
        color: #222;
        padding: 14px 16px;
        border-radius: 12px 12px 12px 2px;
        margin: 8px 0;
        margin-right: 20%;
        font-size: 0.9rem;
        line-height: 1.6;
    }
    .source-tag {
        display: inline-block;
        background: #EEF2F7;
        color: #2E5090;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 4px;
        margin-top: 8px;
        margin-right: 4px;
    }
    .section-title {
        font-size: 0.8rem;
        font-weight: 700;
        color: #6B7280;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 10px;
    }
    .status-badge {
        background: #DCFCE7;
        color: #166534;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 20px;
        display: inline-block;
        margin-bottom: 16px;
    }
    .stat-box {
        background: white;
        border: 1px solid #E5E7EB;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
    }
    .stat-number { font-size: 1.8rem; font-weight: 700; color: #1F3864; }
    .stat-label { font-size: 0.8rem; color: #6B7280; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Session State ───────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Sample Responses ────────────────────────────────────────────────────────
RESPONSES = {
    "bayer": {
        "answer": "Based on OBP's archive, the Bayer CropScience 2022 campaign saw a 34% engagement lift when posts were tied to planting season milestones. Agricultural campaigns historically perform best with seasonal timing and educational content.",
        "sources": ["Bayer CropScience Campaign Report 2022.pdf", "Agricultural Strategy Brief Q3 2021.docx"]
    },
    "missouri": {
        "answer": "Missouri Tourism's rural series used storytelling-first creative with strong call-to-action in the caption rather than the image. The campaign ran across Q2 and Q3 with strongest performance on Facebook and Instagram.",
        "sources": ["Missouri Tourism Strategy Brief 2021.docx", "Missouri Tourism Campaign Results Q3 2021.xlsx"]
    },
    "brief": {
        "answer": "A strong OBP media brief includes: (1) Campaign objective in one sentence, (2) Target audience with demographic detail, (3) Key message and supporting points, (4) Platform breakdown with budget allocation, (5) Success metrics and KPIs, (6) Timeline with key milestones.",
        "sources": ["OBP Media Brief Template 2023.docx", "Account Management Standards Guide.pdf"]
    },
    "crisis": {
        "answer": "The PR crisis template is in the PR folder under Templates > Crisis Communications. It includes: initial response framework (first 2 hours), stakeholder notification sequence, approved holding statements, and post-crisis review checklist. Last updated March 2023.",
        "sources": ["PR Crisis Communications Template v3.docx", "OBP PR Standards 2023.pdf"]
    },
    "morton": {
        "answer": "Morton Buildings has been an OBP client since 2018. Past campaigns focused on post-frame construction education and dealer network promotion, historically running Q2 and Q4 with strong performance in digital and print.",
        "sources": ["Morton Buildings Account History 2018-2023.pdf", "Morton Buildings Campaign Results Q4 2022.xlsx"]
    },
    "brand": {
        "answer": "OBP's brand voice emphasizes authenticity, expertise, and connection to rural and agricultural audiences. Tone should be confident but approachable, avoiding technical jargon while respecting audience intelligence.",
        "sources": ["OBP Brand Voice Guidelines 2023.pdf", "Creative Standards Document.pdf"]
    },
    "social": {
        "answer": "Based on past campaign data, Facebook consistently outperforms other platforms for rural agricultural audiences in reach and engagement. Instagram performs well for visual storytelling. LinkedIn is effective for B2B agricultural clients.",
        "sources": ["Social Platform Performance Analysis 2022.pdf", "Rural Audience Digital Insights Q4 2022.docx"]
    },
    "default": {
        "answer": "I found relevant information in OBP's knowledge base. Based on past documents and campaign records, here is what I can tell you. For more specific details I can search deeper into the archive or point you to the relevant team.",
        "sources": ["OBP Internal Knowledge Base", "Agency Resource Library"]
    }
}

def get_response(query):
    q = query.lower()
    if any(w in q for w in ["bayer", "agricultural", "crop"]): return RESPONSES["bayer"]
    if any(w in q for w in ["missouri", "tourism"]): return RESPONSES["missouri"]
    if any(w in q for w in ["brief", "media brief"]): return RESPONSES["brief"]
    if any(w in q for w in ["crisis", "pr template"]): return RESPONSES["crisis"]
    if any(w in q for w in ["morton"]): return RESPONSES["morton"]
    if any(w in q for w in ["brand", "voice", "guideline"]): return RESPONSES["brand"]
    if any(w in q for w in ["social", "platform", "rural"]): return RESPONSES["social"]
    return RESPONSES["default"]

def handle_question(question):
    st.session_state.messages.append({"role": "user", "content": question})
    response = get_response(question)
    st.session_state.messages.append({
        "role": "assistant",
        "content": response["answer"],
        "sources": response["sources"]
    })

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="obp-header">
    <h1>🧠 OBP Intelligence Hub</h1>
    <p>Ask anything about OBP's clients, campaigns, strategies, and institutional knowledge</p>
</div>
""", unsafe_allow_html=True)

# ── Layout ───────────────────────────────────────────────────────────────────
sidebar, main = st.columns([1, 2.5])

with sidebar:
    st.markdown('<div class="status-badge">● System Online</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="stat-box"><div class="stat-number">38</div><div class="stat-label">Years of Knowledge</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-box"><div class="stat-number">4</div><div class="stat-label">Departments</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Suggested Questions</div>', unsafe_allow_html=True)

    suggestions = [
        "Show me previous Bayer campaign examples",
        "What have we learned from Missouri Tourism?",
        "How do I write a media brief?",
        "Where is the PR crisis template?",
        "Who has worked on Morton Buildings?",
        "What are OBP brand voice guidelines?",
        "What social platforms work best for rural audiences?",
    ]

    for s in suggestions:
        if st.button(s, key=f"btn_{s}", use_container_width=True):
            handle_question(s)
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Filter by Department</div>', unsafe_allow_html=True)
    st.selectbox("", ["All Departments", "Account Management", "Creative", "PR", "Social & Content", "Strategy"], label_visibility="collapsed")

    st.markdown('<div class="section-title">Filter by Date Range</div>', unsafe_allow_html=True)
    st.selectbox("", ["All Time", "Last 12 Months", "Last 3 Years", "Last 5 Years", "2015 - 2020"], label_visibility="collapsed", key="date_range")

with main:
    if not st.session_state.messages:
        st.markdown("""
        <div style="text-align:center; padding: 60px 20px; color: #9CA3AF;">
            <div style="font-size: 3rem; margin-bottom: 16px;">💬</div>
            <div style="font-size: 1.1rem; font-weight: 600; color: #6B7280; margin-bottom: 8px;">Ask OBP Intelligence Hub anything</div>
            <div style="font-size: 0.9rem;">Try a suggested question on the left or type your own below.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-message-user">{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                sources_html = "".join([f'<span class="source-tag">📄 {s}</span>' for s in msg.get("sources", [])])
                st.markdown(f'''
                <div class="chat-message-ai">
                    {msg["content"]}
                    <br><br>
                    <strong style="font-size:0.75rem; color:#6B7280;">SOURCES</strong><br>
                    {sources_html}
                </div>''', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_input, col_btn = st.columns([5, 1])
    with col_input:
        user_input = st.text_input("", placeholder="Ask about clients, campaigns, strategies, templates...", label_visibility="collapsed")
    with col_btn:
        send = st.button("Ask →", use_container_width=True, type="primary")

    if send and user_input:
        handle_question(user_input)
        st.rerun()

    if st.session_state.messages:
        if st.button("Clear conversation", type="secondary"):
            st.session_state.messages = []
            st.rerun()