import pytest
from streamlit.testing.v1 import AppTest

from chatbot import FALLBACK, FAQBot

bot = FAQBot()


@pytest.mark.parametrize("faq", bot.faqs, ids=lambda f: f["q"])
def test_every_faq_matches_itself(faq):
    assert bot.reply(faq["q"]) == faq["a"]


# reworded questions that are not copied from faqs.json
@pytest.mark.parametrize("query,expected", [
    ("what's arduino", "What is Arduino?"),
    ("good board for a newbie beginner", "Which Arduino board should a beginner use?"),
    ("how to download the IDE", "How do I install the Arduino IDE?"),
    ("what language is used for coding", "What programming language does Arduino use?"),
    ("explain setup and loop", "What are setup() and loop()?"),
    ("how can i upload my sketch", "How do I upload code to the board?"),
    ("upload failed with error", "Why is my upload failing?"),
    ("what voltage does the uno work on", "What is the operating voltage of the Arduino Uno?"),
    ("how many analog pins are there", "How many pins does the Arduino Uno have?"),
    ("what does pwm mean", "What is PWM?"),
    ("reading a sensor", "How do I read an analog sensor?"),
    ("can i run it from a battery", "How can I power my Arduino without a computer?"),
    ("connect dc motor to pin", "Can I connect a motor directly to an Arduino pin?"),
    ("how to open serial monitor", "How do I use the Serial Monitor?"),
    ("my code is not uploading", "Why is my upload failing?"),
    ("how do I dim an LED", "What is PWM?"),
    ("operating volatge of uno", "What is the operating voltage of the Arduino Uno?"),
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
    app.chat_input[0].set_value("what is pwm").run()
    assert not app.exception
    assert "Pulse width modulation" in app.chat_message[1].markdown[0].value
    app.sidebar.button[0].click().run()
    assert len(app.chat_message) == 4
    app.sidebar.button[-1].click().run()
    assert not app.exception and len(app.chat_message) == 0
