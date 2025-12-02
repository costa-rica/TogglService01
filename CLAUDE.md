# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python service that connects to the Toggl Track API (v9) to collect time entry data for the last 7 days, aggregates it by project, and outputs both to console and CSV file.

## Running the Application

**Main entry point:**
```bash
python src/main.py
```

The service will:
1. Auto-fetch workspace ID from the authenticated user
2. Collect all project names
3. Fetch time entries from the last 7 days
4. Sum time by project (converts seconds to hours)
5. Print formatted results to console
6. Write CSV to `PATH_TOGGL_SERVICE/project_time_entries.csv`

## Environment Configuration

Required variables in `.env`:
- `TOGGL_EMAIL` - Toggl account email for authentication
- `TOGGL_PASSWORD` - Toggl account password
- `PATH_TOGGL_SERVICE` - Output directory path for CSV file (optional, defaults to current directory)

**Important:** The `.env` file contains real credentials and must never be committed to the repository.

## Architecture

The codebase is modular with clear separation of concerns:

- **src/toggl_client.py** - Toggl API v9 client using basic auth. Handles workspace detection, project fetching, and time entry retrieval. All API calls use `requests.Session` with persistent authentication.

- **src/data_processor.py** - Stateless data transformation functions. Creates project ID-to-name mappings and aggregates time entries (duration in seconds) into hours per project.

- **src/output.py** - Output formatting for console (formatted table) and CSV generation. CSV is completely replaced on each run (not appended).

- **src/main.py** - Orchestration layer that coordinates the workflow and captures the collection timestamp used for both console output and CSV records.

## Key Implementation Details

**API Version:** Uses Toggl Track API v9 (`https://api.track.toggl.com/api/v9`)

**Authentication:** Basic auth with email/password tuple

**Time Handling:**
- Fetches last 7 days of entries using date range
- Durations from API are in seconds; converted to hours for output
- Single timestamp (`datetime_collected`) captured at start and applied to all CSV rows

**CSV Output:**
- Columns: `project_name`, `total_hours`, `datetime_collected`
- File is completely replaced on each run (write mode 'w')
- Sorted by total hours descending

**Error Handling:** All API failures raise exceptions with status codes and response text for debugging.
