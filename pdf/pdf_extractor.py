from typing import List

from pypdf import PdfReader, PdfWriter

class PdfExtractor:
    def extract(self, input_pdf: str, output_pdf: str, pages: List[int]):
        reader = PdfReader(input_pdf)
        writer = PdfWriter()

        for p in pages:
            writer.add_page(reader.pages[p - 1])  # pages are 1-indexed

        with open(output_pdf, "wb") as f:
            writer.write(f)
