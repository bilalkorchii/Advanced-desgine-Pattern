import numpy as np

class DataCleaner:

    def __init__(self, data):
        self.data = data.copy()

    def clean_numeric(self):

        numeric = self.data.select_dtypes(include=[np.number])

        numeric = numeric.loc[:, numeric.nunique() > 1]
        numeric = numeric.fillna(numeric.mean())
        numeric = numeric.drop_duplicates()

        return numeric

    def clean_categorical(self):

        categorical = self.data.select_dtypes(include=['object'])
        categorical = categorical.fillna("Unknown")

        return categorical