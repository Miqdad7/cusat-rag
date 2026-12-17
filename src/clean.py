import json
import re
from pathlib import Path


def clean_text(text):

    # Remove unnecessary spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


processed_dir = Path("data/processed")

input_path = processed_dir / "extracted_pages.json"
output_path = processed_dir / "cleaned_pages.json"

with open(input_path, "r", encoding="utf-8") as file:
    documents = json.load(file)

for page in documents:

    original_text = page["text"]

    cleaned_text = clean_text(original_text)

    page["text"] = cleaned_text
    page["character_count"] = len(cleaned_text)

    print(
        f"{page['filename']} | "
        f"Page {page['page_number']} | "
        f"{len(original_text)} -> {len(cleaned_text)} characters"
    )

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(documents, file, indent=4, ensure_ascii=False)

print("\nCleaning completed!")
print("Total pages:", len(documents))
print("Saved to:", output_path)