import sys
from load import load_pdf
from chunk import chunk_text
from embed import embed
from search import search

tests = [  # (question, word that should be found)
    ("What mistakes should I avoid in a cover letter?", "spelling"),
    ("What attitude should my cover letter show?", "enthusiasm"),
    ("Should I learn about the company first?", "homework"),
    ("What should I connect to the job description?", "experience"),
    ("Who should the letter be addressed to?", "address"),
]

chunks = chunk_text(load_pdf(sys.argv[1]))
vectors = embed(chunks)
passed = 0
for question, word in tests:
    results = search(question, chunks, vectors)
    found = any(word in chunk.lower() for score, chunk in results)
    passed += found                      # True counts as 1
    print("PASS" if found else "FAIL", "-", question)

print("Score:", passed, "out of", len(tests))