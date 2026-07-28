import streamlit as st
from engine import load_dataset, get_recommendations

st.set_page_config(
    page_title="TechMatch — AI Career Recommender",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0b0f1a;
    font-family: 'Inter', sans-serif;
    color: #e2e8f0;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse at 20% 0%, #0f1f3d 0%, #0b0f1a 50%, #0b0f1a 100%);
    min-height: 100vh;
}

[data-testid="stHeader"] { background: transparent; }
section[data-testid="stSidebar"] { display: none; }
footer { display: none; }
#MainMenu { display: none; }
[data-testid="stToolbar"] { display: none; }

.block-container { padding: 0 !important; max-width: 100% !important; }

.hero {
    padding: 72px 80px 56px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
    position: relative;
    overflow: hidden;
}

.hero::before {
    content: '';
    position: absolute;
    top: -120px; right: -80px;
    width: 500px; height: 500px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(99,102,241,0.12) 0%, transparent 70%);
    pointer-events: none;
}

.eyebrow {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.eyebrow::after {
    content: '';
    display: inline-block;
    width: 32px; height: 1px;
    background: #6366f1;
}

.herotitle {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(36px, 5vw, 58px);
    font-weight: 700;
    line-height: 1.08;
    color: #f1f5f9;
    margin-bottom: 18px;
    letter-spacing: -0.02em;
}

.herotitle span {
    background: linear-gradient(135deg, #6366f1 0%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.herosub {
    font-size: 17px;
    color: #94a3b8;
    max-width: 560px;
    line-height: 1.65;
    font-weight: 400;
}

.statrow {
    display: flex;
    gap: 48px;
    margin-top: 40px;
}

.statitem { display: flex; flex-direction: column; gap: 4px; }

.statnum {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 26px;
    font-weight: 700;
    color: #f1f5f9;
}

.statlbl {
    font-size: 12px;
    color: #64748b;
    font-weight: 500;
    letter-spacing: 0.05em;
}

.maincontent {
    padding: 56px 80px;
    display: grid;
    grid-template-columns: 380px 1fr;
    gap: 48px;
    align-items: start;
}

.inputpanel {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 36px;
    position: sticky;
    top: 32px;
}

.panellabel {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 13px;
    font-weight: 600;
    color: #6366f1;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.paneltitle {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 6px;
}

.paneldesc {
    font-size: 13.5px;
    color: #64748b;
    line-height: 1.6;
    margin-bottom: 28px;
}

.divider { height: 1px; background: rgba(255,255,255,0.06); margin: 28px 0; }

.skilltags { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }

.skilltag {
    background: rgba(99,102,241,0.15);
    border: 1px solid rgba(99,102,241,0.3);
    color: #a5b4fc;
    padding: 4px 12px;
    border-radius: 100px;
    font-size: 12px;
    font-weight: 500;
}

.resultspanel { display: flex; flex-direction: column; gap: 20px; }

.resultstitle {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 8px;
}

.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 28px 32px;
    position: relative;
    overflow: hidden;
}

.cardtop {
    background: rgba(99,102,241,0.04);
    border-color: rgba(99,102,241,0.25);
}

.card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    background: #6366f1;
    opacity: 0;
}

.cardtop::before { opacity: 1; }

.rankbadge {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 10px;
}

