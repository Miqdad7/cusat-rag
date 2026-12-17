import json
from pathlib import Path

input_path = Path("data/processed/cleaned_pages.json")

output_path = Path("data/processed/pg_inspection.txt")

with open(input_path, "r", encoding="utf-8") as file:
    pages = json.load(file)

with open(output_path, "w", encoding="utf-8") as file:

    for page in pages:

        if page["filename"] != "pg_regulations_2021.pdf":
            continue

        file.write("\n" + "=" * 60 + "\n")
        file.write(f"Page: {page['page_number']}\n")
        file.write("=" * 60 + "\n")

        file.write(page["text"])
        file.write("\n")

print("PG regulations inspection completed!")
print("Saved to:", output_path)
