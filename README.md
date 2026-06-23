A modular pipeline for automatically splitting multi‑invoice PDF documents into individual 
invoice PDFs based on structured Excel metadata. 
The system builds a page‑level model from the Excel file, 
identifies invoice boundaries, extracts the corresponding PDF pages, 
generates per‑invoice Excel files, and packages all outputs 
into a final ZIP archive.

Excel 
    ↓ 
PageModelBuilder 
    ↓ 
PageModel (page type + invoice number) 
    ↓ 
InvoiceSplitter 
    ↓ 
PDF Blocks 
    ↓ 
PDF Extractor + Excel Generator 
    ↓ 
ZIP Creator

pip install -r requirements.txt

python split_documents.py --config config.ini
