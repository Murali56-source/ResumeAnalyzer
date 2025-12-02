# AI Resume Analyzer

An AI-powered application that analyzes resumes against job descriptions to provide match scores and identify missing keywords.

## Features
- PDF Resume text extraction
- Job description matching using TF-IDF
- Missing keywords analysis
- Interactive Streamlit interface

## Project Summary: 

What I DID

I built an AI-powered web application that allows users to upload their resume and compare it against a job description. The app analyzes the resume, calculates a match score, identifies missing keywords, and provides actionable feedback and a sample resume template to help users improve their resumes.

How did I do it

- Used `pdfminer.six` to extract text from uploaded PDF resumes.
- Leveraged `scikit-learn`'s `TfidfVectorizer` and cosine similarity to compute a match score between the resume and job description.
- Utilized `spaCy` to extract and compare lemmatized keywords (nouns/adjectives) from both texts, highlighting missing keywords.
- Built an interactive frontend using Streamlit, with custom CSS for a modern UI/UX.
- Provided detailed improvement tips and a sample resume template for users.

 The impact

- Users can quickly assess how well their resume matches a job description.
- The app highlights missing keywords, helping users tailor their resumes for better job application outcomes.
- Actionable feedback and a sample template empower users to make effective, targeted improvements to their resumes, increasing their chances of landing interviews.

## Setup Instructions

1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download spaCy language model:
```bash
python -m spacy download en_core_web_sm
```

4. Run the application:
```bash
streamlit run app/main.py
```

## Project Structure
- `app/main.py`: Streamlit frontend application
- `app/extractor.py`: PDF text extraction module
- `app/matcher.py`: Resume-JD matching module
- `app/keywords.py`: Keyword analysis module
- `resume_uploads/`: Directory for storing uploaded resumes

## Usage
1. Upload your resume in PDF format
2. Paste the job description in the text area
3. View the match score, missing keywords, improvement tips, and a sample resume template 