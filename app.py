import streamlit as st
import json
import uuid
import os
import random
from datetime import datetime

st.set_page_config(page_title="THE BENCH | AI Judge", page_icon="⚖️", layout="wide")

# ============================================================================
# PROFESSIONAL UI CSS (clean, modern, gold accents)
# ============================================================================
st.markdown("""
<style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    .stApp {
        background: #f8fafc;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
    
    /* ========== COMMON COMPONENTS ========== */
    .card {
        background: white;
        border-radius: 20px;
        border: 1px solid #eef2f6;
        padding: 1.2rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.02);
        transition: all 0.2s;
    }
    .card:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.05);
        border-color: #cbd5e1;
    }
    .badge {
        background: #eef2ff;
        padding: 0.2rem 0.6rem;
        border-radius: 20px;
        font-size: 0.7rem;
        display: inline-block;
    }
    .gold-text {
        color: #c9a03d;
    }
    hr {
        margin: 1rem 0;
        border: 0;
        height: 1px;
        background: linear-gradient(to right, #e2e8f0, transparent);
    }
    .stButton button {
        background: #1e3a5f !important;
        color: white !important;
        border-radius: 40px !important;
        padding: 0.4rem 1.2rem !important;
        font-weight: 500 !important;
        border: none !important;
        transition: 0.2s !important;
    }
    .stButton button:hover {
        background: #2c5282 !important;
        transform: translateY(-2px);
    }
    
    /* Header */
    .dashboard-header {
        background: white;
        padding: 0.8rem 2rem;
        border-bottom: 1px solid #e2e8f0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.5rem;
        border-radius: 0 0 20px 20px;
    }
    .logo h1 {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1e3a5f;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .logo p {
        font-size: 0.7rem;
        color: #64748b;
        margin: 0;
    }
    .user-avatar {
        background: #1e3a5f;
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 700;
    }
    
    /* Sidebar */
    .sidebar-card {
        background: white;
        border-radius: 24px;
        padding: 1rem;
        margin-bottom: 1.5rem;
        border: 1px solid #eef2f6;
    }
    .sidebar-title {
        font-weight: 700;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #64748b;
        margin-bottom: 0.8rem;
        border-bottom: 1px solid #eef2f6;
        padding-bottom: 0.3rem;
    }
    .leaderboard-item {
        display: flex;
        justify-content: space-between;
        padding: 0.4rem 0;
        font-size: 0.85rem;
        border-bottom: 1px solid #f1f5f9;
    }
    .rank {
        font-weight: 700;
        color: #c9a03d;
        width: 30px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: white;
        padding: 0.3rem 1rem;
        border-radius: 50px;
        border: 1px solid #eef2f6;
    }
    .stTabs [data-baseweb="tab"] {
        font-weight: 600;
        font-size: 0.85rem;
        padding: 0.4rem 1rem;
        border-radius: 40px;
        transition: 0.2s;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background: #f1f5f9;
    }
    .stTabs [aria-selected="true"] {
        background: #1e3a5f;
        color: white;
    }
    
    /* Stat cards */
    .stat-grid {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    .stat-card {
        background: white;
        border-radius: 20px;
        padding: 1rem;
        text-align: center;
        flex: 1;
        border: 1px solid #eef2f6;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #1e3a5f;
    }
    .stat-label {
        font-size: 0.75rem;
        color: #64748b;
    }
    
    /* Case card */
    .case-card {
        background: white;
        border-radius: 20px;
        padding: 1rem;
        margin-bottom: 1rem;
        border: 1px solid #eef2f6;
        transition: 0.2s;
    }
    .case-card:hover {
        border-color: #cbd5e1;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    }
    .case-title {
        font-weight: 700;
        font-size: 1rem;
    }
    .jurisdiction {
        background: #e9ecef;
        padding: 0.2rem 0.5rem;
        border-radius: 16px;
        font-size: 0.7rem;
        display: inline-block;
    }
    
    .verdict-box {
        background: #fefce8;
        border-left: 5px solid #c9a03d;
        padding: 1rem;
        border-radius: 16px;
        margin: 1rem 0;
    }
    
    .footer {
        text-align: center;
        font-size: 0.7rem;
        color: #64748b;
        margin-top: 2rem;
        padding: 1rem;
        border-top: 1px solid #eef2f6;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# JSON STORAGE (persistent)
# ============================================================================
USERS_FILE = "users_bench.json"
MATCHES_FILE = "matches_bench.json"
PENDING_FILE = "pending_bench.json"
HISTORY_FILE = "history_bench.json"
PORTFOLIO_FILE = "portfolio_bench.json"

def load_json(path, default=None):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return default if default is not None else {}

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

load_users = lambda: load_json(USERS_FILE, {})
save_users = lambda u: save_json(USERS_FILE, u)
load_matches = lambda: load_json(MATCHES_FILE, [])
save_matches = lambda m: save_json(MATCHES_FILE, m)
load_pending = lambda: load_json(PENDING_FILE, {})
save_pending = lambda p: save_json(PENDING_FILE, p)
load_cases = lambda: load_json("cases_bench.json", default_cases())
save_cases = lambda c: save_json("cases_bench.json", c)
load_history = lambda: load_json(HISTORY_FILE, [])
save_history = lambda h: save_json(HISTORY_FILE, h)
load_portfolio = lambda: load_json(PORTFOLIO_FILE, [])
save_portfolio = lambda pf: save_json(PORTFOLIO_FILE, pf)

# ============================================================================
# CASE TEMPLATES (rich, neutral)
# ============================================================================
LEVEL1_TEMPLATES = [
    {"title": "Mobile Phone Sale Dispute", "facts": "Ramesh sold his mobile phone to Suresh for ₹5,000. Suresh paid ₹2,000 and took the phone but now refuses to pay the remaining ₹3,000. Suresh claims the phone had a cracked screen that Ramesh hid. Both are friends and had no written agreement.", "jurisdiction": "Junior Civil Judge Court", "level": 1},
    {"title": "Rent Increase Dispute", "facts": "Tenant rented a house for 11 months at ₹10,000 per month. In the 6th month, Landlord demanded ₹15,000, saying the agreement allowed revision. The tenant says the rent was fixed. The written agreement only says 'rent is ₹10,000 per month'.", "jurisdiction": "Junior Civil Judge Court", "level": 1},
    {"title": "Neighbor's Tree Overhang", "facts": "Plaintiff complains that Defendant's tree branches have grown over the boundary wall, blocking sunlight and causing leaves to fall. Plaintiff wants court to order trimming. Defendant says the tree is on his property.", "jurisdiction": "Junior Civil Judge Court", "level": 1}
]
CASE_TEMPLATES = [
    {"title": "Construction Contract Delay", "facts": "Plaintiff hired Defendant to build a house for ₹20 lakh with a 12-month deadline. Defendant delayed by 6 months, causing extra rent of ₹1.5 lakh. Defendant claims force majeure due to material shortages.", "jurisdiction": "Senior Civil Judge Court", "level": 2},
    {"title": "Cheque Bounce (NI Act 138)", "facts": "Plaintiff lent ₹1 lakh to Defendant on a post-dated cheque. Cheque returned for insufficient funds. Defendant claims the loan was a gift. Plaintiff has WhatsApp messages where Defendant acknowledges the debt.", "jurisdiction": "Magistrate Court", "level": 2}
]

def default_cases():
    return [
        {"id": 1, "title": "Mobile Phone Sale Dispute", "facts": LEVEL1_TEMPLATES[0]["facts"], "jurisdiction": LEVEL1_TEMPLATES[0]["jurisdiction"], "level": 1, "taken": False},
        {"id": 2, "title": "Rent Increase Dispute", "facts": LEVEL1_TEMPLATES[1]["facts"], "jurisdiction": LEVEL1_TEMPLATES[1]["jurisdiction"], "level": 1, "taken": False},
    ] + [{"id": i+3, **tpl, "taken": False} for i, tpl in enumerate(CASE_TEMPLATES[:2])]

def create_random_case():
    if random.random() < 0.7:
        template = random.choice(LEVEL1_TEMPLATES)
    else:
        template = random.choice(CASE_TEMPLATES)
    new_id = max([c["id"] for c in st.session_state.CASES], default=0) + 1
    return {"id": new_id, "title": template["title"], "facts": template["facts"], "jurisdiction": template["jurisdiction"], "level": template["level"], "taken": False}

def new_case():
    st.session_state.CASES.append(create_random_case())
    save_cases(st.session_state.CASES)
    st.rerun()

def reset_level1_cases():
    for case in st.session_state.CASES:
        if case["level"] == 1:
            case["taken"] = False
    level1_count = sum(1 for c in st.session_state.CASES if c["level"] == 1 and not c["taken"])
    while level1_count < 2:
        new_c = create_random_case()
        new_c["level"] = 1
        new_c["jurisdiction"] = "Junior Civil Judge Court"
        st.session_state.CASES.append(new_c)
        level1_count += 1
    save_cases(st.session_state.CASES)

# ============================================================================
# TRN & AI SENIOR ADVOCATE (rule-based)
# ============================================================================
def generate_trn():
    letters = ''.join(random.choices('ABCDEFGHJKLMNPQRSTUVWXYZ', k=4))
    numbers = ''.join(random.choices('0123456789', k=4))
    return f"TCH-{letters}{numbers}"

def legal_advisor(question):
    q = question.lower()
    if "contract" in q:
        return "Valid contract requires offer, acceptance, consideration, and intention to create legal relations (Section 10, Contract Act)."
    elif "theft" in q or "ipc 379" in q:
        return "Section 379 IPC: theft is dishonest taking of movable property without consent. Punishment up to 3 years or fine."
    elif "rent" in q:
        return "During a fixed‑term lease, landlord cannot increase rent unless agreement allows it."
    elif "divorce" in q:
        return "Grounds for divorce under Hindu Marriage Act: cruelty, desertion, adultery, conversion."
    elif "cheque bounce" in q:
        return "Section 138 NI Act: cheque bounce requires notice within 30 days, complaint within 30 days thereafter."
    else:
        return "Ask about contract law, IPC, rent, divorce, or cheque bounce."

def senior_advocate_tip(case_title, side, step_name):
    tips = {
        "plaintiff": {
            "Plaint": "🎯 **Strategy:** Clearly establish the cause of action with dates and specific events. Mention the exact legal provision (e.g., Section 10 of Contract Act). State the court's jurisdiction under Section 15 CPC. End with a precise prayer.",
            "Written Statement": "🎯 **Strategy:** Deny each allegation specifically – general denial is not enough. Raise preliminary objections like limitation, lack of notice, or jurisdiction. If possible, file a counter‑claim.",
            "Evidence": "🎯 **Strategy:** Organise exhibits chronologically. Affidavit of evidence must list all documents. Mark exhibits clearly (e.g., Ex. P‑1). Use witnesses to corroborate your version.",
            "Arguments": "🎯 **Strategy:** Start with your strongest point. Address the issues framed by the court. Cite relevant case laws (e.g., 'Lalman Shukla v. Gauri Dutt'). Conclude with a summary of why you should win.",
            "Cross-examination": "🎯 **Strategy:** Ask leading questions. Use the opponent's previous statements to create contradictions. Never ask 'why' – ask 'is it true that...'. Focus on facts that weaken their case."
        },
        "defendant": {
            "Plaint": "🎯 **Strategy:** Attack the plaint's maintainability. Show missing essential parties or jurisdiction. Point out that the cause of action is not complete. Prepare strong preliminary objections.",
            "Written Statement": "🎯 **Strategy:** Admit only what is absolutely true. Deny the rest with specific alternative facts. Raise a counter‑claim if you have a separate grievance. Verification is mandatory.",
            "Evidence": "🎯 **Strategy:** Challenge the admissibility of plaintiff's documents. Bring independent witnesses to disprove key facts. Use expert evidence where needed.",
            "Arguments": "🎯 **Strategy:** Focus on the legal deficiencies in plaintiff's case. Highlight missing elements of the cause of action. Use case law where similar claims were dismissed.",
            "Cross-examination": "🎯 **Strategy:** Ask short, fact‑based questions. Try to get the plaintiff to admit a fact that destroys his case. Use documents to confront the witness. Stay calm and persistent."
        }
    }
    return tips.get(side, {}).get(step_name, "Read the facts carefully. Argue from principles of law.")

# ============================================================================
# SESSION STATE INIT
# ============================================================================
if "logged_in" not in st.session_state: st.session_state.logged_in = False
if "current_user" not in st.session_state: st.session_state.current_user = None
if "user_role" not in st.session_state: st.session_state.user_role = None
if "students" not in st.session_state: st.session_state.students = {}
if "matches" not in st.session_state: st.session_state.matches = load_matches()
if "CASES" not in st.session_state: st.session_state.CASES = load_cases()
if "history" not in st.session_state: st.session_state.history = load_history()
if "notifs" not in st.session_state: st.session_state.notifs = {}
if "show_notifications" not in st.session_state: st.session_state.show_notifications = False
if "show_landing" not in st.session_state: st.session_state.show_landing = True
if "portfolio" not in st.session_state: st.session_state.portfolio = load_portfolio()

def add_notif(user, msg):
    st.session_state.notifs.setdefault(user, []).append({"msg": msg, "time": datetime.now().strftime("%H:%M"), "read": False})

def unread_count(user):
    return sum(1 for n in st.session_state.notifs.get(user, []) if not n["read"])

def mark_read(user):
    for n in st.session_state.notifs.get(user, []):
        n["read"] = True

def refresh_students():
    users = load_users()
    st.session_state.students = {}
    for u, d in users.items():
        st.session_state.students[d["id"]] = {
            "id": d["id"], "name": u, "level": d["level"], "score": d["score"],
            "wins": d["wins"], "losses": d["losses"], "avatar": d.get("avatar", u[0].upper()),
            "role": d.get("role", "student"), "linked_trn": d.get("linked_trn", "")
        }

# ============================================================================
# LANDING PAGE (attractive)
# ============================================================================
def landing_page():
    st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <h1 style="font-size: 3rem; font-weight:800; background: linear-gradient(135deg,#0f172a,#2d3a5e); -webkit-background-clip: text; color: transparent;">⚖️ THE BENCH</h1>
        <p style="font-size: 1.2rem; color:#334155;">Practical Legal Mastery, Powered by Intelligence.</p>
    </div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px,1fr)); gap: 1.5rem; margin: 2rem 0;">
        <div class="card"><i class="fas fa-scale-balanced" style="font-size: 2rem;"></i><h3>The Virtual Judge</h3><p>AI Judge provides feedback on procedural accuracy and legal reasoning.</p></div>
        <div class="card"><i class="fas fa-pen-fancy" style="font-size: 2rem;"></i><h3>Drafting Lab</h3><p>Practice drafting with real‑time AI corrections and save to your portfolio.</p></div>
        <div class="card"><i class="fas fa-briefcase" style="font-size: 2rem;"></i><h3>Advocate Mentorship</h3><p>AI Senior Advocate guides you through cross‑examination and litigation strategy.</p></div>
        <div class="card"><i class="fas fa-folder-open" style="font-size: 2rem;"></i><h3>Portfolio</h3><p>All your drafted documents stored in one place – build your professional record.</p></div>
    </div>
    <div style="display: flex; justify-content: center; gap: 2rem; margin: 2rem;">
        <div style="text-align: center;"><span class="gold-text">Step 01</span><h4>Learn Procedure</h4><p>Master court workflows</p></div>
        <div style="text-align: center;"><span class="gold-text">Step 02</span><h4>Simulate Cases</h4><p>Argue before the Bench</p></div>
        <div style="text-align: center;"><span class="gold-text">Step 03</span><h4>Master Drafting</h4><p>Build a portfolio</p></div>
    </div>
    """, unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("Get Started", use_container_width=True):
            st.session_state.show_landing = False
            st.rerun()

# ============================================================================
# LOGIN PAGE (supports email OR TRN)
# ============================================================================
def login_page():
    left_col, right_col = st.columns([1, 1.2], gap="medium")
    with left_col:
        st.markdown('<div class="card" style="max-width:360px; margin:0 auto;">', unsafe_allow_html=True)
        st.markdown('<h2 style="text-align:center;">Secure Access</h2>', unsafe_allow_html=True)
        st.markdown('<p style="text-align:center;">Enter your credentials to access the portal.</p>', unsafe_allow_html=True)
        tab1, tab2 = st.tabs(["LOGIN", "SIGN UP"])
        with tab1:
            with st.form("login_form"):
                # Changed label to "Email / TRN"
                identifier = st.text_input("Email Address or TRN", placeholder="name@domain.com or TCH-ABCD1234")
                password = st.text_input("Password", type="password", placeholder="••••••••")
                col_a, col_b = st.columns(2)
                with col_a:
                    remember = st.checkbox("Remember me")
                with col_b:
                    st.markdown('<a href="#" style="color:#111827; text-decoration:none; font-weight:600;">Forgot password?</a>', unsafe_allow_html=True)
                submitted = st.form_submit_button("Sign In", use_container_width=True)
                if submitted:
                    users = load_users()
                    # Check if identifier matches any email (username) OR any linked_trn (for students) OR any trn (for professors)
                    user_found = None
                    for email, data in users.items():
                        if identifier == email:
                            user_found = (email, data)
                            break
                        if data.get("linked_trn") == identifier or data.get("trn") == identifier:
                            user_found = (email, data)
                            break
                    if user_found and user_found[1]["password"] == password:
                        st.session_state.logged_in = True
                        st.session_state.current_user = user_found[0]  # store email as identifier
                        st.session_state.user_role = user_found[1].get("role", "student")
                        refresh_students()
                        if st.session_state.user_role == "student":
                            reset_level1_cases()
                            add_notif(user_found[0], "Welcome back.")
                        st.rerun()
                    else:
                        st.error("Invalid credentials")
        with tab2:
            with st.form("signup_form"):
                role = st.selectbox("I am a", ["Student", "Professor"])
                full_name = st.text_input("Full Name")
                email = st.text_input("Email Address")
                password = st.text_input("Password", type="password")
                trn_input = ""
                if role == "Student":
                    trn_input = st.text_input("Teacher Registration Number (TRN)", placeholder="e.g., TCH-ABCD1234")
                agree = st.checkbox("I agree to Terms & Conditions")
                submitted = st.form_submit_button("Create Account", use_container_width=True)
                if submitted:
                    if not full_name or not email or not password or not agree or (role == "Student" and not trn_input):
                        st.error("All fields required and must agree to terms.")
                        st.stop()
                    users = load_users()
                    if email in users:
                        st.error("Email already exists.")
                        st.stop()
                    if role == "Student":
                        # Validate TRN exists in any professor account
                        prof_exists = any(usr.get("role") == "professor" and usr.get("trn") == trn_input for usr in users.values())
                        if not prof_exists:
                            st.error("Invalid Teacher Registration Number.")
                            st.stop()
                        linked_trn = trn_input
                    else:
                        # Professor: automatically generate a new TRN
                        existing_trns = {usr.get("trn") for usr in users.values() if usr.get("role") == "professor"}
                        trn = generate_trn()
                        while trn in existing_trns:
                            trn = generate_trn()
                    uid = max([d["id"] for d in users.values()], default=0) + 1
                    user_data = {
                        "password": password,
                        "full_name": full_name,
                        "role": role.lower(),
                        "level": 1 if role == "Student" else 0,
                        "score": 0,
                        "wins": 0,
                        "losses": 0,
                        "id": uid,
                        "avatar": full_name[0].upper()
                    }
                    if role == "Professor":
                        user_data["trn"] = trn
                    else:
                        user_data["linked_trn"] = linked_trn
                    users[email] = user_data
                    save_users(users)
                    refresh_students()
                    if role == "Professor":
                        st.success(f"Account created! Your Teacher Registration Number is:\n\n`{trn}`\n\nShare this with your students.")
                    else:
                        st.success("Account created! Please login.")
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with right_col:
        image_path = "image.jpeg"
        if os.path.exists(image_path):
            st.image(image_path, use_container_width=False)
        else:
            st.error("Image 'image.jpeg' not found. Please place it in the same folder.")
            st.image("https://images.unsplash.com/photo-1589829545856-d10d557cf95f?w=400&h=300&fit=crop", use_container_width=False)

# ============================================================================
# PROFESSOR DASHBOARD
# ============================================================================
def professor_dashboard():
    st.markdown(f"""
    <div class="dashboard-header">
        <div class="logo"><h1>⚖️ THE BENCH</h1><p>Professor Dashboard</p></div>
        <div class="user-avatar">P</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.session_state.user_role = None
        st.rerun()
    users = load_users()
    professor = users.get(st.session_state.current_user, {})
    trn = professor.get("trn", "")
    if not trn:
        st.error("No TRN found for your account.")
        return
    st.markdown(f"""
    <div style="background: #eef2ff; border-radius: 20px; padding: 1rem; margin: 1rem 0; text-align: center;">
        <p>Your Teacher Registration Number (share with students)</p>
        <div style="font-family: monospace; font-size: 1.2rem; font-weight: 700; color: #1e3a5f; background: white; padding: 0.3rem 0.6rem; border-radius: 8px; display: inline-block;">{trn}</div>
    </div>
    """, unsafe_allow_html=True)
    students = {uname: data for uname, data in users.items() if data.get("role") == "student" and data.get("linked_trn") == trn}
    if not students:
        st.info("No students have registered with your TRN yet.")
        return
    history = load_history()
    for uname, data in students.items():
        completed = sum(1 for h in history if h.get("plaintiff_name") == uname or h.get("defendant_name") == uname)
        data["cases_completed"] = completed
    sorted_students = sorted(students.items(), key=lambda x: x[1]["score"], reverse=True)
    st.subheader("📊 Student Performance")
    st.markdown("""
    <div style="overflow-x: auto;">
        <table style="width:100%; border-collapse: collapse;">
            <thead><tr style="border-bottom:2px solid #e2e8f0;"><th>Student</th><th>Score</th><th>Level</th><th>W/L</th><th>Cases</th></tr></thead>
            <tbody>
    """, unsafe_allow_html=True)
    for uname, data in sorted_students:
        st.markdown(f"<tr><td>{data.get('full_name', uname)}</td><td>{data['score']}</td><td>{data['level']}</td><td>{data['wins']}/{data['losses']}</td><td>{data.get('cases_completed',0)}</td></tr>", unsafe_allow_html=True)
    st.markdown("</tbody></table></div>", unsafe_allow_html=True)
    avg_score = sum(d["score"] for d in students.values()) / len(students)
    avg_level = sum(d["level"] for d in students.values()) / len(students)
    total_cases = sum(d.get("cases_completed", 0) for d in students.values())
    col1, col2, col3 = st.columns(3)
    with col1: st.markdown(f'<div class="stat-card"><div class="stat-number">{avg_score:.1f}</div><div class="stat-label">Avg Score</div></div>', unsafe_allow_html=True)
    with col2: st.markdown(f'<div class="stat-card"><div class="stat-number">{avg_level:.1f}</div><div class="stat-label">Avg Level</div></div>', unsafe_allow_html=True)
    with col3: st.markdown(f'<div class="stat-card"><div class="stat-number">{total_cases}</div><div class="stat-label">Total Cases</div></div>', unsafe_allow_html=True)

# ============================================================================
# DRAFTING LAB & PORTFOLIO
# ============================================================================
def drafting_lab():
    st.markdown('<div class="dashboard-header" style="margin-top:0;"><div class="logo"><h1>📝 Drafting Lab</h1><p>Practice with AI feedback</p></div></div>', unsafe_allow_html=True)
    doc_type = st.selectbox("Select document type", ["Plaint", "Written Statement", "Evidence Affidavit", "Written Arguments"])
    templates = {
        "Plaint": "1. Court name\n2. Suit number\n3. Parties\n4. Cause of action\n5. Limitation\n6. Valuation\n7. Prayer\n8. Verification",
        "Written Statement": "1. Preliminary objections\n2. Denials (specific)\n3. Admissions\n4. Counter‑claims\n5. Verification",
        "Evidence Affidavit": "1. Witness details\n2. List of exhibits\n3. Affidavit text\n4. Verification",
        "Written Arguments": "1. Synopsis\n2. Issues\n3. Submissions with precedents\n4. Conclusion"
    }
    st.info(f"**Structure:**\n{templates[doc_type]}")
    draft = st.text_area(f"Write your {doc_type}", height=300, placeholder="Start drafting here...")
    if st.button("Get AI Feedback"):
        if draft.strip():
            feedback = []
            if len(draft) < 200:
                feedback.append("Your draft is too short. Add more facts and legal reasoning.")
            if "section" not in draft.lower() and "act" not in draft.lower():
                feedback.append("Missing legal provisions. Cite relevant sections or Acts.")
            if "prayer" not in draft.lower() and "order" not in draft.lower():
                feedback.append("No prayer/relief clause found. Specify what you want the court to order.")
            if feedback:
                st.warning("\n".join(feedback))
            else:
                st.success("Your draft looks good! You have included key elements.")
            st.info("💡 Tip: Use clear headings, cite case laws (e.g., 'Lalman Shukla v. Gauri Dutt'), and always include verification.")
        else:
            st.error("Please write something to get feedback.")
    if st.button("💾 Save to Portfolio"):
        if draft.strip():
            portfolio_entry = {
                "user": st.session_state.current_user,
                "doc_type": doc_type,
                "content": draft,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            portfolio = load_portfolio()
            portfolio.append(portfolio_entry)
            save_portfolio(portfolio)
            st.session_state.portfolio = portfolio
            st.success("Draft saved to your portfolio!")
        else:
            st.error("Cannot save empty draft.")

def view_portfolio():
    st.markdown('<div class="dashboard-header" style="margin-top:0;"><div class="logo"><h1>📁 My Portfolio</h1><p>All your drafted documents</p></div></div>', unsafe_allow_html=True)
    portfolio = load_portfolio()
    user_portfolio = [p for p in portfolio if p.get("user") == st.session_state.current_user]
    if not user_portfolio:
        st.info("No drafts saved yet. Go to Drafting Lab to create and save documents.")
    else:
        for i, entry in enumerate(user_portfolio):
            with st.expander(f"{entry['doc_type']} – {entry['date']}"):
                st.text(entry['content'])
                st.download_button(f"Download {entry['doc_type']}", data=entry['content'], file_name=f"{entry['doc_type']}_{i}.txt", key=f"download_{i}")

# ============================================================================
# COURT PROCEDURES (students)
# ============================================================================
COURTS = {1: "Junior Civil Judge", 2: "Sessions", 3: "District", 5: "High Court", 7: "Supreme"}
PROCEDURES = {
    "civil": [
        {"step": 1, "name": "Plaint", "role": "Plaintiff", "desc": "File plaint", "fields": ["court", "suit_no", "plaintiff", "defendant", "cause", "valuation", "prayer"]},
        {"step": 2, "name": "Written Statement", "role": "Defendant", "desc": "File WS", "fields": ["preliminary", "denials", "admissions", "counter"]},
        {"step": 3, "name": "Issues", "role": "Court", "desc": "Frame issues", "fields": []},
        {"step": 4, "name": "Plaintiff Evidence", "role": "Plaintiff", "desc": "Evidence", "fields": ["witness", "exhibits", "affidavit"]},
        {"step": 5, "name": "Defendant Evidence", "role": "Defendant", "desc": "Evidence", "fields": ["witness", "exhibits", "affidavit"]},
        {"step": 6, "name": "Arguments", "role": "Both", "desc": "Written arguments", "fields": ["synopsis", "issues", "precedents"]},
        {"step": 7, "name": "Video Hearing", "role": "Both", "desc": "Live video + cross‑examination", "fields": []},
        {"step": 8, "name": "Judgment", "role": "Court", "desc": "Verdict", "fields": []}
    ]
}
def get_procedure(level): return PROCEDURES["civil"]
def create_jitsi_room(): return f"https://meet.jit.si/bench_{uuid.uuid4().hex[:8]}"
def score_submission(data, side):
    filled = sum(1 for v in data.values() if v and str(v).strip())
    total = len(data)
    score = (filled / total) * 50 if total else 0
    text = " ".join(str(v) for v in data.values()).lower()
    keywords = sum(1 for kw in ["section","act","contract","breach","evidence","article","v."] if kw in text)
    score += min(keywords * 4, 30)
    return int(min(100, max(0, score)))

def cross_examination(side, case_title):
    questions = {
        "Plaintiff": [
            "Can you describe the exact date and time of the incident?",
            "Do you have any documentary evidence to support your claim?",
            "Were there any witnesses? Can you name them?",
            "Why should the court believe your version over the defendant's?",
            "Did you sign any agreement related to this dispute?"
        ],
        "Defendant": [
            "Do you admit that you were present at the scene?",
            "Can you produce any independent witness?",
            "Why should the court believe your denial?",
            "Is there any written proof that you fulfilled your obligations?",
            "Did you ever make a contrary statement in the past?"
        ]
    }
    q_list = questions.get(side, questions["Plaintiff"])
    st.markdown("#### 🎙️ AI Cross‑Examination")
    score = 0
    for idx, q in enumerate(q_list):
        st.markdown(f"**Question {idx+1}:** {q}")
        answer = st.text_area(f"Your answer", key=f"cross_{idx}", height=80)
        if answer.strip():
            if len(answer) > 50:
                score += 2
            if "because" in answer.lower() or "since" in answer.lower():
                score += 1
            if "evidence" in answer.lower() or "document" in answer.lower():
                score += 2
    total_possible = len(q_list)*5
    cross_score = min(100, int((score/total_possible)*100)) if total_possible > 0 else 0
    st.info(f"**AI Cross‑examination score:** {cross_score}/100")
    return cross_score

# ============================================================================
# STUDENT MAIN APP (with AI Senior Advocate tips)
# ============================================================================
def student_app():
    refresh_students()
    curr = next((s for s in st.session_state.students.values() if s["name"] == st.session_state.current_user), None)
    if not curr:
        st.session_state.logged_in = False
        st.rerun()
        return
    
    # Header
    avatar_letter = curr["avatar"] if "avatar" in curr else curr["name"][0].upper()
    st.markdown(f"""
    <div class="dashboard-header">
        <div class="logo"><h1>⚖️ THE BENCH</h1><p>AI‑powered legal education</p></div>
        <div class="user-avatar">{avatar_letter}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Notifications
    unread = unread_count(curr['name'])
    if st.button(f"🔔 Notifications ({unread})"):
        mark_read(curr['name'])
        notifs = st.session_state.notifs.get(curr['name'], [])
        if notifs:
            for n in notifs:
                st.write(f"- [{n['time']}] {n['msg']}")
        else:
            st.info("No notifications")
    
    # Two‑column layout: sidebar + main
    col_sidebar, col_main = st.columns([1, 3])
    with col_sidebar:
        # Profile summary
        st.markdown(f"""
        <div class="sidebar-card" style="text-align:center;">
            <div style="font-weight:700; font-size:1.1rem;">{curr['name']}</div>
            <div style="font-size:0.8rem; color:#64748b;">{COURTS.get(curr['level'], 'Junior Civil Judge')}</div>
            <div style="margin-top:0.5rem; background:#f1f5f9; border-radius:12px; padding:0.3rem;">
                Score: <strong>{curr['score']}</strong> &nbsp;|&nbsp; Level: {curr['level']} &nbsp;|&nbsp; {curr['wins']}W/{curr['losses']}L
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Leaderboard
        st.markdown('<div class="sidebar-card"><div class="sidebar-title">🏆 LEADERBOARD</div>', unsafe_allow_html=True)
        all_students_only = [s for s in st.session_state.students.values() if s.get("role") == "student"]
        sorted_students = sorted(all_students_only, key=lambda x: x["score"], reverse=True)
        for i, s in enumerate(sorted_students[:10]):
            st.markdown(f'<div class="leaderboard-item"><span class="rank">{i+1}</span><span>{s["name"]}</span><span style="font-weight:600;">{s["score"]}</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Case History
        st.markdown('<div class="sidebar-card"><div class="sidebar-title">📜 CASE HISTORY</div>', unsafe_allow_html=True)
        user_history = [h for h in st.session_state.history if h.get("plaintiff_name") == curr["name"] or h.get("defendant_name") == curr["name"]]
        if user_history:
            for h in user_history[-5:]:
                st.write(f"**{h['case_title']}** – {h['verdict']} won")
        else:
            st.info("No completed cases yet.")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # AI Advisor
        st.markdown('<div class="sidebar-card"><div class="sidebar-title">🤖 AI LEGAL ADVISOR</div>', unsafe_allow_html=True)
        q = st.text_area("Ask a legal question", height=80, key="sidebar_ai")
        if st.button("Get Advice"):
            if q.strip():
                with st.spinner("Consulting the AI Judge..."):
                    ans = legal_advisor(q)
                st.info(ans)
            else:
                st.warning("Enter a question.")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Refresh cases & logout
        if st.button("🔄 Refresh Cases"):
            reset_level1_cases()
            st.success("Level‑1 cases reset!")
            st.rerun()
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.current_user = None
            st.session_state.user_role = None
            st.rerun()
    
    with col_main:
        # Stats row
        col_a, col_b, col_c = st.columns(3)
        with col_a: st.markdown(f'<div class="stat-card"><div class="stat-number">{curr["level"]}</div><div class="stat-label">Court Level</div></div>', unsafe_allow_html=True)
        with col_b: st.markdown(f'<div class="stat-card"><div class="stat-number">{curr["score"]}</div><div class="stat-label">Total Score</div></div>', unsafe_allow_html=True)
        with col_c: st.markdown(f'<div class="stat-card"><div class="stat-number">{curr["wins"]}/{curr["losses"]}</div><div class="stat-label">Wins/Losses</div></div>', unsafe_allow_html=True)
        
        # Tabs
        tab1, tab2, tab3, tab4 = st.tabs(["📋 Cases", "📝 Drafting Lab", "📁 Portfolio", "⚙️ Active Matters"])
        
        # Tab 1: Cases
        with tab1:
            avail = [c for c in st.session_state.CASES if c["level"] <= curr["level"] and not c.get("taken", False)]
            if st.button("➕ New Case"):
                new_case()
            if not avail:
                st.warning("No cases available. Use 'Refresh Cases' in sidebar.")
            else:
                for case in avail:
                    st.markdown(f"""
                    <div class="case-card">
                        <div class="case-title">{case['title']}</div>
                        <div><span class="badge">Level {case['level']}</span></div>
                        <div>{case['facts'][:100]}…</div>
                        <div><span class="jurisdiction">🏛️ {case.get('jurisdiction', 'Not specified')}</span></div>
                    </div>
                    """, unsafe_allow_html=True)
                    with st.expander("View full case & join"):
                        st.write(case["facts"])
                        side = st.radio("Appear as", ("Plaintiff","Defendant"), key=f"side_{case['id']}", horizontal=True)
                        if st.button(f"Join as {side}", key=f"join_{case['id']}"):
                            pending = load_pending()
                            ckey = str(case['id'])
                            if side == "Plaintiff":
                                if ckey in pending and "defendant" in pending[ckey]:
                                    opp = pending[ckey]["defendant"]
                                    opp_id = next(s["id"] for s in st.session_state.students.values() if s["name"]==opp)
                                    match = {
                                        "id": len(st.session_state.matches)+1,
                                        "case": case,
                                        "plaintiff_id": curr["id"], "defendant_id": opp_id,
                                        "plaintiff_name": curr["name"], "defendant_name": opp,
                                        "court_level": max(curr["level"], next(s["level"] for s in st.session_state.students.values() if s["id"]==opp_id)),
                                        "current_step": 1, "completed": [], "submissions": {}, "video_scores": {}, "verdict": None, "video_url": None, "cross_score": None
                                    }
                                    proc = get_procedure(1)
                                    for step in proc: match["submissions"][str(step["step"])] = {}
                                    st.session_state.matches.append(match)
                                    save_matches(st.session_state.matches)
                                    del pending[ckey]
                                    save_pending(pending)
                                    case["taken"] = True
                                    save_cases(st.session_state.CASES)
                                    add_notif(curr["name"], f"Match vs {opp} – {case['title']}")
                                    add_notif(opp, f"Match vs {curr['name']} – {case['title']}")
                                    st.success(f"✅ Match created! You (Plaintiff) vs {opp}")
                                    st.rerun()
                                else:
                                    pending.setdefault(ckey, {})["plaintiff"] = curr["name"]
                                    save_pending(pending)
                                    case["taken"] = True
                                    save_cases(st.session_state.CASES)
                                    st.info("⏳ Waiting for opponent.")
                                    st.rerun()
                            else:
                                if ckey in pending and "plaintiff" in pending[ckey]:
                                    opp = pending[ckey]["plaintiff"]
                                    opp_id = next(s["id"] for s in st.session_state.students.values() if s["name"]==opp)
                                    match = {
                                        "id": len(st.session_state.matches)+1,
                                        "case": case,
                                        "plaintiff_id": opp_id, "defendant_id": curr["id"],
                                        "plaintiff_name": opp, "defendant_name": curr["name"],
                                        "court_level": max(curr["level"], next(s["level"] for s in st.session_state.students.values() if s["id"]==opp_id)),
                                        "current_step": 1, "completed": [], "submissions": {}, "video_scores": {}, "verdict": None, "video_url": None, "cross_score": None
                                    }
                                    proc = get_procedure(1)
                                    for step in proc: match["submissions"][str(step["step"])] = {}
                                    st.session_state.matches.append(match)
                                    save_matches(st.session_state.matches)
                                    del pending[ckey]
                                    save_pending(pending)
                                    case["taken"] = True
                                    save_cases(st.session_state.CASES)
                                    add_notif(curr["name"], f"Match vs {opp} – {case['title']}")
                                    add_notif(opp, f"Match vs {curr['name']} – {case['title']}")
                                    st.success(f"✅ Match created! You (Defendant) vs {opp}")
                                    st.rerun()
                                else:
                                    pending.setdefault(ckey, {})["defendant"] = curr["name"]
                                    save_pending(pending)
                                    case["taken"] = True
                                    save_cases(st.session_state.CASES)
                                    st.info("⏳ Waiting for opponent.")
                                    st.rerun()
        
        # Tab 2: Drafting Lab
        with tab2:
            drafting_lab()
        
        # Tab 3: Portfolio
        with tab3:
            view_portfolio()
        
        # Tab 4: Active Matters (with AI Senior Advocate tips)
        with tab4:
            my_matches = [m for m in st.session_state.matches if m["plaintiff_name"]==curr["name"] or m["defendant_name"]==curr["name"]]
            if not my_matches:
                st.info("No active matches. Join a case from the Cases tab.")
            else:
                for match in my_matches:
                    case = match["case"]
                    proc = get_procedure(1)
                    step_idx = match["current_step"] - 1
                    if step_idx >= len(proc):
                        if not match.get("verdict"):
                            st.success(f"Case #{match['id']}: All steps done – ready for judgment.")
                        continue
                    step = proc[step_idx]
                    side = "Plaintiff" if match["plaintiff_name"]==curr["name"] else "Defendant"
                    allowed = step["role"].split("/")
                    if side not in allowed and "Both" not in allowed and "Court" not in allowed:
                        st.info(f"Case #{match['id']}: awaiting {step['role']} for {step['name']}.")
                        continue
                    with st.expander(f"Case #{match['id']}: {case['title']} – {step['name']}"):
                        st.write(f"**Procedure:** {step['desc']}")
                        # AI Senior Advocate tip
                        tip = senior_advocate_tip(case['title'], side, step['name'])
                        st.info(f"👨‍⚖️ **AI Senior Advocate Tip:** {tip}")
                        if step["fields"]:
                            with st.form(key=f"form_{match['id']}_{step['step']}"):
                                data = {}
                                for field in step["fields"]:
                                    data[field] = st.text_area(field.replace("_"," ").title(), height=60)
                                if st.form_submit_button("Submit"):
                                    score = score_submission(data, side)
                                    match["submissions"][str(step["step"])][side] = {"data": data}
                                    match["completed"].append(step["step"])
                                    match["current_step"] += 1
                                    curr["score"] += score
                                    users = load_users()
                                    users[curr["name"]]["score"] = curr["score"]
                                    save_users(users)
                                    save_matches(st.session_state.matches)
                                    add_notif(curr["name"], f"{step['name']} submitted (+{score} pts)")
                                    st.success(f"Score: {score}/100")
                                    st.rerun()
                        else:
                            if step["name"] == "Video Hearing":
                                if not match.get("video_url"):
                                    match["video_url"] = create_jitsi_room()
                                    save_matches(st.session_state.matches)
                                st.markdown(f"[🎥 Join Virtual Courtroom]({match['video_url']})")
                                st.components.v1.html(f'<iframe src="{match["video_url"]}" width="100%" height="400" allow="camera; microphone; fullscreen"></iframe>', height=420)
                                rating = st.slider("Rate your oral advocacy (0-100)", 0, 100, 70, key=f"video_rate_{match['id']}")
                                if st.button("Conclude Hearing & Proceed to Cross‑examination"):
                                    cross_score = cross_examination(side, case['title'])
                                    match["cross_score"] = cross_score
                                    match["completed"].append(step["step"])
                                    match["current_step"] += 1
                                    save_matches(st.session_state.matches)
                                    add_notif(curr["name"], f"Cross‑examination score: {cross_score}")
                                    st.success(f"Cross‑examination completed! Score: {cross_score}/100")
                                    st.rerun()
                            else:
                                if st.button(f"Proceed to {step['name']}"):
                                    match["completed"].append(step["step"])
                                    match["current_step"] += 1
                                    save_matches(st.session_state.matches)
                                    st.rerun()
        
        # Final judgment (after all steps)
        my_matches = [m for m in st.session_state.matches if m["plaintiff_name"]==curr["name"] or m["defendant_name"]==curr["name"]]
        ready = [m for m in my_matches if m["current_step"] > len(get_procedure(1)) and not m.get("verdict")]
        if ready:
            st.subheader("⚖️ Deliver Verdict")
            for match in ready:
                if st.button(f"Pronounce Judgment – Case #{match['id']}"):
                    p_total = sum(len(val.get("data", {}).get("Plaintiff","")) for key,val in match["submissions"].items() if "Plaintiff" in val)
                    d_total = sum(len(val.get("data", {}).get("Defendant","")) for key,val in match["submissions"].items() if "Defendant" in val)
                    p_written = min(100, p_total//10)
                    d_written = min(100, d_total//10)
                    p_video = match.get("video_scores", {}).get(match["plaintiff_name"], 50)
                    d_video = match.get("video_scores", {}).get(match["defendant_name"], 50)
                    p_cross = match.get("cross_score", 50) if match["plaintiff_name"] == curr["name"] else 50
                    d_cross = match.get("cross_score", 50) if match["defendant_name"] == curr["name"] else 50
                    final_p = (p_written + p_video + p_cross)//3
                    final_d = (d_written + d_video + d_cross)//3
                    winner = match["plaintiff_name"] if final_p > final_d else match["defendant_name"]
                    loser = match["defendant_name"] if winner == match["plaintiff_name"] else match["plaintiff_name"]
                    users = load_users()
                    users[winner]["score"] += 20
                    users[loser]["score"] += 20
                    users[winner]["wins"] += 1
                    users[loser]["losses"] += 1
                    save_users(users)
                    refresh_students()
                    updated_winner = next((s for s in st.session_state.students.values() if s["name"] == winner), None)
                    promo = None
                    if updated_winner and updated_winner["level"] < 7:
                        required = updated_winner["level"] * 100
                        if updated_winner["score"] >= required:
                            old = updated_winner["level"]
                            updated_winner["level"] += 1
                            u = load_users()
                            u[winner]["level"] = updated_winner["level"]
                            save_users(u)
                            refresh_students()
                            promo = (winner, old, updated_winner["level"])
                    match["verdict"] = winner
                    save_matches(st.session_state.matches)
                    history_entry = {
                        "case_title": match["case"]["title"],
                        "plaintiff_name": match["plaintiff_name"],
                        "defendant_name": match["defendant_name"],
                        "verdict": winner,
                        "date": datetime.now().strftime("%Y-%m-%d")
                    }
                    history = load_history()
                    history.append(history_entry)
                    save_history(history)
                    st.session_state.history = history
                    st.session_state.matches = [m for m in st.session_state.matches if m["id"] != match["id"]]
                    save_matches(st.session_state.matches)
                    add_notif(winner, f"Won Case #{match['id']} (+20 pts)!")
                    add_notif(loser, f"Lost Case #{match['id']} (+20 pts for participation).")
                    st.markdown(f"""
                    <div class="verdict-box">
                        <b>⚖️ FINAL JUDGMENT</b><br>
                        <b>Case:</b> {match['case']['title']}<br>
                        <b>Plaintiff score:</b> {final_p:.1f} (Written: {p_written}, Video: {p_video}, Cross: {p_cross})<br>
                        <b>Defendant score:</b> {final_d:.1f} (Written: {d_written}, Video: {d_video}, Cross: {d_cross})<br>
                        <b>Verdict:</b> {winner} prevails.<br>
                        <b>Points:</b> Both receive 20 points.<br>
                        <small>{datetime.now().strftime('%d-%m-%Y')}</small>
                    </div>
                    """, unsafe_allow_html=True)
                    if promo:
                        st.balloons()
                        st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #f5a623, #ffd89b); padding: 1rem; border-radius: 20px; text-align: center;">
                            <h2>🎉 CONGRATULATIONS, {promo[0]}! 🎉</h2>
                            <p>Promoted from Level {promo[1]} to Level {promo[2]}!</p>
                        </div>
                        """, unsafe_allow_html=True)
                        add_notif(promo[0], f"Promoted to Level {promo[2]}!")
                    st.rerun()
    
    st.markdown('<div class="footer">© THE BENCH – AI‑powered legal education</div>', unsafe_allow_html=True)

# ============================================================================
# ENTRY POINT
# ============================================================================
if st.session_state.get("logged_in", False):
    if st.session_state.get("user_role") == "professor":
        professor_dashboard()
    else:
        student_app()
else:
    if st.session_state.get("show_landing", True):
        landing_page()
    else:
        login_page()