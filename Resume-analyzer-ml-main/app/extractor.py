from pdfminer.high_level import extract_text
import os

def extract_resume_text(file_path):
    """
    Extract text from a PDF file using pdfminer.six
    
    Args:
        file_path (str): Path to the PDF file
        
    Returns:
        str: Extracted text from the PDF
    """
    try:
        text = extract_text(file_path)
        return text.strip()
    except Exception as e:
        print(f"Error extracting text from PDF: {str(e)}")
        return "" 