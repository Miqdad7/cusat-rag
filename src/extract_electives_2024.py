import pymupdf
import re
import json
from pathlib import Path
from collections import Counter


pdf_path = Path(
    "data/raw/msc_computer_science_regulations_2024.pdf"
)

electives = []


def add_elective(programme, semester, group,
                 code, name, page_number):

    record = {
        "programme": programme,
        "applies_from": 2023,
        "semester": semester,
        "elective_group": group,
        "course_code": code,
        "course_name": name,
        "filename": pdf_path.name,
        "page_number": page_number,
        "needs_verification": not bool(
            re.fullmatch(r"\d{2}-\d{3}-\d{4}", code)
        )
    }

    electives.append(record)

def extract_table_electives(doc):

    current_group = None

    for page_index in [4, 5]:

        page = doc[page_index]

        tables = page.find_tables()

        for table in tables.tables:

            if table.col_count != 2:
                continue

            for row in table.extract():

                first = " ".join((row[0] or "").split())
                second = " ".join((row[1] or "").split())

                if first.upper().startswith("ELECTIVE I-"):

                    current_group = "Elective I"
                    continue

                if first.upper() == "ELECTIVE 3":

                    current_group = "Elective III"
                    continue

                if re.fullmatch(r"\d{2}-\d{3}-\d{4}", first):

                    if "MOOC" in second.upper():
                        current_group = "Elective II"

                    if current_group and second:

                        add_elective(
                            "MCA",
                            3,
                            current_group,
                            first,
                            second,
                            page.number + 1
                        )
def extract_text_electives(doc, page_indices, programme):

    current_group = None
    inside_elective_list = False

    semester_map = {
        "Elective I": 2,
        "Elective II": 3,
        "Elective III": 3,
        "Elective IV": 3,
        "Elective V": 3
    }

    for page_index in page_indices:

        page = doc[page_index]

        for line in page.get_text().splitlines():

            line = line.strip()

            if not line:
                continue

            if line.lower() == "list of electives":

                inside_elective_list = True
                continue

            if not inside_elective_list:
                continue

            heading = re.fullmatch(
                r"Elective\s+(IV|III|II|I|V)(?:\s*-\s*IE)?",
                line,
                re.IGNORECASE
            )

            if heading:

                current_group = "Elective " + heading.group(1).upper()
                continue

            match = re.fullmatch(
                r"(\d{2}-\d{3}-\d{3,4})\s*-?\s*(.+)",
                line
            )

            if match and current_group:

                add_elective(
                    programme,
                    semester_map.get(current_group),
                    current_group,
                    match.group(1),
                    match.group(2).strip(),
                    page.number + 1
                )
with pymupdf.open(pdf_path) as doc:

    extract_table_electives(doc)

    extract_text_electives(
        doc,
        [7, 8],
        "MSc Computer Science AI"
    )

    extract_text_electives(
        doc,
        [10, 11],
        "MSc Computer Science Data Science"
    )


output_path = Path(
    "data/processed/structured_electives_2024.json"
)

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        electives,
        file,
        indent=4,
        ensure_ascii=False
    )


summary = Counter(
    elective["programme"]
    for elective in electives
)

print("\nProgramme-wise summary:")

for programme, count in summary.items():

    print(f"{programme}: {count} records")


print("\nRecords requiring verification:")

for elective in electives:

    if elective["needs_verification"]:

        print(
            elective["course_code"],
            elective["course_name"]
        )


print("\nTotal elective records:", len(electives))
print("Saved to:", output_path)