"""
Role Analysis Agent
Analyzes job market requirements for target roles
"""

from data.role_requirements import ROLE_DATABASE

def get_dream_role_requirements(role_title):
    """
    Get requirements for a specific job role
    
    Args:
        role_title (str): Job role name (e.g., "AI Engineer")
    
    Returns:
        dict: Role requirements including skills, salary, demand
    """
    
    # Normalize the role title
    role_title_normalized = role_title.strip()
    
    # Get from database
    role_data = ROLE_DATABASE.get(role_title_normalized)
    
    if role_data is None:
        # Default to Software Engineer if role not found
        print(f"Warning: Role '{role_title}' not found. Using Software Engineer as default.")
        role_data = ROLE_DATABASE.get("Software Engineer")
    
    return role_data


def get_all_available_roles():
    """
    Get list of all available roles in the database
    
    Returns:
        list: List of role names
    """
    return list(ROLE_DATABASE.keys())


def compare_roles(role1, role2):
    """
    Compare requirements between two roles
    
    Args:
        role1 (str): First role name
        role2 (str): Second role name
    
    Returns:
        dict: Comparison data
    """
    req1 = get_dream_role_requirements(role1)
    req2 = get_dream_role_requirements(role2)
    
    common_skills = set(req1['required_technical']) & set(req2['required_technical'])
    unique_to_role1 = set(req1['required_technical']) - set(req2['required_technical'])
    unique_to_role2 = set(req2['required_technical']) - set(req1['required_technical'])
    
    return {
        "common_skills": list(common_skills),
        "unique_to_" + role1: list(unique_to_role1),
        "unique_to_" + role2: list(unique_to_role2)
    }