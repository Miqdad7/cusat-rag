import pymupdf
import pytesseract
import json
from PIL import Image
from pathlib import Path


def perform_ocr(page):

    pix = page.get_pixmap(dpi=300)

    image = Image.frombytes(
        "RGB",
        (pix.width, pix.height),
        pix.samples
    )

    text = pytesseract.image_to_string(image, lang="eng")

    return text.strip()


raw_dir = Path("data/raw")
processed_dir = Path("data/processed")

processed_dir.mkdir(parents=True, exist_ok=True)

documents = []

for pdf_path in raw_dir.glob("*.pdf"):

    print("\nDocument:", pdf_path.name)

    with pymupdf.open(pdf_path) as doc:

        print("Total pages:", len(doc))

        for i, page in enumerate(doc):

            text = page.get_text().strip()

            if len(text) == 0:
                text = perform_ocr(page)
                method = "OCR"
            else:
                method = "Direct extraction"

            if len(text) == 0:
                print(f"Page {i + 1}: No text found")
                continue

            page_data = {
                "filename": pdf_path.name,
                "page_number": i + 1,
                "extraction_method": method,
                "character_count": len(text),
                "text": text
            }

            documents.append(page_data)

            print(f"Page {i + 1}: {len(text)} characters - {method}")


output_path = processed_dir / "extracted_pages.json"

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(documents, file, indent=4, ensure_ascii=False)


print("\nExtraction completed!")
print("Total pages saved:", len(documents))
print("Saved to:", output_path)