from pathlib import Path
import pandas as pd


class ExcelReader:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def get_sheet_names(self):
        xls = pd.ExcelFile(self.file_path)
        return xls.sheet_names

    def load_sheet(self, sheet_name):
        return pd.read_excel(self.file_path, sheet_name=sheet_name)
