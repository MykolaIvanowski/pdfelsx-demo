from dataclasses import dataclass
from model.enums import AltroMode


@dataclass
class Config:
    excel_path: str
    pdf_zip_path: str
    output_pdf_dir: str
    output_excel_dir: str
    final_zip_path: str
    altro_mode: AltroMode
    include_document_classification: bool = True
