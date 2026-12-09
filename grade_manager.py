from typing import Dict, List

from grade_stats.stats import calculate_average, find_highest, find_lowest


def assign_grade(mark: float) -> str:
    """Return letter grade based on mark (0-100)."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def generate_roll_no(students: List[Dict[str, object]], prefix: str = "R") -> str:
    """Generate the next unique sequential roll number (e.g., R001, R002)."""
    max_num = 0
    for student in students:
        raw_roll = str(student.get("roll_no", "")).strip()
        if raw_roll.upper().startswith(prefix.upper()):
            suffix = raw_roll[len(prefix) :]
            if suffix.isdigit():
                max_num = max(max_num, int(suffix))
    return f"{prefix}{max_num + 1:03d}"


def prompt_student_name() -> str:
    """Prompt for a non-empty student name."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Error: Student name cannot be empty. Please try again.")


def prompt_student_mark() -> float:
    """Prompt for a valid numeric mark between 0 and 100 inclusive."""
    while True:
        raw_mark = input("Enter mark (0 - 100): ").strip()
        try:
            mark = float(raw_mark)
        except ValueError:
            print("Error: Invalid input. Please enter a numeric mark between 0 and 100.")
            continue

        if mark < 0 or mark > 100:
            print("Error: Mark must be between 0 and 100 (inclusive). Values < 0 or > 100 are not allowed.")
            continue

        return mark


def add_student(students: List[Dict[str, object]]) -> None:
    """Collect student details and store with an auto-generated roll number."""
    name = prompt_student_name()
    mark = prompt_student_mark()
    roll_no = generate_roll_no(students)
    students.append({"roll_no": roll_no, "name": name, "mark": mark})
    grade = assign_grade(mark)
    print(f"Added {name} [Roll: {roll_no}] with mark {format_mark(mark)} (Grade: {grade}).")


def format_mark(mark: float) -> str:
    """Format mark cleanly without unnecessary trailing zeros when whole."""
    return f"{int(mark)}" if mark.is_integer() else f"{mark:.2f}"


def list_students(students: List[Dict[str, object]]) -> None:
    """List all added students with Roll No, Name, Mark, and Grade."""
    print("\n" + "=" * 58)
    print("Student Roster")
    print("=" * 58)
    print(f"{'Roll No':<10} {'Name':<22} {'Mark':>8} {'Grade':>8}")
    print("-" * 58)

    if not students:
        print("No students added yet.")
        print("=" * 58 + "\n")
        return

    for student in students:
        roll_no = str(student["roll_no"])
        name = str(student["name"])
        mark = float(student["mark"])
        grade = assign_grade(mark)
        print(f"{roll_no:<10} {name:<22} {format_mark(mark):>8} {grade:>8}")

    print("=" * 58)
    print(f"Total Students: {len(students)}\n")


def display_report(students: List[Dict[str, object]]) -> None:
    """List all students with grades along with class average, highest, and lowest marks."""
    list_students(students)

    if not students:
        return

    avg = calculate_average(students)
    highest = find_highest(students)
    lowest = find_lowest(students)

    print("Class Summary")
    print("-" * 58)
    if avg is not None:
        print(f"Class Average : {avg:.2f}")
    if highest is not None:
        high_name, high_roll, high_mark = highest
        print(f"Highest Mark  : {format_mark(high_mark)} ({high_name}, Roll: {high_roll})")
    if lowest is not None:
        low_name, low_roll, low_mark = lowest
        print(f"Lowest Mark   : {format_mark(low_mark)} ({low_name}, Roll: {low_roll})")
    print("=" * 58 + "\n")


def run_menu() -> None:
    """Main interactive CLI menu loop."""
    students: List[Dict[str, object]] = []

    while True:
        print("\n--- Student Grade Calculator ---")
        print("1. Add student (add)")
        print("2. List students (list)")
        print("3. Show full report with stats (show)")
        print("4. Quit (quit)")

        choice = input("Choose an option [add / list / show / quit]: ").strip().lower()

        if choice in {"add", "1", "a"}:
            add_student(students)
        elif choice in {"list", "2", "l"}:
            list_students(students)
        elif choice in {"show", "3", "s", "report"}:
            display_report(students)
        elif choice in {"quit", "4", "q", "exit"}:
            print("Exiting Student Grade Calculator. Goodbye!")
            break
        else:
            print("Error: Invalid menu option. Please enter 'add', 'list', 'show', or 'quit'.")


if __name__ == "__main__":
    try:
        run_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nSession interrupted. Exiting cleanly.")