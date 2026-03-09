# Resume Parser FastAPI Service

A production-ready FastAPI microservice for parsing PDF resumes and extracting structured information. Designed to integrate seamlessly with n8n job automation workflows.

## Features

- **PDF Resume Parsing**: Extracts text from PDF files using pdfplumber
- **Intelligent Data Extraction**:
  - Personal Information: Name, Email, Phone, Location
  - Professional Details: Current Title, Summary, Years of Experience
  - Technical Skills: Comprehensive skill detection (Frontend, Backend, DevOps, Testing, etc.)
  - Work History: Company names and employment timeline
  - Education: Degree and institution information
  - Social Profiles: LinkedIn and GitHub URLs
- **Google Sheets Integration**: Duplicate job URL checking
- **CORS Enabled**: Ready for n8n HTTP Request nodes
- **Health Check Endpoints**: For monitoring and container orchestration
- **Comprehensive Error Handling**: Detailed error messages and logging

## Installation

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
python resume_parser.py

# Or using uvicorn directly
uvicorn resume_parser:app --host 0.0.0.0 --port 5001 --reload
```

### Docker Deployment

```bash
# Build the image
docker build -t resume-parser:latest .

# Run the container
docker run -d -p 5001:5001 --name resume-parser resume-parser:latest
```

## API Endpoints

### 1. Parse Resume

**Endpoint**: `POST /parse-resume`

**Description**: Upload a PDF resume and extract structured information

**Request**:
- Method: POST
- Content-Type: multipart/form-data
- Body: PDF file (field name: `file`)

**Response**:
```json
{
  "full_text": "Complete resume text...",
  "name": "Harshit Anand",
  "email": "harshitanand283@gmail.com",
  "phone": "+91956-090-7202",
  "location": "New Delhi, India",
  "current_title": "Senior Experience Engineer",
  "summary": "Experienced Full Stack Engineer with 5 years...",
  "skills": [
    "React", "ReactJs", "TypeScript", "Node.js", "NextJs",
    "Redux", "MongoDB", "Docker", "AWS", "Jest"
  ],
  "experience_years": 5,
  "companies": [
    "PUBLICIS SAPIENT",
    "PRACTICE BY NUMBERS",
    "RAPIPAY FINTECH"
  ],
  "education": "IIITD (Indraprastha Institute of Information Technology) Bachelor of Technology in Computer Science & Engineering",
  "linkedin": "linkedin.com/in/devbyharshit",
  "github": "github.com/devbyharshit"
}
```

### 2. Check Duplicate Job URL

**Endpoint**: `POST /check-duplicate`

**Description**: Check if a job URL already exists in Google Sheets

**Request**:
```json
{
  "job_url": "https://example.com/job/123",
  "spreadsheet_id": "YOUR_SPREADSHEET_ID"
}
```

**Response**:
```json
{
  "is_duplicate": false
}
```

**Note**: Requires `credentials.json` file with Google Sheets API access.

### 3. Health Check

**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "healthy",
  "service": "resume-parser"
}
```

### 4. Root Endpoint

**Endpoint**: `GET /`

**Response**:
```json
{
  "service": "Resume Parser API",
  "status": "running",
  "version": "1.0.0",
  "endpoints": {
    "parse_resume": "/parse-resume",
    "check_duplicate": "/check-duplicate",
    "health": "/health"
  }
}
```

## n8n Integration

### Node Configuration: HTTP Request

**Parse Resume**:
```
Method:       POST
URL:          http://localhost:5001/parse-resume
Body Type:    Form-Data (Multipart)
Field Name:   file
Field Type:   Binary
Binary Field: data
```

**Check Duplicate**:
```
Method:    POST
URL:       http://localhost:5001/check-duplicate
Body Type: JSON
Body:
{
  "job_url": "{{ $json.job_url }}",
  "spreadsheet_id": "YOUR_SPREADSHEET_ID"
}
```

