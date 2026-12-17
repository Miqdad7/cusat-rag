import pymupdf
import json
import re
from pathlib import Path


AI_COLUMNS = [
    "course_code",
    "course_name",
    "continuous_assessment",
    "end_semester",
    "total_marks",
    "credits",
    "lecture_hours",
    "tutorial_hours",
    "practical_hours"
]

MCA_COLUMNS = [
    "course_code",
    "course_name",
    "continuous_assessment",
    "end_semester",
    "total_marks",
    "lecture_hours",
    "tutorial_hours",
    "practical_hours",
    "credits"
]

DS_COLUMNS = [
    "course_code",
    "course_name",
    "lecture_hours",
    "tutorial_hours",
    "practical_hours",
    "continuous_assessment",
    "end_semester",
    "credits"
]

DS_PROJECT_COLUMNS = [
    "course_code",
    "course_name",
    "continuous_assessment",
    "end_semester",
    "credits"
]
def clean_cell(cell):

    if cell is None or cell.strip() == "":
        return None

    return " ".join(cell.split())

def detect_semester(text):

    semester_map = {
        "I": 1,
        "II": 2,
        "III": 3,
        "IV": 4,
        "1": 1,
        "2": 2,
        "3": 3,
        "4": 4
    }

    match = re.fullmatch(
        r"semester\s*[-–—]?\s*(IV|III|II|I|[1-4])",
        text.strip(),
        re.IGNORECASE
    )

    if match:
        return semester_map[match.group(1).upper()]

    return None

def extract_courses(rows, columns, programme,
                    semester, filename, page_number):

    courses = []

    for row in rows:

        cleaned_row = [clean_cell(cell) for cell in row]

        first_cell = cleaned_row[0] or ""

        detected = detect_semester(first_cell)

        if detected is not None:
            semester = detected
            continue

        if len(cleaned_row) != len(columns):
            continue

        course = dict(zip(columns, cleaned_row))

        code = course["course_code"] or ""
        name = course["course_name"] or ""

        if not name:
            continue

        if code.lower() in ["course code", "total"]:
            continue

        if name.lower() in ["course name", "paper", "total"]:
            continue

        # Accept course codes and elective slots
        valid_code = re.fullmatch(r"\d{2}-\d{3}-\d{4}", code)
        is_elective = not code and name.lower().startswith("elective")

        if not valid_code and not is_elective:
            continue

        if semester is None:
            continue

        # Maintain a common schema
        for column in AI_COLUMNS:
            course.setdefault(column, None)

        course["programme"] = programme
        course["applies_from"] = 2023
        course["semester"] = semester
        course["filename"] = filename
        course["page_number"] = page_number

        courses.append(course)

    return courses

pdf_path = Path(
    "data/raw/msc_computer_science_regulations_2024.pdf"
)

all_courses = []

with pymupdf.open(pdf_path) as doc:

    for page in doc:

        page_number = page.number + 1

        tables = page.find_tables()

        for i, table in enumerate(tables.tables):

            rows = table.extract()

            semester = None

            if page_number in [3, 4]:

                programme = "MCA"
                columns = MCA_COLUMNS

            elif page_number in [7, 8]:

                programme = "MSc Computer Science AI"
                columns = AI_COLUMNS

            elif page_number in [10, 11]:

                programme = "MSc Computer Science Data Science"

                if page_number == 10:
                    semester = i + 1
                else:
                    semester = i + 3

                if table.col_count == 8:
                    columns = DS_COLUMNS

                elif table.col_count == 5:
                    columns = DS_PROJECT_COLUMNS

                else:
                    continue

            else:
                continue

            if table.col_count != len(columns):
                continue

            courses = extract_courses(
                rows,
                columns,
                programme,
                semester,
                pdf_path.name,
                page_number
            )

            all_courses.extend(courses)

            print(
                f"Page {page_number} | "
                f"{programme} | "
                f"{len(courses)} records"
            )


output_path = Path(
    "data/processed/structured_courses_2024.json"
)

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        all_courses,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nExtraction completed!")
print("Total course records:", len(all_courses))
print("Saved to:", output_path)