from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load model only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_match(jd_items, resume_items, threshold=0.70):
    """
    Compare JD skills with Resume skills using semantic similarity.

    Returns:
        semantic_matches
        missing_items
    """

    if not jd_items:
        return [], []

    if not resume_items:
        return [], jd_items

    # Remove duplicates
    jd_items = list(dict.fromkeys([item.strip() for item in jd_items if item.strip()]))
    resume_items = list(dict.fromkeys([item.strip() for item in resume_items if item.strip()]))

    if len(jd_items) == 0:
        return [], []

    if len(resume_items) == 0:
        
        return [], jd_items

    # Generate embeddings
    jd_embeddings = model.encode(
        jd_items,
        convert_to_numpy=True
    )

    resume_embeddings = model.encode(
        resume_items,
        convert_to_numpy=True
    )

    # Similarity matrix
    similarity_matrix = cosine_similarity(
        jd_embeddings,
        resume_embeddings
    )

    semantic_matches = []
    missing_items = []

    for i, jd_item in enumerate(jd_items):

        best_index = np.argmax(similarity_matrix[i])

        best_score = float(similarity_matrix[i][best_index])

        best_resume_item = resume_items[best_index]

        if best_score >= threshold:

            semantic_matches.append({

                "jd_item": jd_item,

                "resume_item": best_resume_item,

                "score": 1.0,

                "similarity": round(best_score, 2),


            })

        else:

            missing_items.append(jd_item)

    return semantic_matches, missing_items


def semantic_score(semantic_matches, hierarchy_matches, total_items):
    """
    Calculates final skill score using
    semantic + hierarchy matches.
    """

    if total_items == 0:
        return 100

    semantic_points = len(semantic_matches)

    hierarchy_points = sum(
        item["score"]
        for item in hierarchy_matches
    )

    total_points = semantic_points + hierarchy_points

    score = (
        total_points /
        total_items
    ) * 100

    return round(score, 2)


def semantic_similarity(jd_items, resume_items):

    if not jd_items or not resume_items:
        return 0
    
    jd_items = list(
        dict.fromkeys(
            [item.strip() for item in jd_items if item.strip()]
        )
    )

    resume_items = list(
        dict.fromkeys(
            [item.strip() for item in resume_items if item.strip()]
        )
    )

    jd_embeddings = model.encode(
        jd_items,
        convert_to_numpy=True
    )

    resume_embeddings = model.encode(
        resume_items,
        convert_to_numpy=True
    )

    similarity_matrix = cosine_similarity(
        jd_embeddings,
        resume_embeddings
    )

    similarities = []

    for row in similarity_matrix:

        similarities.append(
            float(np.max(row))
        )

    return round(
        (
            sum(similarities) /
            len(similarities)
        ) * 100,
        2
    )