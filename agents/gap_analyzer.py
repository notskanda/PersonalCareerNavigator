"""
Gap Analysis Agent - CORE REASONING ENGINE
Multi-step analysis to identify and prioritize skill gaps
"""

import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_skill_gaps(user_skills, role_requirements):
    """
    Perform multi-step reasoning to analyze skill gaps
    
    This is the CORE AGENTIC COMPONENT that demonstrates:
    - Multi-step reasoning
    - Autonomous prioritization
    - Context-aware analysis
    
    Args:
        user_skills (dict): User's current skills from skills_extractor
        role_requirements (dict): Target role requirements from role_analyzer
    
    Returns:
        dict: Detailed gap analysis with priorities and learning paths
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""You are an expert career coach AI performing MULTI-STEP REASONING to analyze skill gaps.

USER'S CURRENT PROFILE:
- Technical Skills: {user_skills.get('technical_skills', [])}
- Non-Technical Skills: {user_skills.get('non_technical_skills', [])}
- Experience Level: {user_skills.get('experience_level', 'Unknown')}
- Years of Experience: {user_skills.get('experience_years', 0)}

TARGET ROLE REQUIREMENTS:
- Required Technical Skills: {role_requirements.get('required_technical', [])}
- Required Soft Skills: {role_requirements.get('required_soft', [])}
- Nice-to-Have Skills: {role_requirements.get('nice_to_have', [])}
- Market Demand: {role_requirements.get('market_demand', 'Unknown')}

PERFORM THE FOLLOWING MULTI-STEP ANALYSIS:

**STEP 1: GAP IDENTIFICATION**
- Compare user's skills vs required skills
- List missing critical skills
- List missing nice-to-have skills
- Identify skills user has that exceed requirements (strengths)

**STEP 2: PRIORITY CATEGORIZATION**
Categorize each gap as:
- CRITICAL: Must-have for the role, blocks job applications
- IMPORTANT: Needed for most positions, strong competitive advantage
- NICE_TO_HAVE: Helps differentiate, but not mandatory

**STEP 3: LEARNING TIME ESTIMATION**
For each gap, estimate learning time based on:
- User's experience level
- Skill complexity
- Availability of learning resources
- Provide estimates in days (1-30 day range)

**STEP 4: PREREQUISITE ANALYSIS**
- Identify which gaps require other skills first (prerequisites)
- Create a logical learning sequence
- Flag any circular dependencies

**STEP 5: IMPACT ASSESSMENT**
For each skill gap, assess:
- Career impact (1-10 scale)
- Salary impact (Low/Medium/High)
- Time to competency (Fast/Medium/Slow)

RETURN ONLY VALID JSON (no markdown, no code blocks):

{{
  "critical_gaps": [
    {{
      "skill": "Skill Name",
      "category": "technical",
      "priority": "CRITICAL",
      "estimated_learning_days": 10,
      "prerequisites": ["Prerequisite skill"],
      "career_impact": 9,
      "salary_impact": "High",
      "reasoning": "Why this is critical"
    }}
  ],
  "important_gaps": [],
  "nice_to_have_gaps": [],
  "strengths": ["Skills user already has that are valuable"],
  "recommended_learning_sequence": ["Skill 1", "Skill 2", "Skill 3"],
  "total_estimated_days": 30,
  "readiness_score": 45
}}

The readiness_score should be 0-100, where 100 means fully qualified for the role.
"""
    
    try:
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Clean up response
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "").replace("```", "").strip()
        elif response_text.startswith("```"):
            response_text = response_text.replace("```", "").strip()
        
        gap_analysis = json.loads(response_text)
        return gap_analysis
    
    except json.JSONDecodeError as e:
        print(f"Error parsing gap analysis: {e}")
        print(f"Response: {response_text}")
        return {
            "critical_gaps": [],
            "important_gaps": [],
            "nice_to_have_gaps": [],
            "strengths": [],
            "recommended_learning_sequence": [],
            "total_estimated_days": 30,
            "readiness_score": 0
        }
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return {
            "critical_gaps": [],
            "important_gaps": [],
            "nice_to_have_gaps": [],
            "strengths": [],
            "recommended_learning_sequence": [],
            "total_estimated_days": 30,
            "readiness_score": 0
        }


def get_quick_wins(gap_analysis):
    """
    Identify "quick win" skills - high impact, low learning time
    
    Args:
        gap_analysis (dict): Output from analyze_skill_gaps
    
    Returns:
        list: Skills that can be learned quickly with high impact
    """
    quick_wins = []
    
    all_gaps = (gap_analysis.get('critical_gaps', []) + 
                gap_analysis.get('important_gaps', []))
    
    for gap in all_gaps:
        if gap.get('estimated_learning_days', 999) <= 5 and gap.get('career_impact', 0) >= 7:
            quick_wins.append(gap)
    
    return sorted(quick_wins, key=lambda x: x.get('career_impact', 0), reverse=True)