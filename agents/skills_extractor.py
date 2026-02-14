"""
Skills Extraction Agent
Parses resume/profile and extracts structured skill data
"""

import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def extract_skills_from_text(resume_text):
    """
    Extract skills using Gemini AI
    
    Args:
        resume_text (str): Raw resume or LinkedIn summary text
    
    Returns:
        dict: Structured skills data
    """
    model = genai.GenerativeModel('gemini-1.5-flash')    
    prompt = f"""You are a career analysis AI. Extract skills from this resume.

RESUME TEXT:
{resume_text}

INSTRUCTIONS:
1. Find ALL technical skills mentioned (programming languages, frameworks, tools)
2. Find ALL soft skills mentioned (teamwork, communication, etc.)
3. Find ALL projects with descriptions
4. Estimate years of experience from the text
5. Find education information

EXAMPLE OUTPUT:
{{
  "technical_skills": ["JavaScript", "React", "Python", "SQL"],
  "non_technical_skills": ["Communication", "Leadership"],
  "projects": [
    {{"name": "E-commerce Website", "description": "Built with React and Node.js"}}
  ],
  "experience_years": 2,
  "experience_level": "Junior",
  "education": ["Bachelor in Computer Science"]
}}

NOW ANALYZE THE RESUME ABOVE.

CRITICAL RULES:
- Look for skills after "Technical Skills:", "Skills:", or mentioned in project descriptions
- Look for soft skills after "Soft Skills:" or mentioned in the text
- If you find "2 years of experience", set experience_years to 2
- Return ONLY valid JSON, no markdown, no code blocks, no explanations

YOUR JSON RESPONSE:
"""
    
    try:
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        print(f"DEBUG - Gemini Response: {response_text[:500]}")  # Debug output
        
        # Clean up markdown code blocks if present
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "").replace("```", "").strip()
        elif response_text.startswith("```"):
            response_text = response_text.replace("```", "").strip()
        
        # Try to parse JSON
        skills_data = json.loads(response_text)
        
        # Validate that we got some data
        if not skills_data.get('technical_skills') and not skills_data.get('non_technical_skills'):
            print("WARNING: No skills extracted, using fallback parser")
            return _fallback_skill_extraction(resume_text)
        
        return skills_data
    
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
        print(f"Response was: {response_text}")
        return _fallback_skill_extraction(resume_text)
    
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return _fallback_skill_extraction(resume_text)

def extract_skills_from_github(github_username):
    """
    Future enhancement: Extract skills from GitHub profile
    For now, returns mock data
    """
    return {
        "technical_skills": ["Python", "JavaScript", "Git"],
        "projects": [
            {"name": "Web Scraper", "description": "Built with Python"},
            {"name": "Todo App", "description": "React + Node.js"}
        ],
        "contribution_frequency": "Active"
    }
def _fallback_skill_extraction(resume_text):
    """
    Simple regex-based fallback when AI fails
    """
    import re
    
    # Common technical skills
    tech_keywords = [
        'Python', 'JavaScript', 'Java', 'C++', 'React', 'Node.js', 'Express',
        'HTML', 'CSS', 'SQL', 'Git', 'Docker', 'AWS', 'Flask', 'Django',
        'TypeScript', 'Vue', 'Angular', 'MongoDB', 'PostgreSQL', 'Redis',
        'PyTorch', 'TensorFlow', 'Machine Learning', 'ML', 'AI', 'API'
    ]
    
    # Common soft skills
    soft_keywords = [
        'Communication', 'Leadership', 'Teamwork', 'Team work', 'Collaboration',
        'Problem Solving', 'Problem-Solving', 'Critical Thinking', 'Analytical',
        'Time Management', 'Adaptability', 'Creativity', 'Initiative'
    ]
    
    found_tech = []
    found_soft = []
    
    # Search for technical skills
    for skill in tech_keywords:
        if re.search(r'\b' + re.escape(skill) + r'\b', resume_text, re.IGNORECASE):
            found_tech.append(skill)
    
    # Search for soft skills
    for skill in soft_keywords:
        if re.search(r'\b' + re.escape(skill) + r'\b', resume_text, re.IGNORECASE):
            found_soft.append(skill)
    
    # Extract experience years
    experience_match = re.search(r'(\d+)\+?\s+years?\s+of\s+experience', resume_text, re.IGNORECASE)
    experience_years = int(experience_match.group(1)) if experience_match else 1
    
    # Determine level
    if experience_years >= 6:
        level = "Senior"
    elif experience_years >= 3:
        level = "Mid-Level"
    else:
        level = "Junior"
    
    # Extract education
    education = []
    if re.search(r'Bachelor|B\.S\.|BS|B\.A\.', resume_text, re.IGNORECASE):
        education.append("Bachelor's Degree")
    if re.search(r'Master|M\.S\.|MS|M\.A\.', resume_text, re.IGNORECASE):
        education.append("Master's Degree")
    
    # Extract projects (simple approach)
    projects = []
    project_pattern = r'-\s*([^-\n]+(?:website|app|dashboard|project|system|tool)[^-\n]*)'
    project_matches = re.findall(project_pattern, resume_text, re.IGNORECASE)
    
    for match in project_matches[:5]:  # Limit to 5 projects
        projects.append({
            "name": match.strip()[:50],
            "description": match.strip()
        })
    
    return {
        "technical_skills": list(set(found_tech)),  # Remove duplicates
        "non_technical_skills": list(set(found_soft)),
        "projects": projects,
        "experience_years": experience_years,
        "experience_level": level,
        "education": education if education else ["Not specified"]
    }