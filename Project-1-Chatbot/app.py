import time
import streamlit as st
from chatbot import chatbotrules

st.set_page_config(
    page_title="AI Chatbot — Project 1",
    page_icon="🤖",
    layout="centered",
)

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

EXIT_COMMANDS=['exit', 'bye', 'goodbye']

QUICK_REPLIES=[
    "hello", "how are you", "what is your name",
    "what can you do", "who made you", "are you human", "help",
]

# session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "bot", "text": "Hi there! I'm a rule-based chatbot. Type a message or pick a quick reply below.", "time": "now"}
    ]
if "ended" not in st.session_state:
    st.session_state.ended = False
# header
st.markdown(
    "<div class='chat-header'>"
    "<h1>🤖 Rule-Based AI Chatbot</h1>"
    "<p><span class='status-dot'></span>Online · Project 1 — DecodeLabs Industrial Training Kit</p>"
    "</div>",
    unsafe_allow_html=True,
)

# sidebar
with st.sidebar:
    st.markdown("### 🤖 Chatbot Info")
    st.markdown(
        "This chatbot uses **exact-match dictionary lookup** "
        "(`dict.get()`) — no ML, no LLM, pure deterministic logic."
    )
    st.markdown("---")
    st.markdown(f"**Messages so far:** {len(st.session_state.messages)}")
    st.markdown("**Intents in knowledge base:** 15")
    st.markdown("---")
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {"role": "bot", "text": "Chat cleared! How can I help you?", "time": "now"}
        ]
        st.session_state.ended = False
        st.rerun()

# render messages
def render_messages():
    for msg in st.session_state.messages:
        role=msg["role"]
        text=msg["text"]
        ts=msg.get("time", "")
        avatar= "🤖" if role == "bot" else "Y"
        bubble_class="bot" if role == "bot" else "user"
        row_class="user" if role == "user" else ""

        st.markdown(
            f"<div class='msg-row {row_class}'>"
            f"<div class='avatar {bubble_class}'>{avatar}</div>"
            f"<div>"
            f"<div class='bubble {bubble_class}'>{text}</div>"
            f"<div class='timestamp'>{ts}</div>"
            f"</div>"
            f"</div>",
            unsafe_allow_html=True,
        )

render_messages()

def handle_input(user_text):
    if not user_text or st.session_state.ended:
        return

    now=time.strftime("%H:%M")
    clean=user_text.strip().lower()

    st.session_state.messages.append({"role": "user", "text": user_text, "time": now})

    if clean in EXIT_COMMANDS:
        st.session_state.messages.append({
            "role": "bot",
            "text": "Goodbye! Have a great day. 👋",
            "time": now,
        })
        st.session_state.ended = True
    else:
        reply = chatbotrules(clean)
        st.session_state.messages.append({"role": "bot", "text": reply, "time": now})

    st.rerun()

# ended state
if st.session_state.ended:
    st.markdown(
        "<div style='text-align:center; color:#AAAAAA; font-size:0.85rem; "
        "padding: 1rem 0;'>Session ended. Clear the chat to start again.</div>",
        unsafe_allow_html=True,
    )
else:
    # quick replies
    st.markdown("<div class='quick-label'>Quick replies</div>", unsafe_allow_html=True)
    cols = st.columns(len(QUICK_REPLIES))
    for i, qr in enumerate(QUICK_REPLIES):
        with cols[i]:
            if st.button(qr, key=f"qr_{qr}"):
                handle_input(qr)

    st.markdown("<br>", unsafe_allow_html=True)

    # text input
    with st.form(key="chat_form", clear_on_submit=True):
        col_input, col_btn = st.columns([5, 1])
        with col_input:
            user_input = st.text_input(
                "message",
                placeholder="Type a message...",
                label_visibility="collapsed",
            )
        with col_btn:
            submitted=st.form_submit_button("Send")

        if submitted and user_input:
            handle_input(user_input)