.rankbadgetop { color: #a78bfa; }

.cardrole {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 16px;
}

.scorerow { display: flex; align-items: center; gap: 14px; margin-bottom: 20px; }

.scoretrack {
    flex: 1; height: 5px;
    background: rgba(255,255,255,0.07);
    border-radius: 100px;
    overflow: hidden;
}

.scorefill {
    height: 100%;
    border-radius: 100px;
    background: linear-gradient(90deg, #6366f1, #a78bfa);
}

.scorevalue {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 15px;
    font-weight: 700;
    color: #a5b4fc;
    min-width: 42px;
    text-align: right;
}

.matchedlbl {
    font-size: 12px;
    color: #64748b;
    font-weight: 500;
    margin-bottom: 10px;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

.matchedtags { display: flex; flex-wrap: wrap; gap: 7px; }

.matchedtag {
    background: rgba(16,185,129,0.1);
    border: 1px solid rgba(16,185,129,0.25);
    color: #6ee7b7;
    padding: 4px 11px;
    border-radius: 100px;
    font-size: 12px;
    font-weight: 500;
}

.nomatch {
    background: rgba(100,116,139,0.1);
    border: 1px solid rgba(100,116,139,0.2);
    color: #64748b;
    padding: 4px 11px;
    border-radius: 100px;
    font-size: 12px;
    font-weight: 500;
}

.emptystate { text-align: center; padding: 80px 40px; }

.emptyicon { font-size: 48px; margin-bottom: 16px; opacity: 0.4; }

.emptytitle {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 18px;
    font-weight: 600;
    color: #334155;
    margin-bottom: 8px;
}

.emptysub { font-size: 14px; color: #1e293b; }

.algonote {
    background: rgba(99,102,241,0.05);
    border: 1px solid rgba(99,102,241,0.15);
    border-radius: 12px;
    padding: 16px 20px;
    margin-top: 16px;
    font-size: 12.5px;
    color: #64748b;
    line-height: 1.6;
}

.algonote strong { color: #a5b4fc; }

[data-testid="stMultiSelect"] > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
}

[data-testid="stMultiSelect"] [data-baseweb="tag"] {
    background: rgba(99,102,241,0.2) !important;
    border-color: rgba(99,102,241,0.4) !important;
}

[data-testid="stMultiSelect"] input { color: #e2e8f0 !important; }

div[data-baseweb="popover"] {
    background: #131929 !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important;
}

div[data-baseweb="popover"] li { color: #cbd5e1 !important; }
div[data-baseweb="popover"] li:hover { background: rgba(99,102,241,0.15) !important; }

button[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    color: white !important;
    padding: 12px 24px !important;
    width: 100% !important;
    letter-spacing: 0.02em !important;
}

button[data-testid="baseButton-primary"]:hover { opacity: 0.9 !important; }

button[data-testid="baseButton-secondary"] {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    color: #94a3b8 !important;
    width: 100% !important;
}

label[data-testid="stWidgetLabel"] p {
    color: #94a3b8 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    margin-bottom: 6px !important;
}

.stSlider > div > div > div { background: #6366f1 !important; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def get_df():
    return load_dataset("raw_skills.csv")


@st.cache_data
def get_all_skills(df):
    skills = set()
    for row in df["skills"]:
        for s in row.split():
            skills.add(s.strip())
    return sorted([s.replace("_", " ").title() for s in skills])


df = get_df()
allskills = get_all_skills(df)
totalroles = len(df)
totalskills = len(allskills)

st.markdown(f"""
<div class="hero">
    <div class="eyebrow">AI Recommendation Engine — Project 3</div>
    <h1 class="herotitle">Find Your <span>Career Path</span><br>Through Pattern Alignment</h1>
    <p class="herosub">
        Select your skills and let the engine compute cosine similarity across
        {totalroles} tech roles using TF-IDF weighted feature vectors.
    </p>
    <div class="statrow">
        <div class="statitem">
            <span class="statnum">{totalroles}</span>
            <span class="statlbl">Job Roles</span>
        </div>
        <div class="statitem">
            <span class="statnum">{totalskills}+</span>
            <span class="statlbl">Unique Skills</span>
        </div>
        <div class="statitem">
            <span class="statnum">TF-IDF</span>
            <span class="statlbl">Algorithm</span>
        </div>
        <div class="statitem">
            <span class="statnum">Cosine</span>
            <span class="statlbl">Similarity</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

colleft, colright = st.columns([1.1, 1.9], gap="large")

with colleft:
    st.markdown("""
    <div style="padding: 0 0 0 80px; padding-top: 48px;">
        <div class="inputpanel">
            <div class="panellabel">Step 1</div>
            <div class="paneltitle">Your Skills</div>
            <div class="paneldesc">Select at least 3 skills you already know or are learning.</div>
    """, unsafe_allow_html=True)

    selectedskills = st.multiselect(
        "Choose your skills",
        options=allskills,
        default=[],
        label_visibility="collapsed",
        placeholder="Search and select skills..."
    )

    st.markdown("""
        <div class="divider"></div>
        <div class="panellabel">Step 2</div>
        <div class="paneltitle">Results Count</div>
        <div class="paneldesc">How many top roles to surface.</div>
    """, unsafe_allow_html=True)

    topn = st.slider("Top N results", min_value=1, max_value=5, value=3, label_visibility="collapsed")

    if selectedskills:
        tagshtml = "".join(f'<span class="skilltag">{s}</span>' for s in selectedskills)
        st.markdown(f'<div class="skilltags">{tagshtml}</div>', unsafe_allow_html=True)

    st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

    run = st.button("⚡ Find My Career Match", type="primary")

    if selectedskills and len(selectedskills) < 3:
        remaining = 3 - len(selectedskills)
        st.markdown(f"""
        <div style="margin-top:12px;font-size:12.5px;color:#f59e0b;text-align:center;">
            Add {remaining} more skill{'s' if remaining > 1 else ''} for accurate matching
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
        <div class="algonote">
            <strong>Algorithm:</strong> Skills are vectorized via TF-IDF then compared
            to role vectors using Cosine Similarity — measuring angular alignment rather
            than magnitude, so a focused skill set matches just as accurately as a broad one.
        </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with colright:
    st.markdown('<div style="padding: 48px 80px 0 0;">', unsafe_allow_html=True)

    if run and len(selectedskills) >= 3:
        with st.spinner(""):
            results = get_recommendations(selectedskills, df, topn=topn)

        st.markdown(f"""
        <div class="resultstitle">Top {topn} Career Matches</div>
        """, unsafe_allow_html=True)

        medals = ["🥇 Best Match", "🥈 Strong Match", "🥉 Good Match"]

        for i, result in enumerate(results):
            pct = result["score"] * 100
            barwidth = min(pct, 100)
            matched = result["matched_skills"]
            label = medals[i] if i < 3 else f"#{i+1} Match"
            cardcls = "card cardtop" if i == 0 else "card"
            badgecls = "rankbadge rankbadgetop" if i == 0 else "rankbadge"

            if matched:
                tagshtml = "".join(
                    f'<span class="matchedtag">{s.replace("_", " ").title()}</span>'
                    for s in matched
                )
            else:
                tagshtml = '<span class="nomatch">No direct matches</span>'

            st.markdown(f"""
            <div class="{cardcls}">
                <div class="{badgecls}">{label}</div>
                <div class="cardrole">{result["role"]}</div>
                <div class="scorerow">
                    <div class="scoretrack">
                        <div class="scorefill" style="width:{barwidth:.1f}%"></div>
                    </div>
                    <div class="scorevalue">{pct:.1f}%</div>
                </div>
                <div class="matchedlbl">Skills you already have for this role</div>
                <div class="matchedtags">{tagshtml}</div>
                <div style="margin-top:14px;font-size:12px;color:#475569;">
                    {len(matched)} of {result["total_role_skills"]} required skills matched
                </div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

    elif run and len(selectedskills) < 3:
        st.markdown("""
        <div class="emptystate">
            <div class="emptyicon">⚠️</div>
            <div class="emptytitle">Not enough data</div>
            <div class="emptysub">Select at least 3 skills to generate meaningful recommendations.</div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="emptystate">
            <div class="emptyicon">⚡</div>
            <div class="emptytitle">No results yet</div>
            <div class="emptysub">Select your skills and click "Find My Career Match" to begin.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
