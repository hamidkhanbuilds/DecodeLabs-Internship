import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from model import (
    load_iris,
    load_laptops,
    prepare_data,
    train_model,
    evaluate_model,
    elbow_data,
    predict_one,
)

st.set_page_config(
    page_title="KNN Classifier — Project 2",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

DATASETS = {
    "Iris (Official)": {
        "loader": load_iris,
        "xaxis": "petal_length",
        "yaxis": "petal_width",
        "xlabel": "Petal Length (cm)",
        "ylabel": "Petal Width (cm)",
        "badge": "🌸",
        "note": None,
    },
    "Laptop Brand (Bonus)": {
        "loader": load_laptops,
        "xaxis": "Price_Euros",
        "yaxis": "RAM_GB",
        "xlabel": "Price (€)",
        "ylabel": "RAM (GB)",
        "badge": "💻",
        "note": "Real-world note: predicting laptop brand from specs alone typically gives ~45–50% accuracy. Different brands make near-identical machines — that's not a model failure, that's reality.",
    },
}

st.markdown("""
<div class="topbar">
    <span class="topbar-title">KNN Classifier</span>
    <span class="topbar-sub">Decode Labs · Project 2 · Data Classification Using AI</span>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="sidebar-head">Settings</div>', unsafe_allow_html=True)

    chosen = st.radio(
        "Dataset",
        options=list(DATASETS.keys()),
        format_func=lambda x: f"{DATASETS[x]['badge']} {x}",
    )

    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-section">Model Parameters</div>', unsafe_allow_html=True)

    k = st.slider("K — number of neighbors", 1, 30, 5)
    testsize = st.slider("Test set size", 0.10, 0.40, 0.20, 0.05, format="%.0f%%",
                         help="Percentage of data held out for testing")
    scaling = st.checkbox("StandardScaler (recommended)", value=True,
                          help="KNN uses distance — unscaled features with large ranges will dominate the result")

cfg = DATASETS[chosen]

@st.cache_data
def fetch(name):
    return DATASETS[name]["loader"]()

df, features, target, colors = fetch(chosen)

if cfg["note"]:
    st.info(cfg["note"], icon="ℹ️")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown('<div class="section-label">Dataset Preview</div>', unsafe_allow_html=True)
    st.dataframe(
        df[features + [target]].head(10),
        use_container_width=True,
        height=300,
    )
    st.caption(f"{len(df)} rows · {df[target].nunique()} classes · {len(features)} features")

with col2:
    st.markdown('<div class="section-label">Feature Distribution</div>', unsafe_allow_html=True)
    scatter = px.scatter(
        df, x=cfg["xaxis"], y=cfg["yaxis"], color=target,
        color_discrete_map=colors,
        labels={cfg["xaxis"]: cfg["xlabel"], cfg["yaxis"]: cfg["ylabel"]},
    )
    scatter.update_layout(
        plot_bgcolor="#F8F9FF",
        paper_bgcolor="rgba(0,0,0,0)",
        font_family="Inter",
        legend_title_text=target,
        margin=dict(t=20, b=20, l=10, r=10),
        height=300,
    )
    scatter.update_traces(marker=dict(size=7, opacity=0.8))
    st.plotly_chart(scatter, use_container_width=True)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

Xtrain, Xtest, ytrain, ytest, scaler = prepare_data(df, features, target, testsize=testsize, scale=scaling)
model = train_model(Xtrain, ytrain, k=k)
results = evaluate_model(model, Xtest, ytest)

st.markdown('<div class="section-label">Model Performance</div>', unsafe_allow_html=True)
st.caption("Accuracy alone misses the full picture — checking precision, recall, and F1 across all classes.")

m1, m2, m3, m4 = st.columns(4)
for col, label, val, card in zip(
    [m1, m2, m3, m4],
    ["Accuracy", "Precision", "Recall", "F1 Score"],
    [results["accuracy"], results["precision"], results["recall"], results["f1"]],
    ["card-blue", "card-purple", "card-pink", "card-teal"],
):
    with col:
        st.markdown(
            f'<div class="metric-card {card}">'
            f'<div class="metric-num">{val:.1%}</div>'
            f'<div class="metric-lbl">{label}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

left, right = st.columns([1.1, 1], gap="large")

with left:
    st.markdown('<div class="section-label">Confusion Matrix</div>', unsafe_allow_html=True)
    cm = results["cm"]
    lbls = results["labels"]

    cmfig = go.Figure(go.Heatmap(
        z=cm, x=lbls, y=lbls,
        colorscale=[[0, "#EEF0FF"], [1, "#4361EE"]],
        text=cm, texttemplate="%{text}",
        textfont={"size": 18, "color": "#1a1a2e"},
        showscale=False,
    ))
    cmfig.update_layout(
        xaxis_title="Predicted", yaxis_title="Actual",
        font_family="Inter",
        paper_bgcolor="rgba(0,0,0,0)",
        height=360,
        margin=dict(t=10, b=40, l=60, r=10),
    )
    cmfig.update_yaxes(autorange="reversed")
    st.plotly_chart(cmfig, use_container_width=True)

with right:
    st.markdown('<div class="section-label">Elbow Method — Choosing K</div>', unsafe_allow_html=True)
    ks, errors = elbow_data(Xtrain, ytrain, Xtest, ytest)

    efig = go.Figure()
    efig.add_trace(go.Scatter(
        x=ks, y=errors, mode="lines+markers",
        line=dict(color="#4361EE", width=2.5),
        marker=dict(color="#4361EE", size=5),
        name="Error rate",
    ))
    efig.add_vline(
        x=k, line_dash="dash", line_color="#F72585", line_width=1.5,
        annotation_text=f"K = {k}", annotation_font_color="#F72585",
    )
    efig.update_layout(
        xaxis_title="K", yaxis_title="Error Rate",
        plot_bgcolor="#F8F9FF",
        paper_bgcolor="rgba(0,0,0,0)",
        font_family="Inter",
        height=360,
        margin=dict(t=10, b=40, l=60, r=10),
        showlegend=False,
    )
    st.plotly_chart(efig, use_container_width=True)
    st.caption("Lower K can overfit; higher K can underfit. The elbow is usually the sweet spot.")

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

st.markdown('<div class="section-label">Try a Prediction</div>', unsafe_allow_html=True)
st.caption("Adjust the sliders and the model predicts in real time.")

pcols = st.columns(len(features))
inputvals = {}
for col, feat in zip(pcols, features):
    with col:
        fmin = float(df[feat].min())
        fmax = float(df[feat].max())
        fmed = float(df[feat].median())
        inputvals[feat] = st.slider(
            feat.replace("_", " ").title(),
            fmin, fmax, fmed,
            key=f"slider_{feat}",
        )

pred, proba = predict_one(model, scaler, features, inputvals)

pr1, pr2 = st.columns([1, 2])
with pr1:
    st.markdown(
        f'<div class="pred-box">'
        f'<div class="pred-label">Prediction</div>'
        f'<div class="pred-value">{pred}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

with pr2:
    if proba:
        probadf = pd.DataFrame({"Class": list(proba.keys()), "Confidence": list(proba.values())})
        pbfig = px.bar(
            probadf, x="Confidence", y="Class", orientation="h",
            color="Class", color_discrete_map=colors,
            text=probadf["Confidence"].map(lambda v: f"{v:.0%}"),
        )
        pbfig.update_layout(
            showlegend=False,
            plot_bgcolor="#F8F9FF",
            paper_bgcolor="rgba(0,0,0,0)",
            font_family="Inter",
            height=200,
            margin=dict(t=10, b=10, l=10, r=10),
            xaxis_title="", yaxis_title="",
        )
        pbfig.update_traces(textposition="outside")
        st.plotly_chart(pbfig, use_container_width=True)

st.markdown(
    '<div class="footer">Project 2 · Data Classification Using AI · Decode Labs 2026</div>',
    unsafe_allow_html=True,
)