## Google Sheets Setup (for Duplicate Checking)

1. Create a Google Cloud Project
2. Enable Google Sheets API
3. Create a Service Account
4. Download credentials as `credentials.json`
5. Place `credentials.json` in the same directory as `resume_parser.py`
6. Share your Google Sheet with the service account email

## Skill Detection

The parser detects 100+ technical skills across categories:

- **Frontend**: React, Angular, Vue, Next.js, TypeScript, Redux, Tailwind, etc.
- **Backend**: Node.js, Python, Java, Go, Django, FastAPI, Spring Boot, etc.
- **Databases**: MongoDB, PostgreSQL, MySQL, Redis, Firebase, etc.
- **Cloud & DevOps**: AWS, Azure, GCP, Docker, Kubernetes, Terraform, etc.
- **Testing**: Jest, Cypress, Selenium, JUnit, Mockito, etc.
- **Tools**: Git, Jira, Postman, CI/CD, Microservices, etc.

## Resume Format Support

Optimized for:
- Standard professional resumes
- Tech industry formats
- Single or multi-page PDFs
- Various section naming conventions (Summary/Objective, Experience/Work History, etc.)

## Error Handling

- **400 Bad Request**: Invalid file type (non-PDF)
- **422 Unprocessable Entity**: PDF extraction failed or empty content
- **500 Internal Server Error**: Unexpected errors with detailed messages

## Logging

All operations are logged with INFO level:
- File processing details
- Extraction statistics
- Parsing results
- Error traces

## Testing

### Using cURL

```bash
# Health check
curl http://localhost:5001/health

# Parse resume
curl -X POST http://localhost:5001/parse-resume \
  -F "file=@/path/to/resume.pdf"

# Check duplicate
curl -X POST http://localhost:5001/check-duplicate \
  -H "Content-Type: application/json" \
  -d '{"job_url": "https://example.com/job", "spreadsheet_id": "YOUR_ID"}'
```

### Using Python

```python
import requests

# Parse resume
with open('resume.pdf', 'rb') as f:
    response = requests.post(
        'http://localhost:5001/parse-resume',
        files={'file': f}
    )
    data = response.json()
    print(f"Name: {data['name']}")
    print(f"Skills: {', '.join(data['skills'])}")
```

## Production Deployment

### Environment Variables

```bash
export LOG_LEVEL=INFO
export PORT=5001
export GOOGLE_CREDENTIALS_PATH=/path/to/credentials.json
```

### Docker Compose Integration

See the main `docker-compose.yml` for integration with n8n workflow:

```yaml
resume-parser:
  build: ./resume-parser
  ports:
    - "5001:5001"
  volumes:
    - ./credentials.json:/app/credentials.json:ro
  environment:
    - LOG_LEVEL=INFO
```

## Performance

- **Average parsing time**: 1-3 seconds per resume
- **Supported file size**: Up to 10MB PDFs
- **Concurrent requests**: Handles multiple simultaneous uploads
- **Memory efficient**: Streams file processing

## Limitations

- Only PDF format supported (not DOCX, TXT, etc.)
- Text-based PDFs only (scanned images require OCR)
- English language resumes (other languages may have reduced accuracy)
- Duplicate checking requires Google Sheets API setup

## Future Enhancements

- [ ] DOCX format support
- [ ] OCR for scanned PDFs
- [ ] Multi-language support
- [ ] Resume scoring/ranking
- [ ] Custom skill keyword configuration
- [ ] Batch processing endpoint
- [ ] Resume validation and suggestions

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
1. Check the logs for detailed error messages
2. Verify PDF file is text-based (not scanned image)
3. Ensure all dependencies are installed
4. Test with the health check endpoint first

## Version History

- **1.0.0** (2025-03-07): Initial release
  - PDF resume parsing
  - Comprehensive skill extraction
  - Google Sheets duplicate checking
  - n8n integration support
