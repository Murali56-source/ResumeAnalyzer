import spacy
from collections import Counter

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):
    """
    Extract lemmatized nouns and adjectives from text
    
    Args:
        text (str): Input text
        
    Returns:
        set: Set of lemmatized keywords
    """
    doc = nlp(text.lower())
    keywords = set()
    
    for token in doc:
        if token.pos_ in ['NOUN', 'ADJ'] and not token.is_stop and len(token.text) > 2:
            keywords.add(token.lemma_)
    
    return keywords

def get_missing_keywords(resume_text, jd_text):
    """
    Find keywords present in job description but missing from resume
    
    Args:
        resume_text (str): Text from resume
        jd_text (str): Text from job description
        
    Returns:
        list: List of missing keywords
    """
    try:
        # Extract keywords from both texts
        resume_keywords = extract_keywords(resume_text)
        jd_keywords = extract_keywords(jd_text)
        
        # Find missing keywords
        missing_keywords = jd_keywords - resume_keywords
        
        # Sort by frequency in job description
        doc = nlp(jd_text.lower())
        keyword_freq = Counter([token.lemma_ for token in doc if token.lemma_ in missing_keywords])
        
        # Return sorted list of missing keywords
        return sorted(missing_keywords, key=lambda x: keyword_freq[x], reverse=True)
    except Exception as e:
        print(f"Error finding missing keywords: {str(e)}")
        return [] 