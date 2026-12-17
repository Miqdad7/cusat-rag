import json
from pathlib import Path
from collections import Counter


processed_dir = Path("data/processed")

input_files = [
    "structured_electives_2024.json",
    "structured_electives_2025.json"
]

all_electives = []

for filename in input_files:

    file_path = processed_dir / filename

    with open(file_path, "r", encoding="utf-8") as file:

        records = json.load(file)

    for record in records:

        record.setdefault("needs_verification", False)

        all_electives.append(record)


output_path = processed_dir / "all_electives.json"

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        all_electives,
        file,
        indent=4,
        ensure_ascii=False
    )


summary = Counter(
    (record["programme"], record["applies_from"])
    for record in all_electives
)

print("\nProgramme-wise summary:")

for (programme, year), count in sorted(summary.items()):

    print(f"{programme} | {year} | {count} records")


print("\nRecords requiring verification:")

for record in all_electives:

    if record["needs_verification"]:

        print(record["course_code"], record["course_name"])


print("\nMerge completed!")
print("Total elective records:", len(all_electives))
print("Saved to:", output_path)