"""Google Sheets integration utilities"""
import logging
from typing import List, Optional
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from src.config import settings

logger = logging.getLogger(__name__)


def get_sheets_service():
    """
    Create and return Google Sheets API service
    
    Returns:
        Google Sheets API service instance
        
    Raises:
        FileNotFoundError: If credentials file not found
    """
    creds = Credentials.from_service_account_file(
        settings.GOOGLE_CREDENTIALS_FILE,
        scopes=settings.GOOGLE_SHEETS_SCOPES
    )
    return build('sheets', 'v4', credentials=creds)


def check_job_duplicate(spreadsheet_id: str, job_url: str) -> bool:
    """
    Check if a job URL already exists in Google Sheets
    
    Args:
        spreadsheet_id: Google Sheets spreadsheet ID
        job_url: Job URL to check
        
    Returns:
        True if duplicate exists, False otherwise
        
    Raises:
        Exception: If API call fails
    """
    try:
        service = get_sheets_service()
        
        result = service.spreadsheets().values().get(
            spreadsheetId=spreadsheet_id,
            range="Jobs!A:A"
        ).execute()
        
        existing_urls = [row[0] for row in result.get('values', []) if row]
        is_duplicate = job_url in existing_urls
        
        logger.info(f"Duplicate check for {job_url}: {is_duplicate}")
        return is_duplicate
        
    except Exception as e:
        logger.error(f"Error checking duplicate: {str(e)}")
        raise
