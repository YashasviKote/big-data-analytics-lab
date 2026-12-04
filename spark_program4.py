import re
import math
from collections import Counter, defaultdict

# -----------------------------------------
# MILESTONE 1: DOCUMENT DATASET
# -----------------------------------------

documents = {
    "d1": {
        "title": "Master Services Agreement",
        "body": "contract liability clause termination indemnity contract terms liability limits"
    },
    "d2": {
        "title": "Liability Clause Guide",
        "body": "liability clause explains limits of liability and indemnity in a contract"
    },
    "d3": {
        "title": "Termination Procedure",
        "body": "termination notice period and contract exit steps"
    },
    "d4": {
        "title": "Indemnity Research Note",
        "body": "indemnity research with case references and liability analysis"
    },
    "d5": {
        "title": "Contract Template Index",
        "body": "index of contract templates and standard clauses"
    },
    "d6": {
        "title": "Case Brief Summary",
        "body": "case brief summary covering liability disputes"
    },
    "d7": {
        "title": "Duplicate Contract Copy",
        "body": "contract liability contract liability contract liability copy"
    },
    "d8": {
        "title": "Archive Stub",
        "body": "archived stub page"
    }
}

# Directed links: source document cites destination document
links = [
    ("d1", "d2"),
    ("d1", "d3"),
    ("d2", "d1"),
    ("d3", "d1"),
    ("d4", "d1"),
    ("d4", "d3"),
    ("d5", "d1"),
    ("d5", "d2"),
    ("d5", "d8"),
    ("d6", "d1"),
    ("d6", "d2"),
    ("d7", "d1")
]

doc_ids = list(documents.keys())
N = len(doc_ids)

# Remove duplicate links
links = list(set(links))

# Calculate outgoing links for each document
outgoing = defaultdict(list)

for source, destination in links:
    outgoing[source].append(destination)


# -----------------------------------------
# MILESTONE 2: PAGERANK CALCULATION
# -----------------------------------------

D = 0.85
TOLERANCE = 1e-6
MAX_ITERATIONS = 100

# Initially assign equal rank to all documents
ranks = {doc_id: 1.0 / N for doc_id in doc_ids}

print("\n========== PAGERANK CALCULATION ==========")

for iteration in range(1, MAX_ITERATIONS + 1):

    # Find total rank of dangling documents
    dangling_mass = sum(
        ranks[doc_id]
        for doc_id in doc_ids
        if len(outgoing[doc_id]) == 0
    )

    new_ranks = {}

    for doc_id in doc_ids:

        # Random jump contribution
        rank = (1 - D) / N

        # Share of dangling-node rank
        rank += D * dangling_mass / N

        # Contributions from documents linking to this document
        for source, destination in links:

            if destination == doc_id:
                out_degree = len(outgoing[source])

                rank += D * (
                    ranks[source] / out_degree
                )

        new_ranks[doc_id] = rank

    # Calculate total change in ranks
    delta = sum(
        abs(new_ranks[doc_id] - ranks[doc_id])
        for doc_id in doc_ids
    )

    ranks = new_ranks

    if delta < TOLERANCE:
        break


print(
    f"PageRank converged after {iteration} iterations "
    f"(delta = {delta:.2e})"
)

print("\nPageRank Scores:")

for doc_id in sorted(
    doc_ids,
    key=lambda x: ranks[x],
    reverse=True
):
    print(
        doc_id,
        documents[doc_id]["title"],
        round(ranks[doc_id], 4)
    )

print("PageRank total =", round(sum(ranks.values()), 4))


# -----------------------------------------
# MILESTONE 3: TF-IDF CALCULATION
# -----------------------------------------

print("\n========== TF-IDF CALCULATION ==========")

# Tokenize document bodies
tokens = {}

for doc_id, document in documents.items():
    words = re.findall(
        r"\w+",
        document["body"].lower()
    )

    tokens[doc_id] = words


# Calculate term frequency
term_frequency = {}

for doc_id, words in tokens.items():

    word_counts = Counter(words)
    total_words = len(words)

    term_frequency[doc_id] = {}

    for word, count in word_counts.items():
        term_frequency[doc_id][word] = count / total_words


# Calculate document frequency
document_frequency = defaultdict(int)

for words in tokens.values():

    unique_words = set(words)

    for word in unique_words:
        document_frequency[word] += 1


# Calculate IDF and TF-IDF
tfidf_scores = {}

for doc_id in doc_ids:

    score = 0.0

    for query_term in ["contract", "liability"]:

        tf = term_frequency[doc_id].get(query_term, 0)

        df = document_frequency[query_term]

        idf = math.log((N + 1) / (df + 1)) + 1

        score += tf * idf

    tfidf_scores[doc_id] = score


# -----------------------------------------
# MILESTONE 4: HYBRID RANKING
# -----------------------------------------

print("\n========== HYBRID SEARCH RANKING ==========")

max_pr = max(ranks.values())
max_tfidf = max(tfidf_scores.values())

ALPHA = 0.6

final_scores = {}

for doc_id in doc_ids:

    normalized_tfidf = (
        tfidf_scores[doc_id] / max_tfidf
    )

    normalized_pagerank = (
        ranks[doc_id] / max_pr
    )

    final_score = (
        ALPHA * normalized_tfidf
        + (1 - ALPHA) * normalized_pagerank
    )

    final_scores[doc_id] = final_score


print("\nSearch Query: contract liability")

print("\nFinal Document Ranking:")

ranked_documents = sorted(
    doc_ids,
    key=lambda x: final_scores[x],
    reverse=True
)

for doc_id in ranked_documents:

    print(
        doc_id,
        "|",
        documents[doc_id]["title"],
        "| TF-IDF:",
        round(tfidf_scores[doc_id], 4),
        "| PageRank:",
        round(ranks[doc_id], 4),
        "| Final Score:",
        round(final_scores[doc_id], 4)
    )


# -----------------------------------------
# MILESTONE 5: KEYWORD-ONLY COMPARISON
# -----------------------------------------

print("\n========== KEYWORD RELEVANCE ONLY ==========")

keyword_ranking = sorted(
    doc_ids,
    key=lambda x: tfidf_scores[x],
    reverse=True
)

for doc_id in keyword_ranking[:4]:

    print(
        doc_id,
        "|",
        documents[doc_id]["title"],
        "| TF-IDF:",
        round(tfidf_scores[doc_id], 4)
    )


print("\nSearch engine indexing completed successfully.")
