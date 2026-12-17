import json
from pathlib import Path
from collections import Counter

processed_dir = Path("data/processed")

input_files = [
    "structured_courses.json",
    "structured_courses_2024.json"
]

all_courses = []

for filename in input_files:

    input_path = processed_dir / filename

    with open(input_path, "r", encoding="utf-8") as file:
        courses = json.load(file)

    all_courses.extend(courses)

    print(f"{filename}: {len(courses)} records")


output_path = processed_dir / "all_courses.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(all_courses, file, indent=4, ensure_ascii=False)


summary = Counter(
    (course["programme"], course["applies_from"])
    for course in all_courses
)

print("\nProgramme-wise summary:")

for (programme, year), count in sorted(summary.items()):

    print(f"{programme} | {year} | {count} records")


print("\nMerge completed!")
print("Total records:", len(all_courses))
print("Saved to:", output_path)