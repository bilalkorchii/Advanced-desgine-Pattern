import os
import pandas as pd
from core.loader import load_excel
from core.auditor import DataAuditor
from core.cleaner import DataCleaner
from core.exporter import ExcelExporter
from strategies.pca import PCAStrategy
from strategies.mca import MCAStrategy
from strategies.som import SOMStrategy

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def main():

    print(r"""
██████╗ ██╗███╗   ███╗███████╗███╗   ██╗███████╗██╗ █████╗ 
██╔══██╗██║████╗ ████║██╔════╝████╗  ██║██╔════╝██║██╔══██╗
██║  ██║██║██╔████╔██║█████╗  ██╔██╗ ██║███████╗██║███████║
██║  ██║██║██║╚██╔╝██║██╔══╝  ██║╚██╗██║╚════██║██║██╔══██║
██████╔╝██║██║ ╚═╝ ██║███████╗██║ ╚████║███████║██║██║  ██║
╚═════╝ ╚═╝╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝╚═╝  ╚═╝

                Dimensia
        Advanced Dimensional Intelligence Engine

                made by Bilal Korchi
""")

    path = input("Enter Excel file path: ").strip()
    data = pd.read_csv(path)
    print("\nDataset Loaded Successfully")
    print(f"Shape: {data.shape}")

    # EDA
    auditor = DataAuditor(data)
    eda_results = auditor.run_full_audit()

    # Choose method
    print("\nChoose Method:")
    print("1 - PCA")
    print("2 - MCA")
    print("3 - SOM")

    choice = input("Your choice: ")

    cleaner = DataCleaner(data)

    if choice == "1":
        cleaned = cleaner.clean_numeric()
        strategy = PCAStrategy()
        result = strategy.analyze(cleaned, OUTPUT_DIR)

    elif choice == "2":
        cleaned = cleaner.clean_categorical()
        strategy = MCAStrategy()
        result = strategy.analyze(cleaned, OUTPUT_DIR)

    elif choice == "3":
        cleaned = cleaner.clean_numeric()
        strategy = SOMStrategy()
        result = strategy.analyze(cleaned)

    else:
        print("Invalid choice.")
        return

    exporter = ExcelExporter(os.path.join(OUTPUT_DIR, "bylal_analysis.xlsx"))
    exporter.export_all(eda_results, result)

    print("\nAnalysis Complete.")
    print("Results saved inside /output folder.")

if __name__ == "__main__":
    main()