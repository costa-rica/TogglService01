"""
Output functions for printing and writing results.
"""

import csv
import os
from typing import List, Dict


def print_results(results: List[Dict[str, any]]) -> None:
    """
    Print time entry results to console in a formatted table.

    Args:
        results: List of dictionaries with project_name and total_hours
    """
    if not results:
        print("\nNo time entries found for the last 7 days.")
        return

    print("\n" + "=" * 60)
    print("TIME ENTRIES FOR LAST 7 DAYS")
    print("=" * 60)
    print(f"{'Project Name':<40} {'Total Hours':>15}")
    print("-" * 60)

    total_all_hours = 0
    for result in results:
        project_name = result['project_name']
        total_hours = result['total_hours']
        total_all_hours += total_hours

        # Truncate project name if too long
        if len(project_name) > 40:
            project_name = project_name[:37] + "..."

        print(f"{project_name:<40} {total_hours:>15.2f}")

    print("-" * 60)
    print(f"{'TOTAL':<40} {total_all_hours:>15.2f}")
    print("=" * 60 + "\n")


def write_to_csv(results: List[Dict[str, any]], output_path: str, datetime_collected: str) -> None:
    """
    Write time entry results to a CSV file.

    Args:
        results: List of dictionaries with project_name and total_hours
        output_path: Directory path where CSV should be written
        datetime_collected: Timestamp when the data was collected

    Raises:
        Exception: If writing to CSV fails
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_path, exist_ok=True)

    csv_file_path = os.path.join(output_path, 'project_time_entries.csv')

    try:
        with open(csv_file_path, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['project_name', 'total_hours', 'datetime_collected']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for result in results:
                writer.writerow({
                    'project_name': result['project_name'],
                    'total_hours': result['total_hours'],
                    'datetime_collected': datetime_collected
                })

        print(f"Results written to: {csv_file_path}")

    except Exception as e:
        raise Exception(f"Failed to write CSV file: {str(e)}")
