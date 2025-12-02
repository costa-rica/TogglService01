"""
Toggl API client for fetching projects and time entries.
"""

import requests
from datetime import datetime, timedelta
from typing import List, Dict, Optional


class TogglClient:
    """Client for interacting with Toggl Track API v9."""

    BASE_URL = "https://api.track.toggl.com/api/v9"

    def __init__(self, email: str, password: str):
        """
        Initialize Toggl client with credentials.

        Args:
            email: Toggl account email
            password: Toggl account password
        """
        self.auth = (email, password)
        self.session = requests.Session()
        self.session.auth = self.auth

    def get_workspace_id(self) -> int:
        """
        Fetch the workspace ID from user's account.

        Returns:
            Workspace ID

        Raises:
            Exception: If API request fails or no workspaces found
        """
        url = f"{self.BASE_URL}/me"
        response = self.session.get(url)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch user info: {response.status_code} - {response.text}")

        data = response.json()

        # Get the default workspace ID
        if 'default_workspace_id' in data and data['default_workspace_id']:
            return data['default_workspace_id']

        raise Exception("No workspace found for this account")

    def get_projects(self, workspace_id: int) -> List[Dict]:
        """
        Fetch all projects for a workspace.

        Args:
            workspace_id: Toggl workspace ID

        Returns:
            List of project dictionaries

        Raises:
            Exception: If API request fails
        """
        url = f"{self.BASE_URL}/workspaces/{workspace_id}/projects"
        response = self.session.get(url)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch projects: {response.status_code} - {response.text}")

        projects = response.json()
        return projects if projects else []

    def get_time_entries(self, start_date: str, end_date: str) -> List[Dict]:
        """
        Fetch time entries between start_date and end_date.

        Args:
            start_date: Start date in ISO format (YYYY-MM-DD)
            end_date: End date in ISO format (YYYY-MM-DD)

        Returns:
            List of time entry dictionaries

        Raises:
            Exception: If API request fails
        """
        url = f"{self.BASE_URL}/me/time_entries"
        params = {
            'start_date': start_date,
            'end_date': end_date
        }

        response = self.session.get(url, params=params)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch time entries: {response.status_code} - {response.text}")

        time_entries = response.json()
        return time_entries if time_entries else []

    def get_last_7_days_time_entries(self) -> List[Dict]:
        """
        Fetch time entries for the last 7 days.

        Returns:
            List of time entry dictionaries
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)

        # Format dates as ISO strings
        start_date_str = start_date.strftime('%Y-%m-%d')
        end_date_str = end_date.strftime('%Y-%m-%d')

        return self.get_time_entries(start_date_str, end_date_str)
