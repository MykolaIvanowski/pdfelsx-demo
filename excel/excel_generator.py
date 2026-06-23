import pandas as pd

class ExcelGenerator:
    def generate(self, excel_rows, block_pages, output_path, include_doc_classification=True):
        # normalize column names (safety)
        excel_rows = excel_rows.copy()
        excel_rows.columns = [
            c.strip().lower().replace(" ", "_")
            for c in excel_rows.columns
        ]

        #  document classification rows (page is empty / NaN)
        if include_doc_classification:
            doc_class_rows = excel_rows[
                excel_rows["label_container"] == "document_classification"
            ]
        else:
            doc_class_rows = pd.DataFrame(columns=excel_rows.columns)

        # rows belonging to the current block of pages
        page_rows = excel_rows[
            excel_rows["page"].isin(block_pages)
        ]

        final_df = pd.concat([doc_class_rows, page_rows], ignore_index=True)

        final_df.to_excel(output_path, index=False) # save
