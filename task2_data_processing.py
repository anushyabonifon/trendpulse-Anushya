import pandas as pd
import os

files = os.listdir("data")
json_files = [f for f in files if f.startswith("trends_") and f.endswith(".json")]

if not json_files:
    print("No JSON file found in data folder")
    exit()

file_path = os.path.join("data", json_files[0])

df = pd.read_json(file_path)

print(f"Loaded {len(df)} stories from {file_path}")

df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].fillna(0).astype(int)

df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

df["title"] = df["title"].str.strip()

output_path = "data/trends_clean.csv"
df.to_csv(output_path, index=False)

print(f"\nSaved {len(df)} rows to {output_path}")

print("\nStories per category:")
print(df["category"].value_counts())