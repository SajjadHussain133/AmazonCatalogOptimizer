from pathlib import Path
import pandas as pd


class ExcelReader:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def get_sheet_names(self):
        xls = pd.ExcelFile(self.file_path)
        return xls.sheet_names

    def find_data_sheet(self):
        xls = pd.ExcelFile(self.file_path)

        best_sheet = None
        best_rows = 0

        for sheet in xls.sheet_names:
            try:
                df = pd.read_excel(self.file_path, sheet_name=sheet)

                if len(df) > best_rows:
                    best_rows = len(df)
                    best_sheet = sheet

            except Exception:
                continue

        return best_sheet, best_rows

    def load(self):

        sheet, rows = self.find_data_sheet()

        print(f"Using worksheet: {sheet}")

        df = pd.read_excel(self.file_path, sheet_name=sheet)

        return df
