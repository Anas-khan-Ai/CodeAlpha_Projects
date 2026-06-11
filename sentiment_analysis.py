from textblob import TextBlob

reviews = [
    "This product is amazing",
    "Very bad quality",
    "Average product",
    "Excellent performance",
    "Not good"
]

for review in reviews:

    polarity = TextBlob(review).sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    print(f"Review: {review}")
    print(f"Sentiment: {sentiment}")
    print("---------------------")