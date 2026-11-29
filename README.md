<h1 align="center">🧠 CodeAlpha Sentiment Analysis</h1>
<p align="center">
  Detect <b>sentiment</b> and <b>emotions</b> in Amazon reviews, social media posts and news headlines —<br>
  then turn the patterns into marketing, product and social insights.
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/NLP-Lexicon%20%2B%20TF--IDF-2a9d8f" alt="NLP">
  <img src="https://img.shields.io/badge/CodeAlpha-Internship-e76f51" alt="CodeAlpha">
</p>
<p align="center">
  <b>Author:</b> <a href="https://github.com/farhatullah119">farhatullah119</a> &nbsp;·&nbsp; <b>Program:</b> CodeAlpha Data Analysis / AI Internship
</p>

<p align="center">
  <a href="#-features">Features</a> ·
  <a href="#-results">Results</a> ·
  <a href="#-quick-start">Quick start</a> ·
  <a href="#-how-it-works">How it works</a> ·
  <a href="#-author">Author</a>
</p>

---

## ✨ Features
| | Feature | How |
|---|---|---|
| 1 | **Sentiment classification** (positive / negative / neutral) | Lexicon scoring with negation + intensifier handling, and a TF-IDF + Logistic Regression model |
| 2 | **Emotion detection** | Joy, trust, anger, sadness, fear, disgust, surprise via an emotion lexicon |
| 3 | **Multi-source analysis** | Amazon-style reviews, social media posts, news headlines |
| 4 | **Public-opinion trends** | Sentiment by source, monthly trend, top words per class |
| 5 | **Actionable insights** | Auto-generated `outputs/insights.md` for marketing, product and social research |

## 📊 Results
<p align="center">
  <img src="outputs/sentiment_by_source.png" width="48%" alt="Sentiment by source">
  <img src="outputs/sentiment_trend.png" width="48%" alt="Sentiment trend">
</p>
<p align="center">
  <img src="outputs/emotions.png" width="48%" alt="Emotions">
  <img src="outputs/confusion_matrix.png" width="40%" alt="Confusion matrix">
</p>

Sample findings (see [`outputs/insights.md`](outputs/insights.md)): overall sentiment 44% positive / 31% neutral / 25% negative, with average sentiment improving over the year and *joy* as the most common emotion.

## 🚀 Quick start
```bash
git clone https://github.com/farhatullah119/CodeAlpha_SentimentAnalysis.git
cd CodeAlpha_SentimentAnalysis
pip install -r requirements.txt
python main.py                      # run on the sample data
python main.py --data my_data.csv   # run on your own data
```
Your CSV needs a `text` column. `source`, `date` and `label` are optional (`label` enables the ML model).

## 🗂 Project structure
```
├── main.py                    # pipeline entry point
├── requirements.txt
├── src/
│   ├── preprocess.py          # text cleaning
│   ├── lexicons.py            # sentiment + emotion word lists
│   ├── lexicon_sentiment.py   # scoring, negation, emotions
│   └── generate_sample_data.py
├── data/sample_reviews.csv    # synthetic demo data
└── outputs/                   # charts, results.csv, insights.md
```

## 🔬 How it works
1. **Clean** text (lowercase, strip URLs/mentions, normalise contractions).
2. **Score** each text: sum of word polarities, flipped by nearby negators ("not good") and scaled by intensifiers ("very good").
3. **Detect emotions** by matching words against emotion lexicons.
4. **Train** TF-IDF (1–2-grams) + Logistic Regression when labels exist, and report precision/recall/F1.
5. **Aggregate** by source and month, chart it, and write the insights file.

## ⚠️ Note on the data
`data/sample_reviews.csv` is **synthetic** (900 template-generated texts) so the project runs offline. Because the texts are templated, the ML model reaches ~100%, which is **not** a realistic accuracy. On real data (Amazon product reviews, Sentiment140 tweets, scraped headlines) expect roughly 80–90%. Use `--data` to try real datasets.

## 💡 Use cases
- **Marketing:** amplify what customers praise; react fast to negative clusters.
- **Product development:** repeated complaints (broken, battery, slow) become the fix list.
- **Social insights:** watch the trend line to see how events or campaigns move opinion.

## 🛠 Tech stack
`Python` · `pandas` · `scikit-learn` · `matplotlib` · `seaborn` · custom NLP lexicons

## 👤 Author
**farhatullah119** — [github.com/farhatullah119](https://github.com/farhatullah119)

Built as part of the **CodeAlpha** internship (Task: Sentiment Analysis). If you find this useful, a ⭐ on the repo is appreciated!
