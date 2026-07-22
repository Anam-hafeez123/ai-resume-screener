import io
import pdfplumber
import docx
import spacy
from app.nlp.skills_list import SKILLS_DB

nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(file_bytes: bytes) -> str:
    text = ""
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    return text

def extract_text_from_docx(file_bytes: bytes) -> str:
    doc = docx.Document(io.BytesIO(file_bytes))
    return "\n".join([para.text for para in doc.paragraphs if para.text])

def extract_skills(text: str) -> list[str]:
    doc = nlp(text.lower())
    tokens = {token.text.strip() for token in doc if not token.is_stop and not token.is_punct}
    phrases = {chunk.text.strip() for chunk in doc.noun_chunks}
    
    candidates = tokens.union(phrases)
    found_skills = [skill for skill in SKILLS_DB if skill in candidates or any(skill in phrase for phrase in phrases)]
    return sorted(list(set(found_skills)))