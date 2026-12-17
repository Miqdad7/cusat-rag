import pymupdf
from pathlib import Path

pdf_path = Path(
    "data/raw/msc_computer_science_regulations_2024.pdf"
)

output_path = Path(
    "data/processed/elective_inspection_2024.txt"
)

with pymupdf.open(pdf_path) as doc:

    with open(output_path, "w", encoding="utf-8") as file:

        for page in doc:

            page_number = page.number + 1

            file.write("\n" + "=" * 60 + "\n")
            file.write(f"PDF Page: {page_number}\n")
            file.write("=" * 60 + "\n")

            # Extract plain text
            file.write("\nPLAIN TEXT:\n")
            file.write(page.get_text())

            # Extract tables
            tables = page.find_tables()

            file.write("\nDETECTED TABLES:\n")
            file.write(f"Total tables: {len(tables.tables)}\n")

            for i, table in enumerate(tables.tables):

                file.write(f"\nTable {i + 1}\n")

                for j, row in enumerate(table.extract()):

                    file.write(f"Row {j}: {row}\n")

print("Inspection completed!")
print("Saved to:", output_path)