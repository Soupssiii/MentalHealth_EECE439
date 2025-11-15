from sklearn.preprocessing import normalize
from collections import Counter
import numpy as np

def recommend_accommodations(student_vector, index_cosine, y_diag, y_impact, y_accom, k=5):
    """
    Given a student vector (9D), return:
    - Top K similar students (diagnosis, impact, accommodations)
    - Most common accommodations (recommended set)
    """
    student_vector = np.array([student_vector], dtype='float32')
    student_vector_norm = normalize(student_vector, axis=1)
    
    distances, indices = index_cosine.search(student_vector_norm, k)

    similar_students = []
    accom_list = []

    for i, idx in enumerate(indices[0]):
        diagnosis = y_diag[idx]
        impacted = bool(y_impact[idx])
        accom = y_accom[idx]

        similar_students.append({
            "rank": i + 1,
            "index": int(idx),
            "distance": float(distances[0][i]),
            "diagnosis": diagnosis,
            "impacted": impacted,
            "accommodations": accom
        })

        if impacted and accom != "Not Applicable":
            accom_list.append(accom)

    flat = [a.strip() for sublist in accom_list for a in sublist.split(',')]
    common_accom = Counter(flat).most_common(3)
    recommended = [{"accommodation": a, "count": c} for a, c in common_accom]

    return {
        "top_k_matches": similar_students,
        "recommended_accommodations": recommended
    }
