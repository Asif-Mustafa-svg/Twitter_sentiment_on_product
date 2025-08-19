import pandas as pd
from textblob import TextBlob

# Load the CSV from Twitter collection
df = pd.read_csv("daily_tweets.csv")

# 1️⃣ Define products to track
products = ["iPhone", "Samsung", "Macbook", "Car", "Clothings", "Beauty"]

# 2️⃣ Function to detect products in text
def detect_products(text):
    mentioned = []
    for p in products:
        if p.lower() in str(text).lower():  # make sure text is string
            mentioned.append(p)
    return mentioned

# 3️⃣ Apply product detection
df["products_mentioned"] = df["text"].apply(detect_products)
# Filter only tweets mentioning at least one product
df = df[df["products_mentioned"].map(len) > 0]

# 3️⃣ Sentiment analysis (TextBlob)
def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "positive"
    elif polarity < 0:
        return "negative"
    else:
        return "neutral"

df["sentiment"] = df["text"].apply(get_sentiment)

# 4️⃣ Explode products_mentioned to have one row per product
df_exploded = df.explode("products_mentioned")

# 5️⃣ Calculate daily hype score per product
daily_hype = df_exploded.groupby("products_mentioned").agg(
    tweet_count=("text", "count"),
    avg_sentiment=("sentiment", lambda x: (x=="positive").sum() - (x=="negative").sum()),
    total_engagement=("likes", "sum")
).reset_index()

# 6️⃣ Sort products by hype (tweet_count + engagement + sentiment)
daily_hype["hype_score"] = daily_hype["tweet_count"] + daily_hype["total_engagement"] + daily_hype["avg_sentiment"]
daily_hype = daily_hype.sort_values(by="hype_score", ascending=False)

print(daily_hype)
