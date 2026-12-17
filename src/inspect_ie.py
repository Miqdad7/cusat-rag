import json
import re
from pathlib import Path

input_path = Path("data/processed/cleaned_pages.json")

with open(input_path, "r", encoding="utf-8") as file:
    pages = json.load(file)

pattern = re.compile(
    r"inter[\s-]*disciplinary|"
    r"elective\s+V\b|"
    r"elective\s+IV\s*[-–—]\s*IE",
    re.IGNORECASE
)

output_path = Path("data/processed/ie_inspection.txt")

with open(output_path, "w", encoding="utf-8") as file:

    for page in pages:

        lines = page["text"].splitlines()

        for i, line in enumerate(lines):

            if pattern.search(line):

                file.write("\n" + "=" * 60 + "\n")
                file.write(f"Document: {page['filename']}\n")
                file.write(f"Page: {page['page_number']}\n")
                file.write("=" * 60 + "\n")

                start = max(0, i - 5)
                end = min(len(lines), i + 6)

                for nearby_line in lines[start:end]:
                    file.write(nearby_line + "\n")

print("Inspection completed!")
print("Saved to:", output_path)