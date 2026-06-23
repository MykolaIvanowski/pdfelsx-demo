import os
from typing import Dict

import pandas as pd


class PdfSplitPipeline:
    def __init__(self, config, excel_reader, zip_extractor,
                 page_model_builder_cls, splitter_cls,
                 pdf_extractor, excel_generator,
                 naming, zip_creator):
        self.config = config
        self.excel_reader = excel_reader
        self.zip_extractor = zip_extractor
        self.page_model_builder_cls = page_model_builder_cls
        self.splitter_cls = splitter_cls
        self.pdf_extractor = pdf_extractor
        self.excel_generator = excel_generator
        self.naming = naming
        self.zip_creator = zip_creator

    def run(self):
        print("Loading Excel...")
        excel_df = self.excel_reader.read(self.config.excel_path)

        print("📦 Extracting PDFs...")
        extracted_dir = self.zip_extractor.extract(self.config.pdf_zip_path)

        print("Matching Excel rows to PDFs...")
        files = self._group_by_filename(excel_df)

        all_outputs = []

        for filename, file_rows in files.items():
            print(f"Processing {filename}...")

            pdf_path = f"{extracted_dir}/{filename}"
            if not os.path.exists(pdf_path):
                print(f" PDF not found: {filename}")
                continue

            # Build page model
            builder = self.page_model_builder_cls(file_rows)
            page_model = builder.build()

            # Split into blocks
            splitter = self.splitter_cls(self.config.altro_mode)
            blocks = splitter.split(page_model)

            # Generate outputs
            outputs = self._process_blocks(filename, pdf_path, blocks, file_rows)
            all_outputs.extend(outputs)

        print("Creating final ZIP...")
        self.zip_creator.create(all_outputs, self.config.final_zip_path)

        print("Done!")

    def _group_by_filename(self, df: pd.DataFrame) -> Dict[str, pd.DataFrame]:
        # Normalize column names
        normalized = {
            c: c.strip().lower().replace(" ", "_")
            for c in df.columns
        }

        # Candidate columns that may contain PDF filename
        candidates = {
            "document",  # <-- your actual column
            "platform_filename",
            "platformfilename",
            "filename",
            "file",
            "source_file",
        }

        filename_col = None
        for original, norm in normalized.items():
            if norm in candidates:
                filename_col = original
                break

        if filename_col is None:
            raise ValueError(
                f"Could not find filename column. Available columns: {list(df.columns)}"
            )

        return {name: group.copy() for name, group in df.groupby(filename_col)}

    def _process_blocks(self, filename, pdf_path, blocks, excel_rows):
        outputs = []

        for idx, block in enumerate(blocks):
            pdf_out = os.path.join(
                self.config.output_pdf_dir,
                self.naming.pdf_name(filename, idx)
            )
            excel_out = os.path.join(
                self.config.output_excel_dir,
                self.naming.excel_name(filename, idx)
            )

            # Extract PDF pages
            self.pdf_extractor.extract(pdf_path, pdf_out, block.pages)

            # Generate Excel
            self.excel_generator.generate(
                excel_rows,
                block.pages,
                excel_out,
                include_doc_classification=True
            )

            outputs.append(pdf_out)
            outputs.append(excel_out)

        return outputs
