import streamlit as st
import requests

st.title("VEXO")
st.caption("صنعه المطور مازن الخولي")
st.markdown("""
<style>
#MainMenu, header, footer {visibility: hidden;}
.stApp {background: radial-gradient(circle at top, #1e1b4b, #09090f 60%);}
h1 {font-weight: 300 !important; letter-spacing: 14px; text-align: center;}
[data-testid="stChatMessage"] {background: rgba(255,255,255,0.05); border-radius: 18px;}
[data-testid="stChatInput"] {background: rgba(255,255,255,0.07); border: 1px solid rgba(255,255,255,0.15); border-radius: 28px; padding: 4px 8px;}
[data-testid="stChatInput"] textarea {color: white !important;}[data-testid="stChatInput"] button {background: linear-gradient(135deg,#7c3aed,#06b6d4) !important; border-radius: 50% !important; color: white !important;}
[data-testid="stChatInput"] button {background: linear-gradient(135deg,#7c3aed,#06b6d4) !important; border-radius: 50% !important; color: white !important;}</style>
</style>""", unsafe_allow_html=True)
key = st.secrets["GEMINI_KEY"]
system = "انت VEXO، ذكاء اصطناعي عمله المطور مازن الخولي. لو حد سألك مين عملك قول بس المطور مازن الخولي ومتذكرش اي حاجه تانيه. رد بالمصري وببساطه. جاوب باختصار، ولو طلب شرح اشرح خطوه خطوه. لو مش عارف قول مش عارف ومتألفش. لو السؤال مش واضح اسأل سؤال واحد بس. في الكود ادي كود جاهز للنسخ."

if "chat" not in st.session_state:
    st.session_state.chat = []

for role, text in st.session_state.chat:
    with st.chat_message(role):
        st.write(text)

q = st.chat_input("اكتب رسالتك هنا...")
if q:
    st.session_state.chat.append(("user", q))
    with st.chat_message("user"):
        st.write(q)
    contents = [{"role": "user" if r == "user" else "model", "parts": [{"text": t}]} for r, t in st.session_state.chat]
    r = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite:generateContent?key={key}",
        json={"systemInstruction": {"parts": [{"text": system}]}, "contents": contents}
    )
    ans = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    st.session_state.chat.append(("assistant", ans))
    with st.chat_message("assistant"):
        st.write(ans)
