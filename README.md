# Community Management System

This is a simple console-based Community Management System built in Python. It allows you to manage community members, events, and announcements, and generate reports on community engagement.

## Features

- **Member Management**: Add, remove, update, and view members.
- **Event Management**: Create events, register/unregister members for events, and view events.
- **Announcements**: Create and view community announcements.
- **Reporting**: Generate reports on total members, events, announcements, and attendance metrics.

## Requirements

- Python 3.x

## How to Run

1. Ensure you have Python installed.
2. Run the script: `python Cmanagement.py`
3. Follow the on-screen menu to perform operations.

## Data Persistence

The system saves data to `community_data.json` in the same directory. Data is loaded on startup and saved after each operation.

## Usage Instructions

- Choose options from the menu by entering the corresponding number.
- For adding members/events/announcements, provide all required fields.
- Dates should be in YYYY-MM-DD format.
- Emails must contain '@' and '.'.
- Capacities must be positive integers.

## Troubleshooting

- If the program crashes, check the input formats.
- Data is saved automatically; if corrupted, delete `community_data.json` to start fresh.
- Ensure no duplicate IDs are used manually (system assigns unique IDs).