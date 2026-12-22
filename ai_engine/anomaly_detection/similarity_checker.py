
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def detect_similar_documents(df, threshold=0.75):

    descriptions = (
        df["invoice_description"]
        .fillna("")
        .astype(str)
        .tolist()
    )

    if len(descriptions) < 2:
        return []

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(descriptions)

    similarity_matrix = cosine_similarity(matrix)

    results = []

    for i in range(len(df)):

        for j in range(i + 1, len(df)):

            score = similarity_matrix[i, j]

            if score >= threshold:

                results.append({
                    "claim_id": df.iloc[i]["claim_id"],
                    "anomaly_type": "similar_invoice_description",
                    "severity": "medium",
                    "matched_claim_id": df.iloc[j]["claim_id"],
                    "similarity_score": round(float(score), 3),
                    "reason": "Invoice descriptions are highly similar."
                })

    return results