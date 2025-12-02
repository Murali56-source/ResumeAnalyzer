import streamlit as st
import os
from extractor import extract_resume_text
from matcher import get_match_score
from keywords import get_missing_keywords
import tempfile

# Set page config
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# --- Custom CSS for Modern Dark Theme and Card UI ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #232526 0%, #414345 100%);
        color: #f5f6fa;
    }
    .main-container {
        background: #2d2d2d;
        border-radius: 16px;
        padding: 2.5rem 2.5rem 2rem 2.5rem;
        margin-top: 2rem;
        box-shadow: 0 4px 32px rgba(0,0,0,0.25);
        max-width: 800px;
        margin-left: auto;
        margin-right: auto;
    }
    h1, h2, h3, h4 {
        color: #f5f6fa !important;
    }
    .stFileUploader, .stTextArea {
        background: #232526 !important;
        border-radius: 8px !important;
    }
    .stMetric {
        background: #232526;
        border-radius: 8px;
        padding: 1rem;
        color: #00e6d3;
        font-size: 1.5rem;
    }
    ul {
        color: #00e6d3;
        font-size: 1.1rem;
    }
    .stButton>button {
        background-color: #00e6d3;
        color: #232526;
        border-radius: 8px;
        font-weight: bold;
        border: none;
        padding: 0.5rem 1.5rem;
        margin-top: 1rem;
    }
    .stButton>button:hover {
        background-color: #00bfae;
        color: #fff;
    }
    </style>
""", unsafe_allow_html=True)

# Create resume_uploads directory if it doesn't exist
os.makedirs("resume_uploads", exist_ok=True)

# App title and description
st.title("📄 AI Resume Analyzer")
st.markdown("""
This app analyzes your resume against a job description to:
- Calculate a match score
- Identify missing keywords
- Help you to improve your resume
""")

st.markdown('<div class="main-container">', unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader("Upload your resume (PDF)", type=['pdf'])

# Job description input
jd_text = st.text_area("Paste the job description here:", height=200)

if uploaded_file and jd_text:
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    try:
        # Extract text from resume
        resume_text = extract_resume_text(tmp_path)
        
        if resume_text:
            # Calculate match score
            match_score = get_match_score(resume_text, jd_text)
            
            # Display match score
            st.metric("Resume Match Score", f"{match_score}%")
            
            # Get and display missing keywords
            missing_keywords = get_missing_keywords(resume_text, jd_text)
            
            if missing_keywords:
                st.subheader("Missing Keywords")
                st.markdown("Consider adding these keywords to your resume:")
                for keyword in missing_keywords:
                    st.markdown(f"- {keyword}")
                st.subheader("How to Improve Your Resume")
                st.markdown("""
                - **Review the missing keywords above:** These are important terms found in the job description but not in your resume.
                - **Incorporate relevant keywords:** Try to naturally include these keywords in your resume, especially in your skills, experience, or summary sections, if they truly reflect your background.
                - **Tailor your resume:** Make sure your resume highlights experience, skills, and achievements that match the job description.
                - **Use action verbs:** Start bullet points with strong action verbs (e.g., developed, managed, designed).
                - **Quantify achievements:** Where possible, use numbers to show your impact (e.g., "Increased sales by 20%").
                - **Keep formatting clean:** Use clear headings, bullet points, and consistent formatting for readability.
                - **Proofread:** Check for spelling and grammar errors.
                """)
                st.subheader("Sample Resume Template")
                st.markdown("""
Below is a simple example of how you can structure your resume and include relevant keywords:

```
John Doe  
Email: john.doe@email.com | Phone: (123) 456-7890 | LinkedIn: linkedin.com/in/johndoe

Professional Summary  
--------------------
Full stack web developer with 3+ years of experience in designing, developing, and deploying scalable web applications. Skilled in Python, JavaScript, React, and Node.js. Passionate about building user-centric solutions and collaborating with cross-functional teams.

Skills  
------
- Full stack development
- Python, JavaScript, React, Node.js
- RESTful APIs, SQL, MongoDB
- Agile methodologies
- Problem-solving, teamwork

Professional Experience  
-----------------------
Software Developer | ABC Tech Solutions | Jan 2021 – Present  
- Developed and maintained web applications using React and Node.js, improving user engagement by 30%.
- Collaborated with designers and product managers to deliver full stack solutions for clients.
- Integrated RESTful APIs and optimized database queries for better performance.

Education  
---------
B.Sc. in Computer Science, XYZ University, 2020

Projects  
--------
Portfolio Website – Built a personal portfolio using React and deployed it on Netlify.

Certifications  
--------------
Certified Full Stack Web Developer – Coursera, 2022
```

**Tip:**  
- Make sure to naturally include missing keywords (e.g., "developer", "full stack", "web development") in your summary, skills, and experience sections.
- Tailor your resume for each job application by matching the language of the job description.
                """)
            else:
                st.success("Great job! No missing keywords found. Your resume closely matches the job description. For further improvement, ensure your resume is well-formatted, concise, and highlights your most relevant achievements.")
            
            # Save resume to uploads folder
            save_path = os.path.join("resume_uploads", uploaded_file.name)
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getvalue())
            
        else:
            st.error("Could not extract text from the PDF. Please try another file.")
            
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
    
    finally:
        # Clean up temporary file
        os.unlink(tmp_path)

elif uploaded_file and not jd_text:
    st.warning("Please paste the job description to analyze your resume.")
elif not uploaded_file and jd_text:
    st.warning("Please upload your resume to begin analysis.")

st.markdown('</div>', unsafe_allow_html=True) 