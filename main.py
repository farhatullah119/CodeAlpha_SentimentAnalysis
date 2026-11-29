"""CodeAlpha Task: Sentiment Analysis.

Pipeline
  1. Load text data (Amazon reviews / social media / news) from CSV
  2. Clean text
  3. Lexicon-based sentiment + emotion detection
  4. Machine-learning classifier (TF-IDF + Logistic Regression) if labels exist
  5. Trend / pattern analysis + charts + plain-language insights

Usage:  python main.py [--data data/sample_reviews.csv] [--out outputs]
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from src.preprocess import clean_text
from src.lexicon_sentiment import lexicon_score, lexicon_label, dominant_emotion, detect_emotions

COLORS = {"positive": "#2a9d8f", "neutral": "#8d99ae", "negative": "#e76f51"}
ORDER = ["positive", "neutral", "negative"]


def load(path):
    df = pd.read_csv(path)
    assert "text" in df.columns, "CSV needs a 'text' column"
    if "source" not in df.columns: df["source"] = "unknown"
    df["date"] = pd.to_datetime(df["date"]) if "date" in df.columns else pd.NaT
    df = df.dropna(subset=["text"]).drop_duplicates(subset=["text", "source", "date"]).reset_index(drop=True)
    df["clean"] = df["text"].map(clean_text)
    return df


def run_lexicon(df):
    df["lex_score"] = df["text"].map(lexicon_score)
    df["lex_label"] = df["text"].map(lexicon_label)
    df["emotion"] = df["text"].map(dominant_emotion)
    return df


def run_ml(df, out):
    if "label" not in df.columns:
        print("No 'label' column - skipping ML model."); return None
    X_tr, X_te, y_tr, y_te = train_test_split(df["clean"], df["label"], test_size=0.25,
                                              random_state=42, stratify=df["label"])
    model = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
                      ("clf", LogisticRegression(max_iter=1000, class_weight="balanced"))])
    model.fit(X_tr, y_tr)
    pred = model.predict(X_te)
    print("\n=== ML model (TF-IDF + Logistic Regression) ===")
    print(classification_report(y_te, pred, digits=3))
    cm = confusion_matrix(y_te, pred, labels=ORDER)
    plt.figure(figsize=(5, 4))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=ORDER, yticklabels=ORDER)
    plt.xlabel("Predicted"); plt.ylabel("Actual"); plt.title("Confusion matrix (ML model)")
    plt.tight_layout(); plt.savefig(out / "confusion_matrix.png", dpi=150); plt.close()
    # most influential words
    vec, clf = model.named_steps["tfidf"], model.named_steps["clf"]
    names = vec.get_feature_names_out()
    rows = []
    for i, cls in enumerate(clf.classes_):
        top = clf.coef_[i].argsort()[-8:][::-1]
        rows.append({"class": cls, "top_words": ", ".join(names[top])})
    pd.DataFrame(rows).to_csv(out / "top_words_per_class.csv", index=False)
    df["ml_label"] = model.predict(df["clean"])
    return accuracy_score(y_te, pred)


def charts(df, out):
    sns.set_theme(style="whitegrid")
    # overall + by source
    ct = pd.crosstab(df["source"], df["lex_label"], normalize="index").reindex(columns=ORDER, fill_value=0) * 100
    ct.plot(kind="bar", stacked=True, color=[COLORS[c] for c in ORDER], figsize=(7, 4.5))
    plt.ylabel("% of texts"); plt.title("Sentiment by source (lexicon method)"); plt.xticks(rotation=0)
    plt.legend(title="", loc="upper right"); plt.tight_layout(); plt.savefig(out / "sentiment_by_source.png", dpi=150); plt.close()
    # emotions
    emo = df[df["emotion"] != "none"]["emotion"].value_counts()
    emo.plot(kind="barh", color="#457b9d", figsize=(6, 4)); plt.gca().invert_yaxis()
    plt.title("Dominant emotions detected"); plt.xlabel("Texts"); plt.tight_layout()
    plt.savefig(out / "emotions.png", dpi=150); plt.close()
    # trend
    if df["date"].notna().any():
        m = df.set_index("date").groupby(pd.Grouper(freq="MS"))["lex_score"].mean()
        plt.figure(figsize=(8, 4)); plt.plot(m.index, m.values, marker="o", color="#264653")
        plt.axhline(0, color="grey", lw=0.8, ls="--")
        plt.title("Average sentiment score by month"); plt.ylabel("Mean score (-1 to +1)")
        plt.tight_layout(); plt.savefig(out / "sentiment_trend.png", dpi=150); plt.close()


def insights(df, out, acc):
    lines = ["# Insights\n"]
    share = df["lex_label"].value_counts(normalize=True).mul(100).round(1)
    lines.append(f"- Overall sentiment (lexicon): " + ", ".join(f"{k} {share.get(k, 0)}%" for k in ORDER))
    by_src = df.groupby("source")["lex_score"].mean().sort_values()
    lines.append(f"- Most negative source: **{by_src.index[0]}** (avg {by_src.iloc[0]:+.2f}); most positive: **{by_src.index[-1]}** (avg {by_src.iloc[-1]:+.2f})")
    if df["date"].notna().any():
        m = df.set_index("date").groupby(pd.Grouper(freq="MS"))["lex_score"].mean().dropna()
        d = m.iloc[-1] - m.iloc[0]
        lines.append(f"- Trend: average sentiment moved {m.iloc[0]:+.2f} -> {m.iloc[-1]:+.2f} ({'improving' if d > 0 else 'worsening'}) from {m.index[0]:%b %Y} to {m.index[-1]:%b %Y}")
    emo = df[df["emotion"] != "none"]["emotion"].value_counts()
    if len(emo): lines.append(f"- Most common emotion: **{emo.index[0]}** ({emo.iloc[0]} texts)")
    if "label" in df.columns:
        agree = (df["lex_label"] == df["label"]).mean() * 100
        lines.append(f"- Lexicon method agrees with ground-truth labels on {agree:.1f}% of texts")
    if acc is not None: lines.append(f"- ML model test accuracy: {acc*100:.1f}%")
    lines += ["\n## How to use this\n",
              "- **Marketing:** amplify the phrases customers praise (see `top_words_per_class.csv`); respond fast to the negative cluster.",
              "- **Product development:** negative reviews mentioning the same defects (broken, battery, slow) are your fix list.",
              "- **Social insights:** track the monthly trend to see whether campaigns or events move public opinion."]
    (out / "insights.md").write_text("\n".join(lines))
    print("\n" + "\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/sample_reviews.csv")
    ap.add_argument("--out", default="outputs")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(exist_ok=True)
    df = run_lexicon(load(a.data))
    acc = run_ml(df, out)
    charts(df, out)
    df.drop(columns=["clean"]).to_csv(out / "results.csv", index=False)
    insights(df, out, acc)
    print(f"\nSaved results and charts to {out}/")


if __name__ == "__main__":
    main()
