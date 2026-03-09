"""Pydantic models for request/response validation"""
from pydantic import BaseModel, Field
from typing import List, Optional


class ResumeData(BaseModel):
    """Structured resume data model"""
    full_text: str = Field(..., description="Complete extracted text from resume")
    name: str = Field(..., description="Candidate's full name")
    email: str = Field(..., description="Candidate's email address")
    phone: str = Field(default="", description="Candidate's phone number")
    location: str = Field(default="", description="Candidate's location")
    current_title: str = Field(..., description="Current or most recent job title")
    summary: str = Field(default="", description="Professional summary or objective")
    skills: List[str] = Field(default_factory=list, description="List of technical skills")
    experience_years: int = Field(default=0, ge=0, description="Years of professional experience")
    companies: List[str] = Field(default_factory=list, description="List of companies worked at")
    education: str = Field(default="", description="Education details")
    linkedin: Optional[str] = Field(default="", description="LinkedIn profile URL")
    github: Optional[str] = Field(default="", description="GitHub profile URL")

    class Config:
        json_schema_extra = {
            "example": {
                "full_text": "John Doe\nSoftware Engineer...",
                "name": "John Doe",
                "email": "john.doe@example.com",
                "phone": "+1-234-567-8900",
                "location": "San Francisco, CA",
                "current_title": "Senior Software Engineer",
                "summary": "Experienced software engineer with 5 years...",
                "skills": ["Python", "React", "AWS", "Docker"],
                "experience_years": 5,
                "companies": ["Tech Corp", "Startup Inc"],
                "education": "BS Computer Science, MIT",
                "linkedin": "linkedin.com/in/johndoe",
                "github": "github.com/johndoe"
            }
        }


class DupCheckRequest(BaseModel):
    """Request model for duplicate job checking"""
    job_url: str = Field(..., description="Job posting URL to check")
    spreadsheet_id: str = Field(..., description="Google Sheets spreadsheet ID")

    class Config:
        json_schema_extra = {
            "example": {
                "job_url": "https://linkedin.com/jobs/view/123456",
                "spreadsheet_id": "1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms"
            }
        }


class DupCheckResponse(BaseModel):
    """Response model for duplicate checking"""
    is_duplicate: bool = Field(..., description="Whether the job URL already exists")


class JobScraperResponse(BaseModel):
    """Response model for job scraping"""
    success: bool = Field(..., description="Whether the scraping was successful")
    count: int = Field(default=0, ge=0, description="Number of jobs found")
    jobs: List[dict] = Field(default_factory=list, description="List of job postings")
    error: Optional[str] = Field(default=None, description="Error message if failed")


class HealthCheckResponse(BaseModel):
    """Health check response model"""
    status: str = Field(..., description="Service health status")
    service: str = Field(..., description="Service name")
