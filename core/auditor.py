import pandas as pd
import numpy as np

class DataAuditor:

    def __init__(self, data):
        self.data = data

    def run_full_audit(self):

        summary = {}
        summary["shape"] = self.data.shape
        summary["missing"] = (self.data.isnull().mean() * 100).round(2)
        summary["duplicates"] = self.data.duplicated().sum()

        numeric = self.data.select_dtypes(include=[np.number])
        summary["correlation"] = numeric.corr()

        summary["describe"] = numeric.describe()

        return summary