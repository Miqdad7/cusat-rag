import pymupdf
import pytesseract
from PIL import Image

with pymupdf.open("data/raw/pg_regulations_2021.pdf") as doc:

    page = doc[0]

    pix = page.get_pixmap(dpi=300)

    image = Image.frombytes(
        "RGB",
        (pix.width, pix.height),
        pix.samples
    )

    text = pytesseract.image_to_string(image, lang="eng")

    print(text)