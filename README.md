📄 AI Resume Screener & Matcher
An end-to-end, AI-powered web application that parses candidate resumes (PDF/DOCX), extracts key technical skills, and semantically ranks candidates against job descriptions in real time.

Features
File Parsing: Extracts raw text from PDF and DOCX resume files using pdfplumber and python-docx.

Skill Extraction: Contextually extracts technical skills matching candidate experience.

Semantic Matching: Calculates deep learning similarity scores using Sentence-Transformers (all-MiniLM-L6-v2) and vector embeddings instead of simple keyword matching.

Interactive Frontend: User-friendly Streamlit dashboard for seamless candidate ranking.

REST API: Modular FastAPI backend structured with Swagger UI documentation.

Tech Stack
Backend: Python, FastAPI, SQLAlchemy, SQLite

NLP & AI Models: Sentence-Transformers, PyTorch, SpaCy

Frontend: Streamlit

Parsing Tools: pdfplumber, python-docx

Quickstart & Setup
1. Clone the Repository
Bash
git clone https://github.com/Anam-hafeez123/ai-resume-screener.git
cd ai-resume-screener
