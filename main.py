import os
import pdfplumber
import pandas as pd
from tqdm import tqdm  # progress bar
import pytesseract
from pdf2image import convert_from_path

# PDF file path
pdf_path = r"V:\Software\Code\Pdf reader\c4611_sample_explain.pdf"
OUTPUT_CSV = "extracted_data.csv"

def extract_from_pdf(file_path):
    filename = os.path.basename(file_path)
    with pdfplumber.open(file_path) as pdf:
        for page_num, page in enumerate(tqdm(pdf.pages, desc="Extracting pages"), start=1):
            try:
                text = page.extract_text()
                if not text or text.strip() == "":
                    # OCR for scanned pages
                    image = convert_from_path(file_path, first_page=page_num, last_page=page_num)[0]
                    text = pytesseract.image_to_string(image)

                yield {
                    "filename": filename,
                    "page_no": page_num,
                    "text": text.strip() if text else ""
                }
            except Exception as e:
                yield {
                    "filename": filename,
                    "page_no": page_num,
                    "text": f"ERROR: {str(e)}"
                }

if __name__ == "__main__":
    rows = []
    for row in extract_from_pdf(pdf_path):
        rows.append(row)
        # Optional: write in chunks for huge files
        if len(rows) >= 100:  # save every 100 pages
            pd.DataFrame(rows).to_csv(OUTPUT_CSV, mode="a", header=not os.path.exists(OUTPUT_CSV), index=False)
            rows.clear()

    if rows:  # save remaining
        pd.DataFrame(rows).to_csv(OUTPUT_CSV, mode="a", header=not os.path.exists(OUTPUT_CSV), index=False)

    print(f"✅ Extraction completed. Data saved to {OUTPUT_CSV}")
