#Luis Mendoza
#CIS261
#WK10 VIBE Coding



"""Student Grade Calculator using a list of student dictionaries."""

FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def make_student(name, student_id, test1, test2, test3):
    """Create a student record and calculate its average and grade."""
    average = calculate_average(test1, test2, test3)
    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }


def display_students(students):
    """Print student records in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    headers = ("Name", "Student ID", "Test 1", "Test 2", "Test 3", "Average", "Grade")
    rows = [
        (
            student["name"],
            student["id"],
            f'{student["test1"]:.2f}',
            f'{student["test2"]:.2f}',
            f'{student["test3"]:.2f}',
            f'{student["average"]:.2f}',
            student["grade"],
        )
        for student in students
    ]
    widths = [
        max(len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]

    def format_row(row):
        return " | ".join(value.ljust(widths[index]) for index, value in enumerate(row))

    print(format_row(headers))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(format_row(row))


def get_test_score(test_number):
    """Prompt until a valid test score from 0 to 100 is entered."""
    while True:
        value = input(f"Enter Test {test_number} score (0-100): ").strip()
        try:
            score = float(value)
        except ValueError:
            print("Please enter a numeric score.")
            continue
        if not 0 <= score <= 100:
            print("Scores must be between 0 and 100.")
            continue
        return score


def get_student_text(prompt, field_name):
    """Prompt for a non-empty name or ID without the file delimiter."""
    while True:
        value = input(prompt).strip()
        if not value:
            print(f"{field_name} cannot be empty.")
        elif "|" in value:
            print(f"{field_name} cannot contain the | character.")
        else:
            return value


def add_student(students):
    """Prompt for student details and append a calculated record."""
    name = get_student_text("Enter student name: ", "Name")
    student_id = get_student_text("Enter student ID: ", "Student ID")
    scores = [get_test_score(number) for number in range(1, 4)]
    students.append(make_student(name, student_id, *scores))
    print(f"Added {name} with an average of {students[-1]['average']:.2f}.")


def display_statistics(students):
    """Display the highest, lowest, and class average scores."""
    if not students:
        print("No student records available for statistics.")
        return

    averages = [student["average"] for student in students]
    print(f"Highest average: {max(averages):.2f}")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")


def search_students(students):
    """Find and display students whose names contain the search text."""
    search_text = input("Enter a student name to search for: ").strip().casefold()
    if not search_text:
        print("Please enter a name to search for.")
        return

    matches = [
        student for student in students
        if search_text in student["name"].casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print("No students matched that name.")


def load_students():
    """Load student records, reporting missing or malformed file data."""
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    test1, test2, test3 = map(float, fields[2:5])
                    float(fields[5])
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                if (
                    not fields[0].strip()
                    or not fields[1].strip()
                    or any(not 0 <= score <= 100 for score in (test1, test2, test3))
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                students.append(make_student(fields[0], fields[1], test1, test2, test3))
    except FileNotFoundError:
        print(f"{FILE_NAME} not found. Starting with an empty student list.")
    except OSError as error:
        print(f"Could not load {FILE_NAME}: {error}")
    return students


def save_students(students):
    """Save all student records using the required pipe-delimited format."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f'{student["name"]}|{student["id"]}|'
                    f'{student["test1"]:.2f}|{student["test2"]:.2f}|'
                    f'{student["test3"]:.2f}|{student["average"]:.2f}|'
                    f'{student["grade"]}\n'
                )
    except OSError as error:
        print(f"Could not save {FILE_NAME}: {error}")
        return False
    print(f"Saved {len(students)} student record(s) to {FILE_NAME}.")
    return True


def main():
    """Run the student grade calculator menu."""
    students = load_students()
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add a student")
        print("2. Display all students")
        print("3. Display class statistics")
        print("4. Search students by name")
        print("Press ESC, then Enter, to save and exit.")

        try:
            choice = input("Choose an option: ").strip()
        except EOFError:
            print("\nInput closed. Saving and exiting.")
            save_students(students)
            break

        if choice == "\x1b":
            save_students(students)
            print("Goodbye.")
            break
        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_students(students)
        else:
            print("Invalid option. Choose 1, 2, 3, 4, or press ESC to exit.")


if __name__ == "__main__":
    main()
