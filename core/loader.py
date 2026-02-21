import pandas as pd
import os

def load_excel(path):

    if not os.path.exists(path):
        raise FileNotFoundError("File not found.")

    return pd.read_excel(path)