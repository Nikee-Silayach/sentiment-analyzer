# Simple sentiment analyzer for product reviews
from flask import Flask, render_template, request
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()


def get_sentiment(review):
    """Return the sentiment and a score from -1 (very bad) to +1 (very good)."""
    score = analyzer.polarity_scores(review)["compound"]
    if score >= 0.05:
        return "Positive", score
    if score <= -0.05:
        return "Negative", score
    return "Neutral", score


@app.route("/", methods=["GET", "POST"])
def home():
    text = request.form.get("reviews", "")
    results = []
    counts = {"Positive": 0, "Neutral": 0, "Negative": 0}

    # Each line is one review
    for review in text.splitlines():
        if review.strip():
            sentiment, score = get_sentiment(review)
            results.append((review, sentiment, score))
            counts[sentiment] += 1

    return render_template("index.html", text=text, results=results, counts=counts)


if __name__ == "__main__":
    app.run()
