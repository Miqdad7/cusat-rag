import json
from pathlib import Path

output_path = Path(
    "data/processed/programme_requirements.json"
)

programme_data = [
    ("MA/MSc other than Faculty of Science", 4, 72),
    ("MSc from Faculty of Science", 4, 80),
    ("MBA Full Time", 4, 102),
    ("MBA Part Time", 6, 102),
    ("MCA", 4, 72)
]

requirements = []

for programme, duration, credits in programme_data:

    record = {
        "programme": programme,
        "duration_semesters": duration,
        "minimum_total_credits": credits,
        "applies_from": 2021,
        "filename": "pg_regulations_2021.pdf",
        "page_number": 5,
        "clause": "6.4",
        "extraction_method": "manual_reconstruction",
        "source_verified": True
    }

    requirements.append(record)

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        requirements,
        file,
        indent=4,
        ensure_ascii=False
    )

print("Programme requirements extracted!")

for record in requirements:

    print(
        record["programme"],
        "| Semesters:", record["duration_semesters"],
        "| Credits:", record["minimum_total_credits"]
    )

print("\nTotal records:", len(requirements))
print("Saved to:", output_path)