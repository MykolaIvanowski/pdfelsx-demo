import configparser
from model.enums import AltroMode
from model.config import Config

def load_config(path):
    parser = configparser.ConfigParser()
    parser.read(path)

    cfg = parser["paths"]
    mode = parser["settings"]["altro_mode"]

    return Config(
        excel_path=cfg["excel"],
        pdf_zip_path=cfg["pdf_zip"],
        output_pdf_dir=cfg["output_pdf_dir"],
        output_excel_dir=cfg["output_excel_dir"],
        final_zip_path=cfg["final_zip"],
        altro_mode=AltroMode(mode)
    )
