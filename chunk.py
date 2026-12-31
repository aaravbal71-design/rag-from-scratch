import sys
from load import load_pdf

def chunk_text(text, size=150, overlap=30):
    words = text.split()                  # cut text into words
    chunks = []
    start = 0
    while start < len(words):
        piece = words[start:start + size]  # take up to 150 words
        chunks.append(" ".join(piece))     # make them one String
        if start + size >= len(words):     # reached the end
            break
        start += size - overlap            # move ahead 120 words
    return chunks

if __name__ == "__main__":
    chunks = chunk_text(load_pdf(sys.argv[1]))
    print("Number of chunks:", len(chunks))
    print(chunks[0])                       # show the first chunk