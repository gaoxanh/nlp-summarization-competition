import streamlit as st

st.set_page_config(page_title="N.T.X.Ngoc | Academic Profile", page_icon="🌿", layout="wide")

# ------------------- INFORMATION PROFILE -------------------
NAME = "Nguyen Thi Xuan Ngoc"
EMAIL = "Ngtxngocc@gmail.com"
AFFILIATION = "University of Information Technology · Vietnam"
TAGLINE = "A small archive of ideas, experiments, and things worth building."
ABOUT = ("Student researcher interested in Natural Language Processing, "
         "Graph Learning, and summarization.")
# ------------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;700;900&display=swap');
:root{
 --olive:#39452f; --olive2:#566447; --sage:#c7cdb7; --paper:#f4f2e9;
 --ink:#24251f; --muted:#74766c; --line:#d9d7cd; --accent:#e2b65b;
}
.stApp {background:var(--paper); color:var(--ink);}
header[data-testid="stHeader"]{background:transparent;}
#MainMenu, footer {visibility:hidden;}
.block-container {max-width:1280px; padding-top:1.5rem; padding-bottom:4rem;}
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
/* navbar */
.navbar {display:flex; justify-content:space-between; align-items:center; padding:14px 2px 18px;
 border-bottom:1px solid var(--line); margin-bottom:32px;}
.brand {font-size:20px;font-weight:900;letter-spacing:-1px;color:var(--olive);}
.navmeta {font-family:'DM Mono',monospace;font-size:11px;letter-spacing:1px;color:var(--muted);}
.kicker {font-family:'DM Mono',monospace;font-size:11px;letter-spacing:2px;color:var(--olive2);text-transform:uppercase;}
.hero-title {font-size:clamp(42px,7vw,86px);font-weight:900;letter-spacing:-5px;line-height:.92;color:var(--olive);margin:8px 0 20px;}
.hero-copy {font-size:16px;line-height:1.7;color:#55584c;max-width:620px;}
.hero-panel {background:var(--olive);color:var(--paper);border-radius:18px;padding:28px;min-height:320px;
 display:flex; flex-direction:column; justify-content:space-between; position:relative;overflow:hidden;}
.hero-panel .bigmark {font-size:72px;line-height:1;opacity:.9;}
.hero-panel .paneltext {font-family:'DM Mono',monospace;font-size:12px;letter-spacing:1.5px;line-height:1.8;}
.hero-panel .stamp {display:inline-block;border:1px solid #aeb79f;border-radius:50px;padding:8px 14px;width:max-content;
 font-family:'DM Mono',monospace;font-size:11px;color:#e3e8d8;}
.section-head {display:flex;justify-content:space-between;align-items:end;border-bottom:1px solid var(--line);
 padding-bottom:12px;margin:42px 0 20px;}
.section-head h2 {font-size:25px;font-weight:900;letter-spacing:-1px;margin:0;color:var(--olive);}
.section-head span {font-family:'DM Mono',monospace;font-size:11px;color:var(--muted);}
.card {background:#ebe9df;border:1px solid var(--line);border-radius:16px;padding:18px 18px 20px;
 min-height:220px;transition:transform .2s ease, background .2s ease;}
.card:hover {transform:translateY(-4px);background:#e5e4d8;}
.card-num {font-family:'DM Mono',monospace;font-size:11px;color:var(--olive2);}
.card-icon {font-size:42px;margin:25px 0 15px;}
.card-title {font-size:19px;font-weight:900;letter-spacing:-.6px;color:var(--olive);}
.card-desc {font-size:13px;color:var(--muted);line-height:1.6;margin-top:8px;}
.pill {display:inline-block;border-radius:99px;background:var(--sage);color:var(--olive);padding:6px 10px;
 font-family:'DM Mono',monospace;font-size:10px;margin:3px 3px 3px 0;}
.aboutbox {background:#e6e5da;border-radius:16px;padding:24px;border:1px solid var(--line);}
.footer {border-top:1px solid var(--line);padding-top:16px;margin-top:44px;color:var(--muted);
 font-family:'DM Mono',monospace;font-size:11px;display:flex;justify-content:space-between;}
a {color:var(--olive)!important;}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="navbar">
 <div class="brand">🌿 {NAME.upper()} / VAULT</div>
 <div class="navmeta">PERSONAL RESEARCH ARCHIVE &nbsp; · &nbsp; VIETNAM</div>
</div>
""", unsafe_allow_html=True)

# Hero columns
c1, c2 = st.columns([1.25, .85], gap="large")
with c1:
    st.markdown('<div class="kicker">WELCOME TO MY LITTLE ARCHIVE / 2026</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">RESEARCH.<br>IDEAS.<br>EXPERIMENTS.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-copy">{TAGLINE}<br><br>{ABOUT}</div>', unsafe_allow_html=True)
    st.markdown('<div style="margin-top:18px"><span class="pill">NLP</span><span class="pill">GRAPH LEARNING</span><span class="pill">SUMMARIZATION</span></div>', unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="hero-panel">
      <div class="stamp">FIELD NOTES / 001</div>
      <div class="bigmark">✳<br>🌱</div>
      <div class="paneltext">CURIOUS BY NATURE.<br>BUILDING, TESTING,<br>LEARNING IN PUBLIC.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-head"><h2>THE COLLECTION</h2><span>SELECTED WORK / 01—04</span></div>', unsafe_allow_html=True)

# Chibi illustration-like collection cards: emoji, decorative symbols and whimsical labels
items = [
    ("01", "🧠", "CODE SUMMARIZATION", "Graph-based source code summarization · AST / data-flow representations.", "GRAPH NLP"),
    ("02", "🗳️", "COLLECTIVE SUMMARIZATION", "Exploring ways to summarize citizen proposals while preserving viewpoints.", "MULTIDEMS · SOCIAL NLP"),
    ("03", "🧪", "EXPERIMENT LAB", "Model comparisons, evaluation, error analysis, and reproducible experiments.", "METHODS · EVALUATION"),
    ("04", "📚", "NOTES & REFERENCES", "A growing shelf of research ideas, papers, and learning notes.", "READING · IDEAS"),
]
cols=st.columns(2, gap="medium")
for i, item in enumerate(items):
    with cols[i%2]:
        num, icon, title, desc, tag=item
        st.markdown(f"""
        <div class="card">
          <div class="card-num">{num} / COLLECTION ITEM</div>
          <div class="card-icon">{icon} <span style="font-size:18px">✦</span></div>
          <div class="card-title">{title}</div>
          <div class="card-desc">{desc}</div>
          <div style="margin-top:12px"><span class="pill">{tag}</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.write("")

st.markdown('<div class="section-head"><h2>ABOUT THE ARCHIVIST</h2><span>PROFILE / CONTACT</span></div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="aboutbox">
 <div class="kicker">A LITTLE ABOUT ME</div>
 <p style="font-size:16px;line-height:1.8;color:#45473d;margin:12px 0 18px">{ABOUT}</p>
 <div style="font-weight:900;color:#39452f">{NAME}</div>
 <div style="font-size:13px;color:#74766c;margin-top:5px">{AFFILIATION}</div>
 <div style="font-family:'DM Mono',monospace;font-size:12px;margin-top:15px">✉ {EMAIL}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
 <span>BUILT WITH CURIOSITY · NOT FINISHED, JUST GROWING</span>
 <span>© 2026 / RESEARCH VAULT</span>
</div>
""", unsafe_allow_html=True)
