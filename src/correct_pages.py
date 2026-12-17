import json
from pathlib import Path

input_path = Path("data/processed/cleaned_pages.json")
output_path = Path("data/processed/corrected_pages.json")

with open(input_path, "r", encoding="utf-8") as file:
    pages = json.load(file)

corrections = {
    "BASEDCREDIT": "BASED CREDIT",

    "UNIVERSITYDEPARTMENTS":
        "UNIVERSITY DEPARTMENTS",

    "studentsthatcanbeadmittedtakingintoconsiderationthefacilitiesavailable":
        "students that can be admitted taking into consideration the facilities available",

    "UniversityshallmakeavailabletoallstudentsthroughCUSATwebsiteaBulletin":
        "University shall make available to all students through CUSAT website a Bulletin",

    "andauditedcourses,tomodify/redesignexistingelectivesandtoreplaceanyexisting":
        "and audited courses, to modify/redesign existing electives and to replace any existing",

    "upto10%onmedicalgroundsontherecommendationsoftheHead":
        "up to 10% on medical grounds on the recommendations of the Head",

    "givenforone-":
        "given for one-",

    "hourlectureor2hoursofpracticalworkperweek.Noregularstudent":
        "hour lecture or 2 hours of practical work per week. No regular student",

    "19respectively": "19 respectively",

    "atleast": "at least",

    "tore-register": "to re-register",

    "willbe": "will be",

    "webportal": "web portal",

    "16.For": "16. For"
}

total_corrections = 0

for page in pages:

    if page["filename"] != "pg_regulations_2021.pdf":
        continue

    text = page["text"]
    page_corrections = 0

    for incorrect, correct in corrections.items():

        count = text.count(incorrect)

        if count > 0:

            text = text.replace(incorrect, correct)

            page_corrections += count

    page["text"] = text

    total_corrections += page_corrections

    print(
        f"Page {page['page_number']}: "
        f"{page_corrections} corrections"
    )

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        pages,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nText correction completed!")
print("Total corrections:", total_corrections)
print("Saved to:", output_path)