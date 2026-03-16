import docx
from pdfminer.high_level import extract_text
import io
import re

def extract_text_from_pdf(pdf_file: io.BytesIO) -> str:
    return extract_text(pdf_file)

def extract_text_from_docx(docx_file: io.BytesIO) -> str:
    document = docx.Document(docx_file)
    full_text = []
    for para in document.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

def parse_resume_data(text: str) -> dict:
    # This is a very basic parser. In a real-world scenario, you'd use more advanced NLP techniques
    # or dedicated resume parsing libraries/APIs.
    data = {
        "name": None,
        "email": None,
        "phone": None,
        "education": [],
        "experience": [],
        "skills": []
    }

    # Extract Name (simple heuristic: first line, or line before 'contact' info)
    name_match = re.search(r"^[A-Z][a-zA-Z\s]+\n", text)
    if name_match:
        data["name"] = name_match.group(0).strip()
    else:
        name_match = re.search(r"^([A-Z][a-z]+(?:\s[A-Z][a-z]+){1,2})\n", text)
        if name_match:
            data["name"] = name_match.group(1).strip()

    # Extract Email
    email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    if email_match:
        data["email"] = email_match.group(0)

    # Extract Phone Number (simple regex, might need refinement for international numbers)
    phone_match = re.search(r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b", text)
    if phone_match:
        data["phone"] = phone_match.group(0)

    # Extract Skills (very basic, look for common skill keywords)
    skills_keywords = ["python", "java", "c++", "javascript", "react", "angular", "node.js", "sql", "aws", "docker", "kubernetes", "machine learning", "deep learning", "nlp", "data science"]
    found_skills = []
    for skill in skills_keywords:
        if re.search(r"\b" + re.escape(skill) + r"\b", text, re.IGNORECASE):
            found_skills.append(skill.capitalize())
    data["skills"] = list(set(found_skills)) # Remove duplicates

    # Education (placeholder for more advanced parsing)
    education_match = re.search(r"Education\n([\s\S]*?)(?:Experience|Skills|Projects|$)", text, re.IGNORECASE)
    if education_match:
        edu_text = education_match.group(1).strip()
        data["education"].append({"raw": edu_text.split('\n')[0]})

    # Experience (placeholder for more advanced parsing)
    experience_match = re.search(r"Experience\n([\s\S]*?)(?:Education|Skills|Projects|$)", text, re.IGNORECASE)
    if experience_match:
        exp_text = experience_match.group(1).strip()
        data["experience"].append({"raw": exp_text.split('\n')[0]})

    return data
