import json
from pathlib import Path

output_path = Path(
    "data/processed/grading_rules.json"
)

grading_data = [
    (90, 100, "S", "Outstanding", 10),
    (80, 89, "A", "Excellent", 9),
    (70, 79, "B", "Very good", 8),
    (60, 69, "C", "Good", 7),
    (50, 59, "D", "Satisfactory", 6),
    (0, 49, "F", "Failed", 0)
]

grading_rules = []

for minimum, maximum, grade, description, weightage in grading_data:

    record = {
        "minimum_marks": minimum,
        "maximum_marks": maximum,
        "grade": grade,
        "description": description,
        "grade_weightage": weightage,
        "applicable_programmes": [
            "MA", "MSc", "MBA", "MCA"
        ],
        "applies_from": 2021,
        "filename": "pg_regulations_2021.pdf",
        "page_number": 8,
        "extraction_method": "manual_reconstruction",
        "source_verified": True
    }

    grading_rules.append(record)


with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        grading_rules,
        file,
        indent=4,
        ensure_ascii=False
    )


print("Grading rules extracted!")

for record in grading_rules:

    print(
        f"{record['minimum_marks']}-"
        f"{record['maximum_marks']} | "
        f"Grade: {record['grade']} | "
        f"Weightage: {record['grade_weightage']}"
    )

print("\nTotal records:", len(grading_rules))
print("Saved to:", output_path)