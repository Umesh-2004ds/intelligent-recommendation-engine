import pandas as pd

class Loader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self,cols,separator="\t",encoding='utf-8'):
        try:
            data = pd.read_csv(self.file_path,sep=separator, names=cols,header = None,encoding=encoding)
            return data
        except FileNotFoundError:
            print(f"File not found: {self.file_path}")
            return None
        except pd.errors.EmptyDataError:
            print(f"No data: {self.file_path} is empty.")
            return None
        except pd.errors.ParserError:
            print(f"Parsing error: Could not parse {self.file_path}.")
            return None
    

