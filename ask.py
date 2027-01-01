import sys
from ollama import chat
from load import load_pdf
from chunk import chunk_text
from embed import embed
from search import search

def answer(question, results):
    context = "\n\n".join(chunk for score, chunk in results)
    prompt = f"""Answer the question using only the notes below.
If the answer is not in the notes, say "I don't know".

Notes:
{context}

Question: {question}"""
    reply = chat(model="llama3.2",
                 messages=[{"role": "user", "content": prompt}])
    return reply["message"]["content"]

if __name__ == "__main__":
    chunks = chunk_text(load_pdf(sys.argv[1]))
    vectors = embed(chunks)
    while True:
        question = input("\nAsk a question (or type quit): ")
        if question == "quit":
            break
        results = search(question, chunks, vectors)
        print(answer(question, results))