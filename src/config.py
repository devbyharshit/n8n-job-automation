"""Configuration settings for the Job Automation API"""
import os
from typing import List


class Settings:
    """Application settings and configuration"""
    
    # API Configuration
    API_TITLE: str = "Job Automation API"
    API_DESCRIPTION: str = "Unified API for resume parsing and job scraping"
    API_VERSION: str = "2.0.0"
    
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = True
    
    # CORS Configuration
    CORS_ORIGINS: List[str] = ["*"]
    CORS_CREDENTIALS: bool = True
    CORS_METHODS: List[str] = ["*"]
    CORS_HEADERS: List[str] = ["*"]
    
    # File Upload Configuration
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_FILE_TYPES: List[str] = [".pdf"]
    
    # Resume Parsing Configuration
    MAX_TEXT_LENGTH: int = 10000
    SUMMARY_MAX_LENGTH: int = 500
    EDUCATION_MAX_LENGTH: int = 300
    MAX_COMPANIES: int = 5
    
    # Job Scraping Configuration
    MAX_RESULTS: int = 1000
    DEFAULT_RESULTS: int = 50
    DEFAULT_HOURS_OLD: int = 72
    SUPPORTED_JOB_SITES: List[str] = ["linkedin", "indeed", "glassdoor", "zip_recruiter"]
    
    # Google Sheets Configuration
    GOOGLE_CREDENTIALS_FILE: str = os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")
    GOOGLE_SHEETS_SCOPES: List[str] = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    

settings = Settings()
