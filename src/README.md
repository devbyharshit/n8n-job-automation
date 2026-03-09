# Job Automation API

**Unified FastAPI service** combining resume parsing and job scraping functionality.

## Features

### 📄 Resume Parser
- Extract structured data from PDF resumes
- Parse name, email, phone, location, skills, experience, education
- LinkedIn and GitHub profile extraction
- Company history and years of experience calculation

### 🔍 Job Scraper
- Scrape jobs from multiple sites: LinkedIn, Indeed, Glassdoor, ZipRecruiter
- Filter by location, search term, and posting date
- Configurable result limits

### ✅ Duplicate Checker
- Check if job URLs already exist in Google Sheets
- Prevent duplicate job applications

## API Endpoints

### Health Check
```bash
GET /health
```

### Resume Parser
```bash
POST /parse-resume
Content-Type: multipart/form-data

# Example
curl -X POST http://localhost:8000/parse-resume \
  -F "file=@resume.pdf"
```

**Response:**
```json
{
  "full_text": "...",
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+1-555-123-4567",
  "location": "New York, USA",
  "current_title": "Senior Software Engineer",
  "summary": "Experienced engineer...",
  "skills": ["Python", "React", "AWS"],
  "experience_years": 5,
  "companies": ["Google", "Microsoft"],
  "education": "BS Computer Science",
  "linkedin": "linkedin.com/in/johndoe",
  "github": "github.com/johndoe"
}
```

### Job Scraper
```bash
GET /jobs?site_name=linkedin,indeed&search_term=python+developer&location=Remote&results_wanted=50&hours_old=72
```

**Response:**
```json
{
  "success": true,
  "count": 50,
  "jobs": [
    {
      "title": "Senior Python Developer",
      "company": "Tech Corp",
      "location": "Remote",
      "job_url": "https://...",
      "description": "...",
      "date_posted": "2025-03-07",
      "site": "linkedin"
    }
  ]
}
```

### Duplicate Checker
```bash
POST /check-duplicate
Content-Type: application/json

{
  "job_url": "https://linkedin.com/jobs/view/123",
  "spreadsheet_id": "YOUR_SPREADSHEET_ID"
}
```

**Response:**
```json
{
  "is_duplicate": false
}
```

## Local Development

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
python main.py

# Or use uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## Docker Deployment

### Build and Run

```bash
# Build the image
docker build -t job-automation-api:latest .

# Run the container
docker run -d -p 8000:8000 --name job-automation-api job-automation-api:latest

# Check logs
docker logs job-automation-api

# Stop and remove
docker stop job-automation-api
docker rm job-automation-api
```

### Using Docker Compose

This service is designed to work with the n8n job automation stack:

```bash
# From the project root directory
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs job-automation-api

# Rebuild after changes
docker-compose up -d --build job-automation-api
```

## Integration with n8n

### Resume Parser Integration

**n8n HTTP Request Node Configuration:**
```
Method: POST
URL: http://job-automation-api:8000/parse-resume
Body Type: Form-Data (Multipart)
Field Name: file
Field Type: Binary
Binary Field: data
```

### Job Scraper Integration

**n8n HTTP Request Node Configuration:**
```
Method: GET
URL: http://job-automation-api:8000/jobs
Query Parameters:
  - site_name: linkedin,indeed
  - search_term: {{ $json.search_term }}
  - location: Remote
  - results_wanted: 50
  - hours_old: 72
```

### Duplicate Checker Integration

**n8n HTTP Request Node Configuration:**
```
Method: POST
URL: http://job-automation-api:8000/check-duplicate
Body (JSON):
{
  "job_url": "{{ $json.job_url }}",
  "spreadsheet_id": "YOUR_SPREADSHEET_ID"
}
```

## Google Sheets Integration (Optional)

For the duplicate checker to work:

1. Create a Google Cloud Project
2. Enable Google Sheets API
3. Create Service Account credentials
4. Download JSON key as `credentials.json`
5. Place `credentials.json` in the same directory as `main.py`
6. Share your Google Sheet with the service account email

## Environment Variables

Create a `.env` file in the project root:

```env
# Optional: Add any custom configuration
LOG_LEVEL=INFO
```

## Testing

### Health Check
```bash
curl http://localhost:8000/health
```

### Test Resume Parser
```bash
curl -X POST http://localhost:8000/parse-resume \
  -F "file=@sample_resume.pdf"
```

### Test Job Scraper
```bash
curl "http://localhost:8000/jobs?site_name=indeed&search_term=software+engineer&location=Remote&results_wanted=10"
```

## Troubleshooting

### Port Already in Use
```bash
# Find and kill process using port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn main:app --host 0.0.0.0 --port 8001
```

### PDF Parsing Issues
- Ensure PDF is text-based (not scanned image)
- Check file size (recommended max 10MB)
- Verify PDF can be opened in a PDF reader

### Job Scraping Errors
- Check internet connectivity
- Verify site names are valid: linkedin, indeed, glassdoor, zip_recruiter
- Reduce results_wanted if timeouts occur

### Docker Build Failures
```bash
# Clear Docker cache and rebuild
docker-compose down
docker-compose build --no-cache job-automation-api
docker-compose up -d
```

## Architecture

This unified service consolidates:
- **Resume Parser** (previously on port 5001)
- **JobSpy API** (previously on port 8000)

Into a single FastAPI application running on port 8000, reducing resource usage and simplifying deployment.

## Dependencies

- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **pdfplumber**: PDF text extraction
- **python-jobspy**: Job scraping library
- **pandas**: Data manipulation
- **google-api-python-client**: Google Sheets integration (optional)

## License

MIT

## Support

For issues or questions:
1. Check the logs: `docker logs job-automation-api`
2. Verify all dependencies are installed
3. Test endpoints using the interactive docs at `/docs`
4. Ensure network connectivity between services
