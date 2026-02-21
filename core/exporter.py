import pandas as pd

class ExcelExporter:

    def __init__(self, path):
        self.path = path

    def export_all(self, eda, results):

        with pd.ExcelWriter(self.path) as writer:

            pd.DataFrame({
                "Metric": ["Rows", "Columns", "Duplicates"],
                "Value": [eda["shape"][0], eda["shape"][1], eda["duplicates"]]
            }).to_excel(writer, sheet_name="EDA_SUMMARY", index=False)

            eda["missing"].to_frame("Missing %").to_excel(writer, sheet_name="MISSING_VALUES")
            eda["describe"].to_excel(writer, sheet_name="NUMERIC_STATS")
            eda["correlation"].to_excel(writer, sheet_name="CORRELATION")

            for key, value in results.items():
                if isinstance(value, pd.DataFrame):
                    value.to_excel(writer, sheet_name=key.upper())