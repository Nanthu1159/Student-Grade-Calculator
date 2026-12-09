# Student Grade Calculator

A resilient, command-line Python application for managing student marks, automatically assigning roll numbers and letter grades, and generating class performance statistics using a reusable statistics package.

## Features

- **Auto-Generated Roll Numbers:** Automatically assigns unique sequential roll numbers (`R001`, `R002`, ...) so duplicate student names are clearly distinguished.
- **Input Validation:** Handles invalid menu choices, empty names, non-numeric marks, and out-of-range scores (`< 0` or `> 100`) gracefully without crashing.
- **Automated Grade Mapping:** Converts numeric marks (0–100) into letter grades (`A` through `E`).
- **Formatted Roster & Summary Report:** Displays an aligned table of all added students (`Roll No`, `Name`, `Mark`, `Grade`) alongside class-wide statistics.
- **Reusable Statistics Package:** Isolates `calculate_average`, `find_highest`, and `find_lowest` inside a standalone `grade_stats` package for reuse across other scripts or projects.

## Project Structure

```text
Student Grade Calculator/
├── grade_manager.py        # Main CLI application, input validation, and report formatting
├── grade_stats/            # Reusable statistics package
│   ├── __init__.py         # Package exports
│   └── stats.py            # Average, highest, and lowest mark calculations
└── .gitignore              # Git ignore rules
