# Physics FAQ Chatbot (CodeAlpha AI Internship, Task 2)

A chatbot that answers questions on the branches of physics and their daily-life uses by finding the most similar FAQ.

## How it works
1. **FAQs**: 14 entries, answers and alternate phrasings in `faqs.json`.
2. **Preprocessing (NLTK)**: lowercase, tokenize, remove punctuation and stop words, stem.
3. **Matching**: TF-IDF (words and character n-grams) with cosine similarity.
4. **Fallback**: scores below 0.30 get a "don't know" reply.
5. **UI**: Streamlit chat with a clickable question list.

## Run
Requires Python 3.10 or newer (tested on 3.12).

    pip install -r requirements.txt
    streamlit run app.py

## Test

    python -m pytest -q

## Limitations
It matches words, not meaning. An unrelated question sharing a key word
(for example "upload a video to YouTube") can get a physics answer.
To add FAQs, edit `faqs.json` and restart the app.
