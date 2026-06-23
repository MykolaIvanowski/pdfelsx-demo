import argparse
import os

from config_loader.loader import load_config
from input_loader.excel_reader import ExcelReader
from input_loader.zip_extractor import ZipExtractor
from page_model_builder.builder import PageModelBuilder
from splitter.invoice_splitter import InvoiceSplitter
from pdf.pdf_extractor import PdfExtractor
from excel.excel_generator import ExcelGenerator
from output.naming import OutputNaming
from output.zip_creator import ZipCreator

from pypeline import PdfSplitPipeline


def main():
    parser = argparse.ArgumentParser(description="PDF Splitter Pipeline")
    parser.add_argument("--config", required=True, help="Path to config.ini")
    args = parser.parse_args()

    # Load config
    config = load_config(args.config)

    # Ensure output directories exist
    os.makedirs(config.output_pdf_dir, exist_ok=True)
    os.makedirs(config.output_excel_dir, exist_ok=True)
    os.makedirs(os.path.dirname(config.final_zip_path), exist_ok=True)

    # Build pipeline
    pipeline = PdfSplitPipeline(
        config=config,
        excel_reader=ExcelReader(),
        zip_extractor=ZipExtractor(),
        page_model_builder_cls=PageModelBuilder,
        splitter_cls=InvoiceSplitter,
        pdf_extractor=PdfExtractor(),
        excel_generator=ExcelGenerator(),
        naming=OutputNaming(),
        zip_creator=ZipCreator()
    )

    # Run pipeline
    pipeline.run()


if __name__ == "__main__":
    main()
