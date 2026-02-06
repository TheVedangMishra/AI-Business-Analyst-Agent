import pandas as pd

class DataLoader:
    @staticmethod
    def load_data(file_path):
        """Loads data from CSV or Excel."""
        if file_path.endswith('.csv'):
            return pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            return pd.read_excel(file_path)
        else:
            raise ValueError("Unsupported file format. Please use CSV or Excel.")
