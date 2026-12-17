import pymupdf
import json
from pathlib import Path

pdf_path = Path(
    "data/raw/msc_cs_ai_syllabus_regulations_amendment_2025.pdf"
)

columns = [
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

semester_map = {
    "I": 1,
    "II": 2,
    "III": 3,
    "IV": 4
}

courses = []

with pymupdf.open(pdf_path) as doc:

    for page in doc:

        tables = page.find_tables()

        for table in tables.tables:

            rows = table.extract()

            if not rows:
                continue

            heading = rows[0][0] or ""

            if "semester" not in heading.lower():
                continue

            semester_name = heading.split()[-1]

            semester = semester_map.get(semester_name)

            if semester is None:
                print("Unknown semester:", heading)
                continue

            if table.col_count != len(columns):
                print("Unexpected columns:", heading)
                continue

            for row in rows[3:]:

                cleaned_row = []

                for cell in row:

                    if cell is None or cell.strip() == "":
                        cleaned_row.append(None)
                    else:
                        cleaned_row.append(" ".join(cell.split()))

                course = dict(zip(columns, cleaned_row))

                if not course["course_name"]:
                    continue

                if (course["course_code"] or "").lower() == "total":
                    continue

                course["programme"] = "MSc Computer Science AI"
                course["applies_from"] = 2025
                course["semester"] = semester
                course["filename"] = pdf_path.name
                course["page_number"] = page.number + 1

                courses.append(course)



print("\nTotal courses:", len(courses))

for semester in range(1, 5):

    count = sum(
        1 for course in courses
        if course["semester"] == semester
    )

    print(f"Semester {semester}: {count} courses")

processed_dir = Path("data/processed")

processed_dir.mkdir(parents=True, exist_ok=True)

output_path = processed_dir / "structured_courses.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(courses, file, indent=4, ensure_ascii=False)

print("\nTable extraction completed!")
print("Total records saved:", len(courses))
print("Saved to:", output_path)