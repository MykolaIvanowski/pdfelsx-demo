from dataclasses import dataclass
from typing import  Optional

from model.enums import PageType


@dataclass
class Page:
    number: int
    type: PageType
    invoice_number: Optional[str] = None

