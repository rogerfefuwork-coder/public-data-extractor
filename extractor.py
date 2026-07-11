import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
data = response.json()

df = pd.DataFrame(data)

# Clean text fields
df["title"] = df["title"].str.replace("\n", " ", regex=False).str.strip()
df["body"] = df["body"].str.replace("\n", " ", regex=False).str.strip()

# Add a simple analysis column
df["body_word_count"] = df["body"].apply(lambda text: len(text.split()))

# Create a cleaner summary dataset
summary_df = df[["userId", "id", "title", "body_word_count"]]

total_posts = len(df)
total_users = df["userId"].nunique()
average_words = round(df["body_word_count"].mean(), 2)

df.to_csv("posts_full.csv", index=False)
summary_df.to_csv("posts_summary.csv", index=False)

print(summary_df.head().to_string())

print("\n--- SUMMARY ---")
print(f"Total posts extracted: {total_posts}")
print(f"Total users found: {total_users}")
print(f"Average body word count: {average_words}")
print("Output files: posts_full.csv, posts_summary.csv")