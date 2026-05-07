import pandas as pd

def load_data(file_path):
    """
    Loads the device failure CSV data.
    """
    return pd.read_csv(file_path)
