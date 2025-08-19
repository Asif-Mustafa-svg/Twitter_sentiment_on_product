import requests
import pandas as pd
from datetime import datetime

# Twitter API Bearer Token
bearer_token = "AAAAAAAAAAAAAAAAAAAAAH6Z3gEAAAAAlFWh8GmvUPHJh90NObmsK7jg7wo%3Dl74JCnskuhS0XDK3nlLlzlgBl7SX59LbELv0comH4AUqLUjIdI"

# Query: products you want to track
query = "iPhone OR Samsung OR Macbook OR Beauty OR Car OR Clothings lang:en -is:retweet"

url = f"https://api.twitter.com/2/tweets/search/recent?query={query}&max_results=100&tweet.fields=created_at,public_metrics,text,lang"

headers = {"Authorization": f"Bearer {bearer_token}"}

response = requests.get(url, headers=headers)
tweets = response.json().get("data", [])

# Save to CSV
tweet_data = []
for tweet in tweets:
    tweet_data.append({
        "tweet_id": tweet["id"],
        "created_at": tweet["created_at"],
        "text": tweet["text"],
        "retweets": tweet["public_metrics"]["retweet_count"],
        "likes": tweet["public_metrics"]["like_count"]
    })

df = pd.DataFrame(tweet_data)
df.to_csv("daily_tweets.csv", index=False)
print("Saved daily tweets:", len(df))
