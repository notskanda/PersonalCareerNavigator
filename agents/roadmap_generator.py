"""
Roadmap Generation Agent
Creates adaptive 30-day learning plans with curated resources
"""

import google.generativeai as genai
import os
import json
from dotenv import load_dotenv
from data.resource_database import get_resources_for_skill

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_30day_plan(gap_analysis, user_profile):
    """
    Generate a personalized 30-day learning roadmap
    
    Args:
        gap_analysis (dict): Output from gap_analyzer
        user_profile (dict): User's skills and experience
    
    Returns:
        dict: Day-by-day learning plan with resources
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # Extract key information
    learning_sequence = gap_analysis.get('recommended_learning_sequence', [])
    critical_gaps = gap_analysis.get('critical_gaps', [])
    experience_level = user_profile.get('experience_level', 'Junior')
    
    prompt = f"""You are a learning path architect creating a 30-day roadmap for a {experience_level} developer.

SKILL GAPS TO ADDRESS:
{json.dumps(critical_gaps, indent=2)}

RECOMMENDED LEARNING SEQUENCE:
{learning_sequence}

USER EXPERIENCE LEVEL: {experience_level}

CREATE A 30-DAY LEARNING ROADMAP:

**Requirements:**
1. Each day should focus on 1-2 skills maximum
2. Balance theory (40%) and hands-on practice (60%)
3. Include specific, actionable tasks
4. Provide real resource names (YouTube channels, course names, documentation)
5. Set clear checkpoints to verify learning
6. Build progressively - later days build on earlier ones
7. Include mini-projects starting from Day 7

**Daily Structure:**
- Morning (2-3 hours): Theory & Tutorials
- Afternoon (2-3 hours): Hands-on Practice
- Evening (1 hour): Review & Checkpoint

**Project Milestones:**
- Day 10: First mini-project
- Day 20: Intermediate project
- Day 30: Capstone project showcasing multiple skills

RETURN ONLY VALID JSON (exactly 30 days, numbered 1-30):

{{
  "roadmap_title": "30-Day Path to [Role Name]",
  "total_days": 30,
  "estimated_hours_per_day": 6,
  "days": [
    {{
      "day_number": 1,
      "focus_skill": "Primary skill for the day",
      "learning_goal": "What you'll achieve today",
      "morning_session": {{
        "activity": "Specific task",
        "resources": ["Resource 1", "Resource 2"],
        "duration_minutes": 120
      }},
      "afternoon_session": {{
        "activity": "Hands-on task",
        "resources": ["Resource 1"],
        "duration_minutes": 180
      }},
      "checkpoint": "How to verify you learned it",
      "deliverable": "What to build/complete"
    }}
  ],
  "projects": [
    {{
      "day": 10,
      "name": "Project Name",
      "description": "What you'll build",
      "skills_applied": ["Skill 1", "Skill 2"]
    }}
  ],
  "adaptation_rules": [
    "If you complete a day early, move to next skill",
    "If struggling, add 1-2 days for that skill"
  ]
}}

Make this ACTIONABLE, not generic. Use real resource names. Must have exactly 30 days.
"""
    
    try:
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Clean response
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "").replace("```", "").strip()
        elif response_text.startswith("```"):
            response_text = response_text.replace("```", "").strip()
        
        roadmap = json.loads(response_text)
        
        # VALIDATION: Ensure exactly 30 unique days
        days = roadmap.get('days', [])
        
        # Remove duplicates and ensure day_numbers are 1-30
        seen_days = set()
        unique_days = []
        
        for day in days:
            day_num = day.get('day_number', 0)
            if day_num not in seen_days and 1 <= day_num <= 30:
                seen_days.add(day_num)
                unique_days.append(day)
        
        # If we have less than 30 days, fill in the gaps
        if len(unique_days) < 30:
            print(f"Warning: Only {len(unique_days)} days generated. Filling gaps...")
            # Use fallback for missing days
            fallback = _generate_fallback_roadmap(learning_sequence)
            
            # Merge unique_days with fallback
            for i in range(1, 31):
                if i not in seen_days:
                    # Find the corresponding day in fallback
                    fallback_day = next((d for d in fallback['days'] if d['day_number'] == i), None)
                    if fallback_day:
                        unique_days.append(fallback_day)
        
        # Sort by day number and take first 30
        unique_days = sorted(unique_days, key=lambda x: x.get('day_number', 0))[:30]
        roadmap['days'] = unique_days
        roadmap['total_days'] = len(unique_days)
        
        # Enhance with curated resources from our database
        roadmap = _enhance_with_curated_resources(roadmap)
        
        return roadmap
    
    except json.JSONDecodeError as e:
        print(f"Error parsing roadmap: {e}")
        print(f"Response: {response_text[:500] if 'response_text' in locals() else 'No response'}")
        # Use learning_sequence from the beginning of the function
        return _generate_fallback_roadmap(learning_sequence)
    
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        # Use learning_sequence from the beginning of the function
        return _generate_fallback_roadmap(learning_sequence)


def _enhance_with_curated_resources(roadmap):
    """
    Add curated resources from our database to the roadmap
    """
    for day in roadmap.get('days', []):
        skill = day.get('focus_skill', '')
        
        # Get resources from our database
        resources = get_resources_for_skill(skill)
        
        if resources:
            # Add to morning session if not already detailed
            if 'morning_session' in day and resources.get('courses'):
                day['morning_session']['curated_courses'] = resources['courses'][:2]
            
            # Add to afternoon session
            if 'afternoon_session' in day and resources.get('projects'):
                day['afternoon_session']['project_ideas'] = resources['projects'][:2]
            
            # Add documentation
            if resources.get('docs'):
                day['documentation_link'] = resources['docs']
    
    return roadmap


def _generate_fallback_roadmap(learning_sequence):
    """
    Generate a basic roadmap if AI generation fails
    """
    days = []
    
    # Ensure exactly 30 days
    for i in range(30):
        days.append({
            "day_number": i + 1,
            "focus_skill": learning_sequence[i % len(learning_sequence)] if learning_sequence else "General Development",
            "learning_goal": f"Master fundamentals of {learning_sequence[i % len(learning_sequence)] if learning_sequence else 'development'}",
            "checkpoint": "Complete practice exercises",
            "morning_session": {
                "activity": "Study and learn",
                "resources": ["Online tutorials"],
                "duration_minutes": 120
            },
            "afternoon_session": {
                "activity": "Practice exercises",
                "resources": ["Coding practice"],
                "duration_minutes": 180
            }
        })
    
    return {
        "roadmap_title": "30-Day Learning Path",
        "total_days": 30,
        "estimated_hours_per_day": 6,
        "days": days,
        "projects": [],
        "adaptation_rules": ["Adapt based on progress"]
    }


def simulate_adaptation(roadmap, completed_days):
    """
    Simulate how the roadmap adapts when user completes days early/late
    
    Args:
        roadmap (dict): Original roadmap
        completed_days (list): List of day numbers completed early
    
    Returns:
        dict: Adapted roadmap
    """
    adapted = roadmap.copy()
    
    days_saved = len([d for d in completed_days if d < 30])
    
    if days_saved > 0:
        # Reallocate saved time to advanced topics
        adapted['adaptation_note'] = f"User completed {days_saved} days ahead of schedule. Reallocating time to advanced topics."
        
        # Add bonus days for advanced skills
        for i in range(days_saved):
            adapted['days'].append({
                "day_number": 30 + i + 1,
                "focus_skill": "Advanced Topic",
                "learning_goal": "Deep dive into advanced concepts",
                "checkpoint": "Build advanced project"
            })
    
    return adapted