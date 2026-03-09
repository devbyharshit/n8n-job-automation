"""Utility functions for parsing resume text"""
import re
from typing import List
from src.config import settings


def extract_name(text: str) -> str:
    """Extract name from resume - typically the first line"""
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if lines:
        name = lines[0]
        name = re.sub(r'^(Resume|CV|Curriculum Vitae)\s*:?\s*', '', name, flags=re.I)
        return name.strip()
    return ""


def extract_email(text: str) -> str:
    """Extract email address from resume"""
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    matches = re.findall(email_pattern, text)
    return matches[0] if matches else ""


def extract_phone(text: str) -> str:
    """Extract phone number from resume"""
    phone_patterns = [
        r'\+?\d{1,3}[-\s]?\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}',
        r'\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}',
        r'\d{10}',
    ]
    
    for pattern in phone_patterns:
        matches = re.findall(pattern, text)
        if matches:
            return matches[0].strip()
    return ""


def extract_location(text: str) -> str:
    """Extract location from resume"""
    location_pattern = r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*,\s*[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)'
    matches = re.findall(location_pattern, text[:500])
    
    if matches:
        for loc in matches:
            if not any(word in loc for word in ['Bachelor', 'Master', 'Technology', 'Engineering', 'Science']):
                return loc
    return ""


def extract_linkedin(text: str) -> str:
    """Extract LinkedIn profile URL"""
    linkedin_pattern = r'(?:linkedin\.com/in/|linkedin:?\s*)([a-zA-Z0-9-]+)'
    matches = re.findall(linkedin_pattern, text, re.I)
    if matches:
        return f"linkedin.com/in/{matches[0]}"
    return ""


def extract_github(text: str) -> str:
    """Extract GitHub profile URL"""
    github_pattern = r'(?:github\.com/|github:?\s*)([a-zA-Z0-9-]+)'
    matches = re.findall(github_pattern, text, re.I)
    if matches:
        return f"github.com/{matches[0]}"
    return ""


def extract_summary(text: str) -> str:
    """Extract professional summary/objective"""
    summary_patterns = [
        r'Summary\s*[:\n]([\s\S]{50,500}?)(?:Education|Experience|Skills|Projects)',
        r'Objective\s*[:\n]([\s\S]{50,500}?)(?:Education|Experience|Skills|Projects)',
        r'Professional Summary\s*[:\n]([\s\S]{50,500}?)(?:Education|Experience|Skills|Projects)',
    ]
    
    for pattern in summary_patterns:
        match = re.search(pattern, text, re.I)
        if match:
            summary = match.group(1).strip()
            summary = re.sub(r'\s+', ' ', summary)
            return summary[:settings.SUMMARY_MAX_LENGTH]
    
    return ""


def extract_current_title(text: str) -> str:
    """Extract current job title from resume"""
    titles = [
        "Senior Experience Engineer", "Senior Software Engineer", "Staff Engineer",
        "Principal Engineer", "Lead Engineer", "Software Engineer",
        "Full Stack Engineer", "Frontend Developer", "Backend Developer",
        "Full Stack Developer", "Software Developer", "Web Developer",
        "DevOps Engineer", "Data Scientist", "ML Engineer", "Machine Learning Engineer",
        "Data Engineer", "Product Manager", "Technical Lead", "Engineering Manager",
        "Solutions Architect", "Cloud Engineer", "Mobile Developer", "QA Engineer",
        "Test Engineer", "Security Engineer", "Site Reliability Engineer", "SRE"
    ]
    
    search_text = text[:1000]
    
    for title in sorted(titles, key=len, reverse=True):
        if title.lower() in search_text.lower():
            return title
    
    title_pattern = r'(?:^|\n)([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,4})\s*\|'
    matches = re.findall(title_pattern, text[:1000])
    if matches:
        return matches[0]
    
    return "Software Engineer"


