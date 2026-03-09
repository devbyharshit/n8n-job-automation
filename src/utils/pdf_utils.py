"""PDF processing utilities"""
import pdfplumber
import io
from typing import Optional
import logging

logger = logging.getLogger(__name__)


def extract_text_from_pdf(pdf_bytes: bytes) -> Optional[str]:
    """
    Extract text from PDF bytes
    
    Args:
        pdf_bytes: PDF file content as bytes
        
    Returns:
        Extracted text or None if extraction fails
    """
    try:
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        return text
    except Exception as e:
        logger.error(f"PDF extraction error: {str(e)}")
        return None


def validate_pdf_file(filename: str, content: bytes, max_size: int = 10 * 1024 * 1024) -> tuple:
    """
    Validate PDF file
    
    Args:
        filename: Name of the file
        content: File content as bytes
        max_size: Maximum allowed file size in bytes
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check file extension
    if not filename.lower().endswith('.pdf'):
        return False, "Only PDF files are supported"
    
    # Check file size
    if len(content) > max_size:
        return False, f"File size exceeds maximum allowed size of {max_size / (1024 * 1024):.1f}MB"
    
    # Check if file is empty
    if len(content) == 0:
        return False, "File is empty"
    
    return True, None
