"""In-memory mock weekly class routine.

Keys are lowercase weekday names. Each day's classes are sorted
chronologically by `time` (HH:MM, 24-hour format).
"""
from typing import Dict, List, Optional

WEEKLY_ROUTINE: Optional[Dict[str, List[dict]]] = {
    "saturday": [
        {"time": "09:00", "course": "Algorithms", "room": "301"},
        {"time": "11:00", "course": "Linear Algebra", "room": "105"},
        {"time": "14:00", "course": "Operating Systems", "room": "402"},
    ],
    "sunday": [
        {"time": "09:30", "course": "Database Systems", "room": "208"},
        {"time": "11:30", "course": "Software Engineering", "room": "310"},
        {"time": "15:00", "course": "Computer Networks", "room": "405"},
    ],
    "monday": [
        {"time": "09:00", "course": "Physics", "room": "204"},
        {"time": "10:30", "course": "Data Structures", "room": "302"},
        {"time": "13:30", "course": "Technical Writing", "room": "112"},
    ],
    "tuesday": [
        {"time": "09:00", "course": "Discrete Mathematics", "room": "108"},
        {"time": "11:00", "course": "Digital Logic Design", "room": "215"},
        {"time": "14:30", "course": "Artificial Intelligence", "room": "401"},
    ],
    "wednesday": [
        {"time": "10:00", "course": "Compiler Design", "room": "305"},
        {"time": "12:00", "course": "Microprocessors", "room": "210"},
        {"time": "15:00", "course": "Machine Learning", "room": "404"},
    ],
}

# Days with no classes.
NO_CLASS_DAYS = {"thursday", "friday"}

VALID_DAYS = set(WEEKLY_ROUTINE or {}) | NO_CLASS_DAYS
