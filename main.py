from src.loader import load_document

files = [
    "data/sample.pdf",
    "data/sample.docx",
    "data/sample.txt"
]

for file in files:
    print(f"\nProcessing: {file}")
    text = load_document(file)
    print(text[:300])