def extract_skills(text: str) -> List[str]:
    """Extract technical skills from resume"""
    skill_keywords = [
        # Frontend
        "React", "ReactJs", "React.js", "Angular", "Vue", "VueJs", "Vue.js",
        "Next.js", "NextJs", "Svelte", "TypeScript", "JavaScript", "HTML", "CSS",
        "Redux", "MobX", "Tailwind", "Bootstrap", "Material-UI", "MUI",
        "Webpack", "Vite", "Storybook", "Formik", "TanStack Query",
        
        # Backend
        "Node.js", "NodeJs", "Express", "NestJS", "FastAPI", "Django", "Flask",
        "Spring Boot", "Java", "Python", "Go", "Golang", "Rust", "C++", "C#",
        "Ruby on Rails", "PHP", "Laravel",
        
        # Databases
        "MongoDB", "PostgreSQL", "MySQL", "Redis", "Elasticsearch", "DynamoDB",
        "Cassandra", "SQL", "NoSQL", "GraphQL", "Firebase",
        
        # Cloud & DevOps
        "AWS", "Azure", "GCP", "Google Cloud", "Docker", "Kubernetes", "K8s",
        "Jenkins", "GitLab CI", "GitHub Actions", "CircleCI", "Terraform",
        "Ansible", "Nginx", "Apache",
        
        # Testing
        "Jest", "Mocha", "Chai", "Cypress", "Selenium", "Playwright",
        "JUnit", "TestNG", "Mockito", "RTL", "React Testing Library",
        
        # Tools & Others
        "Git", "Jira", "Confluence", "Postman", "REST API", "RESTful",
        "Microservices", "Agile", "Scrum", "CI/CD", "Machine Learning",
        "Data Analysis", "Pandas", "NumPy", "TensorFlow", "PyTorch",
        "Kafka", "RabbitMQ", "gRPC", "OAuth", "SSO", "Lodash", "RxJS"
    ]
    
    found_skills = []
    text_lower = text.lower()
    
    for skill in skill_keywords:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_skills = []
    for skill in found_skills:
        skill_lower = skill.lower()
        if skill_lower not in seen:
            seen.add(skill_lower)
            unique_skills.append(skill)
    
    return unique_skills


def extract_experience_years(text: str) -> int:
    """Extract years of experience from resume"""
    patterns = [
        r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
        r'experience\s*(?:of\s*)?(\d+)\+?\s*years?',
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text, re.I)
        if matches:
            return int(matches[0])
    
    # Calculate from work history dates
    date_pattern = r'(\w+\s*\d{4})\s*(?:–|-)\s*(\w+\s*\d{4}|current|present)'
    date_matches = re.findall(date_pattern, text, re.I)
    
    if date_matches:
        total_months = 0
        current_year = 2025
        
        for start_date, end_date in date_matches:
            start_year = int(re.search(r'\d{4}', start_date).group())
            
            if 'current' in end_date.lower() or 'present' in end_date.lower():
                end_year = current_year
            else:
                end_year_match = re.search(r'\d{4}', end_date)
                end_year = int(end_year_match.group()) if end_year_match else current_year
            
            total_months += (end_year - start_year) * 12
        
        return max(1, total_months // 12)
    
    return 0


def extract_companies(text: str) -> List[str]:
    """Extract company names from work experience"""
    company_pattern = r'\n([A-Z][A-Z\s&]+)\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|\d{4})'
    matches = re.findall(company_pattern, text)
    
    companies = []
    for company in matches:
        company = company.strip()
        if len(company) > 3 and company not in ['EXPERIENCE', 'EDUCATION', 'PROJECTS', 'SKILLS']:
            companies.append(company)
    
    return companies[:settings.MAX_COMPANIES]


def extract_education(text: str) -> str:
    """Extract education information"""
    edu_pattern = r'Education\s*[:\n]([\s\S]{50,500}?)(?:Experience|Skills|Projects|$)'
    match = re.search(edu_pattern, text, re.I)
    
    if match:
        education = match.group(1).strip()
        education = re.sub(r'\s+', ' ', education)
        return education[:settings.EDUCATION_MAX_LENGTH]
    
    degree_patterns = [
        r'(Bachelor[\s\S]{0,100}(?:Computer Science|Engineering|Technology))',
        r'(Master[\s\S]{0,100}(?:Computer Science|Engineering|Technology))',
        r'(B\.?Tech[\s\S]{0,100})',
        r'(M\.?Tech[\s\S]{0,100})',
    ]
    
    for pattern in degree_patterns:
        match = re.search(pattern, text, re.I)
        if match:
            return match.group(1).strip()
    
    return ""
