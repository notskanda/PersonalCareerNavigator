"""
PDF Resume Parser
Extracts text from uploaded PDF resumes
"""

import PyPDF2
import pdfplumber
import io

def extract_text_from_pdf(pdf_file):
    """
    Extract text from PDF file using multiple methods
    
    Args:
        pdf_file: Streamlit UploadedFile object
    
    Returns:
        str: Extracted text from PDF
    """
    text = ""
    
    try:
        # Method 1: Try pdfplumber (better for formatted PDFs)
        text = extract_with_pdfplumber(pdf_file)
        
        # If pdfplumber fails or returns empty, try PyPDF2
        if not text.strip():
            pdf_file.seek(0)  # Reset file pointer
            text = extract_with_pypdf2(pdf_file)
        
        return text.strip()
    
    except Exception as e:
        print(f"Error extracting PDF text: {e}")
        return ""


def extract_with_pdfplumber(pdf_file):
    """Extract text using pdfplumber (better for complex layouts)"""
    text = ""
    
    try:
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
    except Exception as e:
        print(f"pdfplumber extraction failed: {e}")
    
    return text


def extract_with_pypdf2(pdf_file):
    """Extract text using PyPDF2 (fallback method)"""
    text = ""
    
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n\n"
    except Exception as e:
        print(f"PyPDF2 extraction failed: {e}")
    
    return text


def validate_pdf_file(pdf_file, max_size_mb=10):
    """
    Validate uploaded PDF file
    
    Args:
        pdf_file: Streamlit UploadedFile object
        max_size_mb: Maximum file size in MB
    
    Returns:
        tuple: (is_valid, error_message)
    """
    # Check if file exists
    if pdf_file is None:
        return False, "No file uploaded"
    
    # Check file extension
    if not pdf_file.name.lower().endswith('.pdf'):
        return False, "File must be a PDF (.pdf extension)"
    
    # Check file size
    file_size_mb = pdf_file.size / (1024 * 1024)  # Convert bytes to MB
    if file_size_mb > max_size_mb:
        return False, f"File size ({file_size_mb:.2f} MB) exceeds maximum allowed size ({max_size_mb} MB)"
    
    # Check if file is empty
    if pdf_file.size == 0:
        return False, "File is empty"
    
    return True, "File is valid"