from typing import List
from model.enums import PageType
from model.page import Page


class PageModelBuilder:
    def __init__(self, excel_df):
        self.df = excel_df

    def build(self) -> List[Page]:
        # normalize column names
        self.df.columns = [
            c.strip().lower().replace(" ", "_")
            for c in self.df.columns
        ]

        # normalize label_container values
        self.df["label_container"] = (
            self.df["label_container"]
            .astype(str)
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        pages = {}

        # 1. page classification two types for invoice other unknown
        pc_mask = self.df["label_container"] == "page_classification"
        for _, row in self.df[pc_mask].iterrows():
            page_num = int(row["page"])
            label = str(row["attribute"]).strip()

            if label == "Fattura":
                ptype = PageType.FATTURA
            elif label == "Altro":
                ptype = PageType.ALTRO
            else:
                ptype = PageType.UNKNOWN

            pages[page_num] = Page(
                number=page_num,
                type=ptype,
                invoice_number=None
            )

        # 2. entity extraction invoice number
        ee_mask = self.df["label_container"] == "entity_extraction"
        for _, row in self.df[ee_mask].iterrows():
            attr = str(row["attribute"]).strip()
            if attr == "Numero fattura":
                page_num = int(row["page"])
                inv = str(row["value"]).strip()

                if page_num not in pages:
                    pages[page_num] = Page(
                        number=page_num,
                        type=PageType.FATTURA
                    )

                pages[page_num].invoice_number = inv

        # 3. if no pages found → return empty list
        if not pages:
            return []

        # 4. fill missing pages
        max_page = max(pages.keys())
        for p in range(1, max_page + 1):
            if p not in pages:
                pages[p] = Page(
                    number=p,
                    type=PageType.UNKNOWN
                )

        # 5. return sorted list
        return [pages[p] for p in sorted(pages.keys())]
