import sys
from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)
    return "\n".join(pages)

if __name__ == "__main__":
    text = load_pdf(sys.argv[1])
    print("Characters:", len(text))
    print(text[:500])
