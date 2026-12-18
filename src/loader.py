from pypdf import PdfReader
from docx import Document
from pathlib import Path

def load_pdf(file_path):
    #extract txt from pdf 
    reader=PdfReader(file_path)
    text=""
    for page in reader.pages:
        pageText=page.extract_text()
        if pageText:
            text+=pageText +"\n"
    return text
def load_docx(file_path):
    doc=Document(file_path)
    text = []
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)
    return "\n".join(text)

def load_txt(file_path):
    with open(file_path,"r",encoding="utf-8") as file:
        text = file.read()
    return text

def load_document(file_path):

    file_path = Path(file_path)
    
    extension = file_path.suffix.lower()
    if extension == ".pdf":
        return load_pdf(file_path)
    elif extension == ".docx":
        return load_docx(file_path)
    elif extension == ".txt":
        return load_txt(file_path)
    else:
        raise ValueError(f"Unsupported file format: {extension}")