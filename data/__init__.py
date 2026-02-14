"""
Data modules for role requirements and resources
"""

from .role_requirements import ROLE_DATABASE, get_all_roles
from .resource_database import RESOURCE_DATABASE, get_resources_for_skill

__all__ = [
    'ROLE_DATABASE',
    'get_all_roles',
    'RESOURCE_DATABASE',
    'get_resources_for_skill'
]