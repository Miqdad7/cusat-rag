import pymupdf
import re
import json
from pathlib import Path
from collections import Counter


pdf_path = Path(
    "data/raw/msc_cs_ai_syllabus_regulations_amendment_2025.pdf"
)

electives = []
current_group = None
inside_elective_list = False

semester_map = {
    "Elective I": 2,
    "Elective II": 3,
    "Elective III": 3,
    "Elective IV": 3
}

with pymupdf.open(pdf_path) as doc:

    for page in doc:

        text = page.get_text()

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.lower() == "list of electives":
                inside_elective_list = True
                continue

            if not inside_elective_list:
                continue

            heading = re.fullmatch(
                r"Elective\s+(IV|III|II|I)(?:\s*-\s*IE)?",
                line,
                re.IGNORECASE
            )

            if heading:
                current_group = line
                continue

            match = re.fullmatch(
                r"(\d{2}-\d{3}-\d{4})\s*-?\s*(.+)",
                line
            )

            if match and current_group:

                elective = {
                    "programme": "MSc Computer Science AI",
                    "applies_from": 2025,
                    "semester": semester_map.get(current_group),
                    "elective_group": current_group,
                    "course_code": match.group(1),
                    "course_name": match.group(2).strip(),
                    "filename": pdf_path.name,
                    "page_number": page.number + 1
                }

                electives.append(elective)


output_path = Path(
    "data/processed/structured_electives_2025.json"
)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(electives, file, indent=4, ensure_ascii=False)


summary = Counter(
    elective["elective_group"]
    for elective in electives
)

print("\nElective-wise summary:")

for group, count in summary.items():
    print(f"{group}: {count} records")

print("\nTotal elective records:", len(electives))
print("Saved to:", output_path)