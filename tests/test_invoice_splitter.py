from splitter.invoice_splitter import InvoiceSplitter
from model.enums import PageType, AltroMode
from model.page import Page


def test_split_two_invoices():
    pages = [
        Page(1, PageType.FATTURA, "A"),
        Page(2, PageType.FATTURA, "A"),
        Page(3, PageType.FATTURA, "B"),
    ]

    splitter = InvoiceSplitter(AltroMode.DISCARD)
    blocks = splitter.split(pages)

    assert len(blocks) == 2
    assert blocks[0].pages == [1, 2]
    assert blocks[1].pages == [3]


def test_altro_discard():
    pages = [
        Page(1, PageType.FATTURA, "A"),
        Page(2, PageType.ALTRO),
        Page(3, PageType.FATTURA, "A"),
    ]

    splitter = InvoiceSplitter(AltroMode.DISCARD)
    blocks = splitter.split(pages)

    assert len(blocks) == 1
    assert blocks[0].pages == [1, 3]


def test_altro_split():
    pages = [
        Page(1, PageType.ALTRO),
        Page(2, PageType.ALTRO),
    ]

    splitter = InvoiceSplitter(AltroMode.SPLIT)
    blocks = splitter.split(pages)

    assert len(blocks) == 1
    assert blocks[0].pages == [1, 2]


def test_altro_group():
    pages = [
        Page(1, PageType.ALTRO),
        Page(2, PageType.ALTRO),
    ]

    splitter = InvoiceSplitter(AltroMode.GROUP)
    blocks = splitter.split(pages)

    assert len(blocks) == 1
    assert blocks[0].pages == [1, 2]
