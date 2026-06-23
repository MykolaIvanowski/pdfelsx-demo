import zipfile

# packaging
class ZipCreator:
    def create(self, files: list, zip_path: str):
        with zipfile.ZipFile(zip_path, "w") as z:
            for f in files:
                z.write(f, arcname=f.split("/")[-1])
