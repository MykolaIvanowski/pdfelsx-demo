import pandas as pd
from excel.excel_generator import ExcelGenerator


def test_excel_generator_includes_doc_classification(tmp_path):
    df = pd.DataFrame([
        {"document": "1.pdf", "page": None, "label_container": "document_classification", "attribute": "Fattura"},
        {"document": "1.pdf", "page": 1, "label_container": "page_classification", "attribute": "Fattura"},
        {"document": "1.pdf", "page": 2, "label_container": "entity_extraction", "attribute": "Numero fattura", "value": "123"},
    ])

    out = tmp_path / "out.xlsx"

    gen = ExcelGenerator()
    gen.generate(df, block_pages=[1], output_path=str(out))

    result = pd.read_excel(out)

    # document_classification must be included
    assert "document_classification" in result["label_container"].values

    # only page 1 rows must be included
    assert 2 == len(result)  # doc_class + page 1
