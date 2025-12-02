"""
Data processing functions for time entries.
"""

from typing import List, Dict
from collections import defaultdict


def create_project_map(projects: List[Dict]) -> Dict[int, str]:
    """
    Create a mapping of project IDs to project names.

    Args:
        projects: List of project dictionaries from Toggl API

    Returns:
        Dictionary mapping project_id to project_name
    """
    project_map = {}
    for project in projects:
        project_id = project.get('id')
        project_name = project.get('name', 'Unknown Project')
        if project_id:
            project_map[project_id] = project_name
    return project_map


def sum_time_by_project(time_entries: List[Dict], project_map: Dict[int, str]) -> List[Dict[str, any]]:
    """
    Sum time entries by project and convert to hours.

    Args:
        time_entries: List of time entry dictionaries from Toggl API
        project_map: Dictionary mapping project_id to project_name

    Returns:
        List of dictionaries with project_name and total_hours
    """
    # Dictionary to accumulate time per project ID
    project_time = defaultdict(int)

    for entry in time_entries:
        project_id = entry.get('project_id') or entry.get('pid')
        duration = entry.get('duration', 0)

        # Only count positive durations (negative means timer is running)
        if duration > 0 and project_id:
            project_time[project_id] += duration

    # Convert to list of dicts with project names and hours
    results = []
    for project_id, total_seconds in project_time.items():
        project_name = project_map.get(project_id, f'Unknown Project (ID: {project_id})')
        total_hours = total_seconds / 3600  # Convert seconds to hours

        results.append({
            'project_name': project_name,
            'total_hours': round(total_hours, 2)
        })

    # Sort by total hours descending
    results.sort(key=lambda x: x['total_hours'], reverse=True)

    return results
