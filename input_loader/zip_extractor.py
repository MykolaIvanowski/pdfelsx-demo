import zipfile
import os

class ZipExtractor:
    def extract(self, zip_path, out_dir="data/temp"):
        os.makedirs(out_dir, exist_ok=True)

        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall(out_dir)

        return out_dir
