"""
Main entry point for Toggl Service.
Fetches projects and time entries from Toggl API, processes them, and outputs results.
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv

from toggl_client import TogglClient
from data_processor import create_project_map, sum_time_by_project
from output import print_results, write_to_csv


def main():
    """Main function to orchestrate the Toggl service workflow."""

    print("\n=== Toggl Time Entry Service ===\n")

    # Load environment variables from .env file
    load_dotenv()

    # Get credentials from environment
    toggl_email = os.getenv('TOGGL_EMAIL')
    toggl_password = os.getenv('TOGGL_PASSWORD')
    output_path = os.getenv('PATH_TOGGL_SERVICE')

    # Validate required environment variables
    if not toggl_email or not toggl_password:
        print("ERROR: TOGGL_EMAIL and TOGGL_PASSWORD must be set in .env file")
        sys.exit(1)

    if not output_path:
        print("WARNING: PATH_TOGGL_SERVICE not set, using current directory")
        output_path = "."

    try:
        # Initialize Toggl client
        print("Connecting to Toggl API...")
        client = TogglClient(toggl_email, toggl_password)

        # Step 1: Get workspace ID
        print("Fetching workspace ID...")
        workspace_id = client.get_workspace_id()
        print(f"Using workspace ID: {workspace_id}")

        # Capture current time for reporting
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"Current time: {current_time}")

        # Step 2: Collect project names
        print("\nStep 1: Collecting project names...")
        projects = client.get_projects(workspace_id)
        print(f"Found {len(projects)} projects")

        # Create project mapping
        project_map = create_project_map(projects)

        # Step 3: Collect time entries for last 7 days
        print("\nStep 2: Collecting time entries for last 7 days...")
        time_entries = client.get_last_7_days_time_entries()
        print(f"Found {len(time_entries)} time entries")

        # Step 4: Sum time entries by project
        print("\nStep 3: Summing time entries by project...")
        results = sum_time_by_project(time_entries, project_map)

        # Step 5: Print results
        print("\nStep 4: Printing results...")
        print_results(results)

        # Step 6: Write to CSV
        print("Step 5: Writing results to CSV...")
        write_to_csv(results, output_path, current_time)

        print("\n✓ Process completed successfully!\n")

    except Exception as e:
        print(f"\nERROR: {str(e)}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
