import pandas as pd
from page_model_builder.builder import PageModelBuilder
from model.enums import PageType


def test_page_classification_basic():
    df = pd.DataFrame([
        {"document": "1.pdf", "page": 1, "label_container": "page_classification", "attribute": "Fattura"},
        {"document": "1.pdf", "page": 2, "label_container": "page_classification", "attribute": "Altro"},
    ])

    builder = PageModelBuilder(df)
    pages = builder.build()

    assert pages[0].type == PageType.FATTURA
    assert pages[1].type == PageType.ALTRO


def test_entity_extraction_invoice_number():
    df = pd.DataFrame([
        {"document": "1.pdf", "page": 1, "label_container": "page_classification", "attribute": "Fattura"},
        {"document": "1.pdf", "page": 1, "label_container": "entity_extraction", "attribute": "Numero fattura", "value": "123"},
    ])

    builder = PageModelBuilder(df)
    pages = builder.build()

    assert pages[0].invoice_number == "123"


def test_missing_pages_filled_as_unknown():
    df = pd.DataFrame([
        {"document": "1.pdf", "page": 3, "label_container": "page_classification", "attribute": "Fattura"},
    ])

    builder = PageModelBuilder(df)
    pages = builder.build()

    assert pages[0].type == PageType.UNKNOWN
    assert pages[1].type == PageType.UNKNOWN
    assert pages[2].type == PageType.FATTURA


def test_no_page_classification_returns_empty():
    df = pd.DataFrame([
        {"document": "1.pdf", "page": 1, "label_container": "entity_extraction", "attribute": "Numero fattura", "value": "999"}
    ])

    builder = PageModelBuilder(df)
    pages = builder.build()

    assert pages == []
