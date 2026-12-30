# Sentiment Analyzer

A simple web app that tells whether product reviews are positive, negative or neutral.

![Screenshot](screenshot.png)

## What it does

- Checks many reviews at once, one on each line
- Gives each review a score from -1 (very bad) to +1 (very good)
- Shows a bar chart with the number of positive, neutral and negative reviews

## Technologies

Python, VADER (sentiment analysis library), Flask

## How to run

```
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## How it works

1. VADER has a list of words with scores. For example, "great" is positive and "terrible" is negative.
2. It adds up the scores and also checks things like "not good" and "very good".
3. 0.05 or more is positive, -0.05 or less is negative, and anything between is neutral.

## Limitations

It works only for English and can miss sarcasm.
