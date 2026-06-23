import pandas as pd

class ExcelReader:
    def read(self, path):
        return pd.read_excel(path)
