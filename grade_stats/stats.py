from typing import Dict, List, Optional, Tuple

StudentRecord = Dict[str, object]


def calculate_average(students: List[StudentRecord]) -> Optional[float]:
    """Return the average mark across all students, or None if empty."""
    if not students:
        return None
    total = sum(float(s["mark"]) for s in students)
    return total / len(students)


def find_highest(students: List[StudentRecord]) -> Optional[Tuple[str, str, float]]:
    """Return (name, roll_no, mark) for the highest mark, or None if empty."""
    if not students:
        return None
    top_student = max(students, key=lambda s: float(s["mark"]))
    return (
        str(top_student["name"]),
        str(top_student["roll_no"]),
        float(top_student["mark"]),
    )


def find_lowest(students: List[StudentRecord]) -> Optional[Tuple[str, str, float]]:
    """Return (name, roll_no, mark) for the lowest mark, or None if empty."""
    if not students:
        return None
    low_student = min(students, key=lambda s: float(s["mark"]))
    return (
        str(low_student["name"]),
        str(low_student["roll_no"]),
        float(low_student["mark"]),
    )