"""FAQ matching: NLTK preprocessing + TF-IDF + cosine similarity."""
import json
import re
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FALLBACK = ("Sorry, I don't have an answer for that. "
            "Try asking about the branches of physics or their daily-life uses.")
GREETINGS = {"hi", "hello", "hey", "salam", "assalam o alaikum"}
# "physics" appears in almost every question, so it carries no meaning here
STOP = set("a an the is are am was be do does did i my me we you your it its of to in on "
           "for and or with can could should would will how what which why where when "
           "tell about please there this that have has use using physics s whats".split())
_stem = PorterStemmer().stem


def preprocess(text):
    """Lowercase, tokenize, drop punctuation and stop words, then stem."""
    tokens = wordpunct_tokenize(text.lower())
    return " ".join(_stem(t) for t in tokens if re.fullmatch(r"[a-z0-9]+", t) and t not in STOP)


class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.json"), threshold=0.30):
        self.faqs = json.loads(Path(path).read_text(encoding="utf-8"))
        self.threshold = threshold
        pairs = [(i, q) for i, f in enumerate(self.faqs) for q in [f["q"], *f.get("alt", [])]]
        self.ids = [i for i, _ in pairs]
        docs = [preprocess(q) for _, q in pairs]
        # words capture meaning; character n-grams tolerate small typos
        self.words = TfidfVectorizer(ngram_range=(1, 2))
        self.chars = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 4))
        self.word_m = self.words.fit_transform(docs)
        self.char_m = self.chars.fit_transform(docs)

    def match(self, question):
        """Return (faq_or_None, score between 0 and 1)."""
        clean = preprocess(question)
        if not clean:
            # "What is physics?" is made only of stop words
            if "physics" in question.lower():
                return self.faqs[0], 1.0
            return None, 0.0
        scores = (0.65 * cosine_similarity(self.words.transform([clean]), self.word_m)[0]
                  + 0.35 * cosine_similarity(self.chars.transform([clean]), self.char_m)[0])
        best = int(scores.argmax())
        score = float(scores[best])
        return (self.faqs[self.ids[best]] if score >= self.threshold else None), score

    def reply(self, question):
        if question.lower().strip(" !.?") in GREETINGS:
            return "Hello! Ask me a question about physics."
        faq, _ = self.match(question)
        return faq["a"] if faq else FALLBACK
