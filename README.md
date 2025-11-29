# AI Resume Scanner

The AI Resume Scanner is a full stack application I built to evaluate how well a resume matches a job description. It works the same way an ATS system does by reading PDF resumes, extracting keywords, comparing them to the job description, and generating a clear match score. The backend uses Python and NLP to process the text while the frontend provides a clean interface for uploading files and viewing results.

## Overview

I designed this project to show how natural language processing, backend API work, and a modern frontend can work together. The system reads a PDF resume, breaks it down into keywords, compares it to the job description, and returns an overall match percentage along with detailed category scores. The goal is to make it easy for a user to understand where their resume is strong and where it needs improvement.

## Key Features

### Resume Text Extraction
The backend extracts text from PDF files and cleans it so the NLP steps can work accurately.

### Keyword and Category Analysis
The system identifies meaningful keywords from both the resume and the job description. These keywords are sorted into four categories:

- Technical Skills
- Tools
- Soft Skills
- Experience

### ATS Style Scoring
The scoring system uses realistic weighting to determine how well the resume matches the job description. It also identifies missing keywords and calculates a TF-IDF similarity score.

### React Frontend
The user interface allows resume upload, job description input, and displays results with a clean Tailwind CSS layout.

### Flask Backend
The backend handles PDF parsing, keyword extraction, scoring, and returns the results as JSON.

## Tech Stack

### Backend
- Python
- Flask
- NLTK
- Scikit-Learn
- PyPDF2 or PDFMiner
- FPDF (optional exports)

### Frontend
- React
- JavaScript
- Tailwind CSS
- Fetch API

## Project Structure

    ai-resume-scanner/
    │── backend/
    │   ├── app.py
    │   ├── services/
    │   │   ├── pdf_reader.py
    │   │   ├── job_compare.py
    │   │   ├── keyword_extract.py
    │   │   ├── ai_suggestions.py
    │── frontend/
    │   ├── resume-scanner-ui/
    │       ├── src/
    │       ├── public/
    │── venv/
    │── README.md

## Installation and Setup

### Clone the Repository

    git clone https://github.com/Ptorres56/ai-resume-scanner.git
    cd ai-resume-scanner

## Backend Setup

### Create a Virtual Environment

Windows:

    python -m venv venv
    venv\Scripts\activate

macOS or Linux:

    python3 -m venv venv
    source venv/bin/activate

### Install Dependencies

If requirements.txt exists:

    pip install -r requirements.txt

Otherwise:

    pip install flask flask-cors nltk scikit-learn pypdf2 fpdf
    pip freeze > requirements.txt

### Run the Backend

    python app.py

Backend runs at:

    http://127.0.0.1:5000

## Frontend Setup

Navigate to UI:

    cd frontend/resume-scanner-ui

Install dependencies:

    npm install

Run the development server:

    npm start

Frontend runs at:

    http://localhost:3000

## How the System Works

### PDF Extraction
The resume PDF is read and converted into text.

### Keyword Extraction
NLP identifies important nouns, verbs, and adjectives that signify skills or experience.

### Categorization
Keywords are sorted into Technical Skills, Tools, Soft Skills, and Experience.

### Weighted Scoring
Scoring is based on:

- Technical Skills: 45 percent
- Tools: 20 percent
- Soft Skills: 15 percent
- Experience: 20 percent

### TF-IDF Similarity
A text similarity score is calculated to show how closely the resume matches the job description.

### Final Output
The backend returns:

- Overall match score
- Category scores
- TF-IDF similarity
- Missing keywords
- Extracted resume keywords

## Why This Project Matters

This project demonstrates full stack development, natural language processing, and UI design. It solves a real world problem and presents data in a way that users and hiring teams can easily understand.

## Future Improvements

- Export results to PDF
- AI resume improvement suggestions
- Save multiple job comparisons
- User accounts and authentication
- Cloud deployment or Docker support

## License

This project is released under the MIT License.


Just tell me what you want.
