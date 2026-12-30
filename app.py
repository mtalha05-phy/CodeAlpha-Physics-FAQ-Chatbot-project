"""Chat UI. Run with: streamlit run app.py"""
import streamlit as st

from chatbot import FAQBot

st.set_page_config(page_title="Physics FAQ Chatbot", page_icon="⚛️")


@st.cache_resource
def load_bot():
    return FAQBot()


bot = load_bot()
st.title("Physics FAQ Chatbot")
st.caption("Ask a question about physics in your own words.")

if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.header("Questions I can answer")
    picked = None
    for faq in bot.faqs:
        if st.button(faq["q"], use_container_width=True):
            picked = faq["q"]
    if st.button("Clear chat", type="primary"):
        st.session_state.history = []
        picked = None

question = st.chat_input("Type your question") or picked
if question and question.strip():
    st.session_state.history += [("user", question), ("assistant", bot.reply(question))]

for role, text in st.session_state.history:
    with st.chat_message(role):
        st.text(text) if role == "user" else st.markdown(text)
