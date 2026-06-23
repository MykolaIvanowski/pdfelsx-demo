from enum import Enum


class PageType(Enum):
    FATTURA = "Fattura"
    ALTRO = "Altro"
    UNKNOWN = "Unknown"


class AltroMode(Enum):
    DISCARD = "discard"
    SPLIT = "split"
    GROUP = "group"

