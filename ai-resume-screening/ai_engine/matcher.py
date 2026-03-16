import numpy as np
from numpy.linalg import norm

def calculate_cosine_similarity(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Calculates the cosine similarity between two embedding vectors.
    """
    # Ensure embeddings are numpy arrays
    embedding1 = np.array(embedding1)
    embedding2 = np.array(embedding2)

    cosine = np.dot(embedding1, embedding2) / (norm(embedding1) * norm(embedding2))
    return float(cosine)
