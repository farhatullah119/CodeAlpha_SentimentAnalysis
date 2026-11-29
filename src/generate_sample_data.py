"""Generate a SYNTHETIC multi-source dataset (Amazon reviews, social posts, news headlines).

It exists only so the project runs end-to-end with no downloads. To use real data
(e.g. Amazon reviews CSV, tweets, scraped headlines) just drop a CSV with columns
`text, source, date` (and optionally `label`) into data/ and pass --data to main.py.
"""
import random
from pathlib import Path
import pandas as pd

random.seed(42)

PRODUCTS = ["headphones","phone case","laptop","blender","backpack","smartwatch","keyboard","vacuum","camera","water bottle"]
TOPICS = ["the new update","the airline","the election debate","the electric car launch","the streaming service","the city transit","the new phone","the delivery app"]
SECTORS = ["Tech","Energy","Retail","Healthcare","Banking","Auto"]

AMAZON = {
 "positive": ["Absolutely love these {p}! Great quality and very comfortable.","The {p} is excellent, works perfectly and arrived fast. Highly recommend!",
              "Best {p} I have ever bought. Totally worth the price.","Amazing {p}, smooth and reliable. I am so happy with this purchase.",
              "Really impressive {p}. Easy to use and the build feels solid.","Fantastic value, the {p} exceeded my expectations. Five stars!"],
 "negative": ["Terrible {p}. Broke after two days, total waste of money.","The {p} is awful and the battery died quickly. Very disappointed.",
              "Worst {p} ever. Cheap materials and it stopped working. I want a refund.","Do not buy this {p}, it is defective and support was rude.",
              "Really bad quality, the {p} arrived damaged and slow to respond. Not recommended.","Horrible experience, the {p} is useless and overpriced."],
 "neutral":  ["The {p} arrived on Tuesday in a standard box.","It is a {p}. It does what the description says.",
              "Bought the {p} for my brother, I have not tried it yet.","The {p} is black and about the size I expected.",
              "Package contained the {p} and a short manual."],
}
SOCIAL = {
 "positive": ["Just tried {t} and I'm thrilled, wow what a great experience!","Honestly loving {t} right now, awesome work by the team :)",
              "{t} was fantastic today, so happy and impressed!","Big win for {t}, really pleased with how it turned out!"],
 "negative": ["Really angry about {t}. Absolutely unacceptable and annoying.","{t} is a disaster, so disappointed and sad about this.",
              "Worst experience with {t}, I hate how it keeps crashing and failing.","Scary news about {t}, I fear this is going to get much worse."],
 "neutral":  ["Anyone else following {t} today?","Reading about {t} this afternoon.","{t} is trending in my feed right now.","Watching a thread about {t}."],
}
NEWS = {
 "positive": ["{s} sector posts record growth as profits surge and investors celebrate.","{s} firm announces breakthrough, boosting hope for strong recovery.",
              "Strong gains in {s} as new deal brings major benefits to customers.","{s} leaders praised for successful launch and improved outlook."],
 "negative": ["{s} stocks drop amid crisis fears and warnings of recession.","{s} company hit by scandal, layoffs and growing losses.",
              "Regulator warns of fraud as {s} firm faces collapse threat.","{s} outage causes delays and anger among thousands of customers."],
 "neutral":  ["{s} companies release quarterly schedule for next week.","Board of {s} firm meets Thursday to discuss regulations.",
              "{s} industry group publishes annual report.","Officials to hold press conference on {s} policy."],
}

def make(source, bank, fill_key, fill_vals, n, start, end):
    rows = []
    days = (end - start).days
    for i in range(n):
        d = start + pd.Timedelta(days=random.randint(0, days))
        progress = (d - start).days / days          # sentiment slowly improves over the year
        weights = [0.30 + 0.30*progress, 0.40 - 0.25*progress, 0.30 - 0.05*progress]
        label = random.choices(["positive","negative","neutral"], weights)[0]
        text = random.choice(bank[label]).format(**{fill_key: random.choice(fill_vals)})
        rows.append({"text": text, "source": source, "date": d.date().isoformat(), "label": label})
    return rows

if __name__ == "__main__":
    start, end = pd.Timestamp("2025-12-01"), pd.Timestamp("2026-11-28")
    rows = (make("amazon_review", AMAZON, "p", PRODUCTS, 400, start, end)
            + make("social_media", SOCIAL, "t", TOPICS, 300, start, end)
            + make("news", NEWS, "s", SECTORS, 200, start, end))
    random.shuffle(rows)
    out = Path(__file__).resolve().parent.parent / "data" / "sample_reviews.csv"
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"Wrote {len(rows)} rows -> {out}")
