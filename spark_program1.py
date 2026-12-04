import csv
from collections import Counter

FILE = "movie_reviews.csv"

# Step 1: Create movie review dataset
reviews = [
    [1, "Inception", "Brilliant story and stunning visuals", "Positive"],
    [2, "Titanic", "A moving and unforgettable romance", "Positive"],
    [3, "Avatar", "Visually amazing, loved every minute", "Positive"],
    [4, "Cats", "Confusing plot and poor acting", "Negative"],
    [5, "Gladiator", "Powerful performances and great action", "Positive"],
    [6, "Tenet", "Too complicated and hard to follow", "Negative"],
    [7, "Interstellar", "Emotional, ambitious and beautiful", "Positive"],
    [8, "Morbius", "Dull script and weak characters", "Negative"],
    [9, "Joker", "Dark, gripping and brilliantly acted", "Positive"],
    [10, "Dragonball Evolution", "Boring and a waste of time", "Negative"]
]

# Save dataset into CSV file
with open(FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["review_id", "movie", "review", "sentiment"])
    writer.writerows(reviews)

print("Movie review dataset created successfully.")

# Step 2: Display all movie reviews
print("\n=== All Movie Reviews ===")

for review in reviews:
    print(review)

# Step 3: Count reviews by sentiment
sentiment_counts = Counter(
    review[3] for review in reviews
)

print("\n=== Review Counts by Sentiment ===")

for sentiment in sorted(sentiment_counts):
    print(sentiment, ":", sentiment_counts[sentiment])

# Step 4: Display results
print("\n=== Final Results ===")
print("Positive Reviews:", sentiment_counts["Positive"])
print("Negative Reviews:", sentiment_counts["Negative"])

print("\nProgram 1 completed successfully!")
