import re
import spacy
from pdfminer.high_level import extract_text
from docx import Document

nlp = spacy.load("en_core_web_sm")

def extract_text_from_file(path):
    if path.endswith(".pdf"):
        return extract_text(path)
    elif path.endswith(".docx"):
        doc = Document(path)
        return "\n".join([p.text for p in doc.paragraphs])
    else:
        return ""

def extract_skills(text):
    skills_db = ['Python', 'Java', 'React', 'Flask', 'SQL', 'Django', 'AWS', 'HTML', 'CSS', 'JavaScript', 'Git', 'Machine Learning', 'Data Analysis']
    found = []
    for skill in skills_db:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.I):
            found.append(skill)
    return found
