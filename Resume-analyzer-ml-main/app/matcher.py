from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def get_match_score(resume_text, jd_text):
    """
    Calculate the match score between resume and job description using TF-IDF and cosine similarity
    
    Args:
        resume_text (str): Text extracted from resume
        jd_text (str): Job description text
        
    Returns:
        float: Match score as a percentage
    """
    try:
        # Create TF-IDF vectorizer
        vectorizer = TfidfVectorizer(stop_words='english')
        
        # Transform texts to TF-IDF vectors
        tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
        
        # Calculate cosine similarity
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        
        # Convert to percentage
        match_score = round(similarity * 100, 2)
        
        return match_score
    except Exception as e:
        print(f"Error calculating match score: {str(e)}")
        return 0.0 