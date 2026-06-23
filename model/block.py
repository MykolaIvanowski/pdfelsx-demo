from dataclasses import dataclass
from typing import List, Optional

from model.enums import PageType


@dataclass
class Block:
    block_type: PageType
    pages: List[int]
    invoice_number: Optional[str] = None

    def add_page(self, page_number: int):
        self.pages.append(page_number)
