import pandas as pd
import re

# Read the CSV file
print("Reading CSV file...")
df = pd.read_csv('IRAhandle_tweets_1.csv')

print(f"Original dataset size: {len(df)} rows")

# Filter for English tweets (column 5, index 4)
english_tweets = df[df.iloc[:, 4] == 'English']
print(f"English tweets: {len(english_tweets)} rows")

# Filter out tweets with question marks in content (column 3, index 2)
no_question_tweets = english_tweets[~english_tweets.iloc[:, 2].str.contains('\?', na=False)]
print(f"English tweets without question marks: {len(no_question_tweets)} rows")

# Filter out retweets (column 13, index 12) - keep only non-retweets
original_tweets = no_question_tweets[no_question_tweets.iloc[:, 12] != 1]
print(f"Original tweets (no retweets): {len(original_tweets)} rows")

# Extract the columns we need: tweet_id (column 16, index 15), publish_date (column 6, index 5), content (column 3, index 2)
tweet_id = original_tweets.iloc[:, 15]  # tw