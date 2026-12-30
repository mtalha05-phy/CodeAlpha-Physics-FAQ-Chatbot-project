
# Physics FAQ Chatbot
### CodeAlpha Artificial Intelligence Internship – Task 2

An NLP-powered chatbot that answers frequently asked questions about different branches of Physics and their applications in everyday life. It identifies the most relevant FAQ by calculating text similarity between the user's question and predefined questions.

## 🚀 Live Demo

**Try the chatbot here:**

[Launch Physics FAQ Chatbot](https://codealpha-physics-faq-chatbot-project.streamlit.app/)

## ✨ Features

- Interactive Streamlit chatbot interface.
- Physics FAQs covering different branches of Physics.
- Natural Language Processing using NLTK.
- TF-IDF vectorization with word and character n-grams.
- Cosine similarity for matching user questions.
- Fallback response for questions with low similarity scores.
- Clickable suggested questions for easy interaction.

## ⚙️ How It Works

1. **FAQ Dataset:** Contains 14 predefined FAQs, answers, and alternative question phrasings stored in `faqs.json`.
2. **Text Preprocessing:** Uses NLTK for lowercase conversion, tokenization, punctuation and stop-word removal, and stemming.
3. **Text Vectorization:** Converts questions into numerical representations using TF-IDF with word and character n-grams.
4. **Similarity Matching:** Uses cosine similarity to identify the most relevant FAQ.
5. **Fallback Mechanism:** Returns an appropriate response when the similarity score is below 0.30.
6. **User Interface:** Displays responses through an interactive Streamlit chat interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NLTK | Natural Language Processing |
| Scikit-learn | TF-IDF and cosine similarity |
| Streamlit | Interactive web interface |
| JSON | FAQ dataset storage |
| Pytest | Automated testing |

## 💻 Installation and Setup

### Requirements

- Python 3.10 or newer
- pip package manager
- Git (optional)

### 1. Clone the repository

```bash
git clone https://github.com/mtalha05-phy/CodeAlpha-Physics-FAQ-Chatbot-project.git
cd CodeAlpha-Physics-FAQ-Chatbot-project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open locally at:

`http://localhost:8501`

## 🧪 Testing

Run the automated tests using:

```bash
python -m pytest -q
```

## 📁 Project Structure

```text
CodeAlpha-Physics-FAQ-Chatbot-project/
│
├── app.py
├── chatbot.py
├── faqs.json
├── requirements.txt
├── test_chatbot.py
├── README.md
└── .gitignore
```

## ⚠️ Limitations

- The chatbot uses text similarity rather than deep semantic understanding.
- Questions sharing keywords may occasionally produce irrelevant answers.
- Responses are limited to the predefined FAQ dataset.
- To expand its knowledge, add new questions, alternative phrasings, and answers to `faqs.json`, then restart the application.

## 🎯 Internship Information

**Organization:** CodeAlpha  
**Domain:** Artificial Intelligence  
**Project:** Task 2 – Chatbot for FAQs  
**Project Type:** Virtual Internship Project

## 👨‍💻 Author

**Muhammad Talha**

Physics Graduate | Electronics | Artificial Intelligence | Machine Learning

---

⭐ If you find this project useful, consider giving the repository a star!
