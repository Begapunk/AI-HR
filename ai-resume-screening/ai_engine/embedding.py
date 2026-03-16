from sentence_transformers import SentenceTransformer
import numpy as np

# Load a pre-trained sentence transformer model
# This model is downloaded once and then cached.
# Consider using a smaller model for faster inference if needed.
model = SentenceTransformer('all-MiniLM-L6-v2')

def generate_embedding(text: str) -> np.ndarray:
    """
    Generates a sentence embedding for the given text.
    """
    return model.encode(text)
