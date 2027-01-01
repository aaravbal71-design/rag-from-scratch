# Study Buddy: RAG from scratch

Ask questions about a PDF and get answers based on it.

## How it works
1. load.py reads the PDF
2. chunk.py cuts the text into small overlapping pieces
3. embed.py turns the pieces into numbers
4. search.py finds the 5 closest pieces to your question
5. ask.py asks llama3.2 (through Ollama) to answer from those pieces

## Run it
Install Ollama, then:

    ollama pull llama3.2
    pip install -r requirements.txt
    python ask.py yourfile.pdf

## Testing
On a small 5-question test with a cover letter PDF, search found
the expected word for 3 questions (top 5 pieces).
