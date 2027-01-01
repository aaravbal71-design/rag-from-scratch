import sys
import numpy as np
from load import load_pdf
from chunk import chunk_text
from embed import embed

def search(question, chunks, vectors, k=5):
    q = embed([question])[0]             # question to numbers
    scores = np.dot(vectors, q)          # one score for each chunk
    best = np.argsort(scores)[::-1][:k]  # positions of the top 3
    return [(float(scores[i]), chunks[i]) for i in best]

if __name__ == "__main__":
    chunks = chunk_text(load_pdf(sys.argv[1]))
    vectors = embed(chunks)
    question = input("Ask a question: ")
    for score, chunk in search(question, chunks, vectors):
        print("\nScore:", round(score, 2))
        print(chunk[:300])