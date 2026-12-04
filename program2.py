import re
from collections import Counter

posts = [
    "Loving the new #BigData course at college! #Hadoop #MapReduce",
    "Weekend vibes with friends #Bengaluru #Weekend #Fun",
    "Just finished my first #Hadoop project #BigData #Learning",
    "Coffee and code on a rainy morning #Coffee #Coding #Bengaluru",
    "Campus placements start next week #Placements #Hadoop",
    "Cricket match tonight with the team #Cricket #Weekend #Fun",
    "Trying #MapReduce word count for the first time #BigData #Coding",
    "Our college fest was amazing #Fest #Fun #Bengaluru",
    "Learning never stops #Learning #Coding #BigData",
    "New blog post on #HDFS and #Hadoop architecture #BigData",
    "Cheering for India #Cricket #Fun",
    "Monday blues again #Coffee #Placements #Learning"
]

# Mapper
mapped = []

for post in posts:
    hashtags = re.findall(r"#\w+", post)

    for tag in hashtags:
        mapped.append((tag.lower(), 1))

# Shuffle and Reduce
counts = Counter()

for tag, value in mapped:
    counts[tag] += value

# Display results
print("Hashtag Frequencies:\n")

for tag, count in sorted(counts.items()):
    print(tag, count)

print("\nMost frequently used hashtags:")

for tag, count in counts.most_common(3):
    print(tag, count)
