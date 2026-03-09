"""Main FastAPI application for Job Automation API"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import logging
from jobspy import scrape_jobs
import pandas as pd

from src.config import settings
from src.models import (
    ResumeData,
    DupCheckRequest,
    DupCheckResponse,
    JobScraperResponse,
    HealthCheckResponse
)
from src.utils.parsers import (
    extract_name,
    extract_email,
    extract_phone,
    extract_location,
    extract_linkedin,
    extract_github,
    extract_summary,
    extract_current_title,
    extract_skills,
    extract_experience_years,
    extract_companies,
    extract_education
)
from src.utils.pdf_utils import extract_text_from_pdf, validate_pdf_file
from src.utils.google_sheets import check_job_duplicate

# Configure logging
logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL))
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION
)

# Add CORS middleware for n8n integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_CREDENTIALS,
    allow_methods=settings.CORS_METHODS,
    allow_headers=settings.CORS_HEADERS,
)


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "service": settings.API_TITLE,
        "status": "running",
        "version": settings.API_VERSION,
        "endpoints": {
            "resume_parser": "/parse-resume",
            "job_scraper": "/jobs",
            "duplicate_check": "/check-duplicate",
            "health": "/health"
        }
    }


@app.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """Health check endpoint for monitoring"""
    return HealthCheckResponse(status="healthy", service="job-automation-api")


# ============================================================================
# RESUME PARSER ENDPOINTS
# ============================================================================

@app.post("/parse-resume", response_model=ResumeData)
async def parse_resume(file: UploadFile = File(...)):
    """
    Parse resume PDF and extract structured information
    
    Args:
        file: PDF file upload
        
    Returns:
        ResumeData: Structured resume information
    """
    try:
        # Read file contents
        contents = await file.read()
        logger.info(f"Processing resume: {file.filename} ({len(contents)} bytes)")
        
        # Validate PDF file
        is_valid, error_msg = validate_pdf_file(file.filename, contents, settings.MAX_FILE_SIZE)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)
        
        # Extract text from PDF
        text = extract_text_from_pdf(contents)
        if not text or not text.strip():
            raise HTTPException(
                status_code=422,
                detail="No text could be extracted from the PDF"
            )
        
        logger.info(f"Extracted {len(text)} characters from PDF")
        
        # Extract all fields
        resume_data = ResumeData(
            full_text=text[:settings.MAX_TEXT_LENGTH],
            name=extract_name(text),
            email=extract_email(text),
            phone=extract_phone(text),
            location=extract_location(text),
            current_title=extract_current_title(text),
            summary=extract_summary(text),
            skills=extract_skills(text),
            experience_years=extract_experience_years(text),
            companies=extract_companies(text),
            education=extract_education(text),
            linkedin=extract_linkedin(text),
            github=extract_github(text)
        )
        
        logger.info(f"Successfully parsed resume for: {resume_data.name}")
        return resume_data
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )


@app.post("/check-duplicate", response_model=DupCheckResponse)
def check_duplicate(req: DupCheckRequest):
    """
    Check if a job URL already exists in Google Sheets
    
    Note: This endpoint requires Google Sheets API credentials.
    For production use, add credentials.json file.
    
    Args:
        req: DupCheckRequest with job_url and spreadsheet_id
        
    Returns:
        DupCheckResponse: {"is_duplicate": bool}
    """
    try:
        is_duplicate = check_job_duplicate(req.spreadsheet_id, req.job_url)
        return DupCheckResponse(is_duplicate=is_duplicate)
        
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Google Sheets credentials file (credentials.json) not found"
        )
    except Exception as e:
        logger.error(f"Duplicate check error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to check duplicate: {str(e)}"
        )


# ============================================================================
# JOB SCRAPER ENDPOINTS
# ============================================================================

@app.get("/jobs", response_model=JobScraperResponse)
def get_jobs(
    site_name: str = "linkedin,indeed",
    search_term: str = "react developer",
    location: str = "India",
    results_wanted: int = settings.DEFAULT_RESULTS,
    hours_old: int = settings.DEFAULT_HOURS_OLD
):
    """
    Scrape jobs from various job sites
    
    - **site_name**: Comma-separated list of sites (linkedin, indeed, glassdoor, zip_recruiter)
    - **search_term**: Job title or keywords to search for
    - **location**: Location to search in
    - **results_wanted**: Number of results to return (max 1000)
    - **hours_old**: Only return jobs posted within this many hours
    """
    try:
        # Convert comma-separated string to list
        sites = [site.strip() for site in site_name.split(",")]
        
        logger.info(f"Scraping jobs: sites={sites}, term={search_term}, location={location}")
        
        jobs = scrape_jobs(
            site_name=sites,
            search_term=search_term,
            location=location,
            results_wanted=min(results_wanted, settings.MAX_RESULTS),
            hours_old=hours_old
        )

        # Handle NaN values
        jobs = jobs.where(pd.notnull(jobs), None)
        
        logger.info(f"Successfully scraped {len(jobs)} jobs")

        return JobScraperResponse(
            success=True,
            count=len(jobs),
            jobs=jobs.to_dict(orient="records")
        )
    except Exception as e:
        logger.error(f"Job scraping error: {str(e)}")
        return JobScraperResponse(
            success=False,
            count=0,
            jobs=[],
            error=str(e)
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT, reload=settings.RELOAD)
