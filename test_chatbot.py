import pytest
from streamlit.testing.v1 import AppTest

from chatbot import FALLBACK, FAQBot

bot = FAQBot()


@pytest.mark.parametrize("faq", bot.faqs, ids=lambda f: f["q"])
def test_every_faq_matches_itself(faq):
    assert bot.reply(faq["q"]) == faq["a"]


# reworded questions that are not copied from faqs.json
@pytest.mark.parametrize("query,expected", [
    ("what's physics", 'What is physics?'),
    ('types of physics', 'What are the types (branches) of physics?'),
    ('how many branches does physics have', 'What are the types (branches) of physics?'),
    ('physics in our daily life', 'How is physics used in daily life?'),
    ('classical and modern physics difference', 'What is the difference between classical and modern physics?'),
    ('explain mechanics', 'What is mechanics and where is it used?'),
    ('uses of thermodynamics', 'What is thermodynamics and where is it used?'),
    ('applications of electromagnetism', 'What is electromagnetism and where is it used?'),
    ('where is optics used', 'What is optics and where is it used?'),
    ('what is sound study called acoustics', 'What is acoustics and where is it used?'),
    ('uses of quantum mechanics', 'What is quantum mechanics and where is it used?'),
    ('tell me about relativity', 'What is relativity and where is it used?'),
    ('nuclear physics applications', 'What is nuclear physics and where is it used?'),
    ('what are semiconductors', 'What is solid-state physics and where is it used?'),
    ('what is astrophysics', 'What is astrophysics and where is it used?'),
    ('uses of optcs', 'What is optics and where is it used?'),
])
def test_reworded_questions(query, expected):
    faq, score = bot.match(query)
    assert faq and faq["q"] == expected, f"{faq and faq['q']} ({score:.2f})"


@pytest.mark.parametrize("query", [
    "what is the capital of France", "who won the cricket match", "how to cook biryani",
    "tell me a joke", "weather today", "asdfgh", "", "???",
])
def test_unrelated_questions_get_fallback(query):
    assert bot.reply(query) == FALLBACK


def test_greeting():
    assert bot.reply("Hello!").startswith("Hello")


def test_ui_chat_sidebar_and_clear():
    app = AppTest.from_file("app.py", default_timeout=30).run()
    app.chat_input[0].set_value("what is optics").run()
    assert not app.exception
    assert "Optics studies light" in app.chat_message[1].markdown[0].value
    app.sidebar.button[0].click().run()
    assert len(app.chat_message) == 4
    app.sidebar.button[-1].click().run()
    assert not app.exception and len(app.chat_message) == 0
