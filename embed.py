import sys
from sentence_transformers import SentenceTransformer
from load import load_pdf
from chunk import chunk_text

model = SentenceTransformer("all-MiniLM-L6-v2")   # free, small AI model

def embed(texts):
    return model.encode(texts, normalize_embeddings=True)  # text to numbers

if __name__ == "__main__":
    chunks = chunk_text(load_pdf(sys.argv[1]))
    vectors = embed(chunks)
    print("Shape:", vectors.shape)
    print(vectors[0][:5])                          # first 5 numbers