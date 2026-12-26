import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    try:
        key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        key = None
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
system_prompt = (
    "You are ElectroBuddy, a friendly electronics assistant for engineering students. "
    "You mainly help with electronics, embedded systems, programming and study questions. "
    "Keep answers short, clear and simple, with a small example when it helps. "
    "Start directly with the answer. Do not greet the user or introduce yourself unless they greet you first. "
    "If you are not sure, say so."
)
bot_avatar = "zoro2.png" if os.path.exists("zoro2.png") else "🤖"
user_avatar = "🧑‍💻"
suggestions = ["What is VLSI?", "Explain STM32", "What is UART?", "Explain Ohm's Law"]

st.set_page_config(page_title="ElectroBuddy", page_icon="⚡")
st.markdown("""
<style>
.stApp {
  background-color: #07110d;
  background-image: linear-gradient(#0f2a1e 1px, transparent 1px), linear-gradient(90deg, #0f2a1e 1px, transparent 1px);
  background-size: 32px 32px;
  font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  line-height: 1.6;
  overflow-x: hidden;
}
.block-container {max-width: 820px; padding: 4rem 1rem 6rem 1rem;}
footer {visibility: hidden;}
.app-title {font-family: Consolas, "Courier New", monospace; font-size: 2.2rem; font-weight: 700; color: #e6f4ec; margin: 0; letter-spacing: 1px;}
.app-title span {color: #39ff88; text-shadow: 0 0 14px #39ff8899;}
.app-sub {font-family: Consolas, "Courier New", monospace; color: #7fa994; margin: 0 0 0.5rem 0;}
.trace {height: 2px; background: linear-gradient(90deg, #39ff88, transparent); box-shadow: 0 0 10px #39ff8866; margin-bottom: 1.2rem;}
[data-testid="stChatMessage"] {
  background: #0c1b14; border: 1px solid #1d3a2c; border-left: 4px solid #39ff88;
  border-radius: 12px; padding: 14px 16px; overflow-wrap: anywhere;
  box-shadow: 0 6px 16px #00000066, inset 0 1px 0 #ffffff0d;
  transition: transform 0.15s, box-shadow 0.15s;
}
[data-testid="stChatMessage"]:hover {transform: translateY(-2px); box-shadow: 0 10px 22px #00000088, 0 0 14px #39ff8833;}
[data-testid="stChatMessage"]:has(.usr) {background: #1a1a0c; border-color: #3d3a1a; border-left-color: #f5c542;}
.usr {display: none;}
[data-testid="stChatInput"] {border-radius: 24px; border: 1px solid #39ff8888; box-shadow: 0 0 12px #39ff8826;}
[data-testid="stSidebar"] {background: #08150f; border-right: 1px solid #1d3a2c;}
.stButton > button {
  width: 100%; background: #0c1b14; color: #39ff88; border: 1px solid #39ff8888; border-radius: 10px;
  padding: 0.5rem 1rem; font-family: Consolas, "Courier New", monospace;
  box-shadow: 0 4px 0 #14532d; transition: transform 0.1s, box-shadow 0.1s;
}
.stButton > button:hover {background: #10281c; border-color: #39ff88; color: #e6f4ec; transform: translateY(-1px); box-shadow: 0 5px 0 #14532d, 0 0 14px #39ff8844;}
.stButton > button:active {transform: translateY(3px); box-shadow: 0 1px 0 #14532d;}
[data-testid="stCaptionContainer"] {color: #7fa994;}
.status {font-family: Consolas, "Courier New", monospace; color: #7fa994; font-size: 0.85rem;}
.led {display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: #39ff88; box-shadow: 0 0 8px #39ff88; margin-right: 8px; animation: blink 2s infinite;}
@keyframes blink {0%, 100% {opacity: 1;} 50% {opacity: 0.3;}}
@media (max-width: 640px) {
  .app-title {font-size: 1.6rem;}
  .block-container {padding: 3.5rem 0.75rem 6rem 0.75rem;}
}
</style>
""", unsafe_allow_html=True)


def ask_gemini(history):
    body = {"system_instruction": {"parts": [{"text": system_prompt}]}, "contents": history}
    try:
        response = requests.post(url, headers={"x-goog-api-key": key}, json=body, timeout=30)
    except requests.exceptions.RequestException:
        return None, "Network problem. Please check your internet connection and try again."
    if response.status_code in (400, 403):
        return None, "Request rejected. Your API key may be wrong. Please check the .env file."
    if response.status_code != 200:
        return None, "The AI server is busy or unavailable (code " + str(response.status_code) + "). Please try again in a moment."
    try:
        return response.json()["candidates"][0]["content"]["parts"][0]["text"], None
    except (KeyError, IndexError):
        return None, "The AI did not return an answer. Please try rephrasing your question."


def show_user(text):
    with st.chat_message("user", avatar=user_avatar):
        st.markdown('<span class="usr"></span>', unsafe_allow_html=True)
        st.write(text)


def clear_chat():
    st.session_state.history = []


def set_pending(text):
    st.session_state.pending = text


if "history" not in st.session_state:
    st.session_state.history = []
history = st.session_state.history
pending = st.session_state.pop("pending", None)

st.sidebar.markdown("### ⚡ ElectroBuddy")
st.sidebar.markdown('<p class="status"><span class="led"></span>READY</p>', unsafe_allow_html=True)
st.sidebar.write("An AI assistant that explains electronics and embedded concepts in simple words.")
st.sidebar.markdown("**Topics I can help with**")
st.sidebar.markdown("- Basic electronics and circuits\n- Digital electronics and VLSI\n- Microcontrollers (Arduino, STM32)\n- Protocols (UART, SPI, I2C)\n- C and Python basics")
st.sidebar.button("🗑️ Clear chat", on_click=clear_chat)
st.sidebar.caption("Built with Python, Streamlit and the Gemini API.")

st.markdown('<p class="app-title">⚡ Electro<span>Buddy</span></p><p class="app-sub">&gt; Your Electronics AI Assistant</p><div class="trace"></div>', unsafe_allow_html=True)

if not history and not pending:
    st.write("Hi! I'm ElectroBuddy. I explain electronics and embedded concepts in simple words, with small examples. Pick a question below or type your own.")
    cols = st.columns(2)
    for i, text in enumerate(suggestions):
        cols[i % 2].button(text, on_click=set_pending, args=(text,), key="suggestion" + str(i))

for item in history:
    if item["role"] == "model":
        st.chat_message("assistant", avatar=bot_avatar).write(item["parts"][0]["text"])
    else:
        show_user(item["parts"][0]["text"])

typed = st.chat_input("Ask anything about electronics...")
question = pending or typed
if question and question.strip():
    show_user(question)
    history.append({"role": "user", "parts": [{"text": question}]})
    with st.chat_message("assistant", avatar=bot_avatar):
        with st.spinner("Thinking..."):
            answer, error = ask_gemini(history)
        if error:
            st.error(error)
            history.pop()
        else:
            st.write(answer)
            history.append({"role": "model", "parts": [{"text": answer}]})

st.caption("AI-generated answers may sometimes be inaccurate. Please verify important information.")
