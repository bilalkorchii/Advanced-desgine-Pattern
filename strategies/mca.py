import pandas as pd
import prince
from .base import AnalysisStrategy

class MCAStrategy(AnalysisStrategy):

    def analyze(self, data, output_dir=None):
        """
        Perform MCA (Multiple Correspondence Analysis) on categorical data.
        Returns eigenvalues, explained inertia, and component coordinates.
        """

        # Fit MCA
        mca = prince.MCA(
            n_components=2,          # Number of components to keep
            n_iter=3,                # Iterations for convergence
            copy=True,
            check_input=True,
            engine='auto',           # Use the best available solver
            random_state=42
        ).fit(data)

        # Handle version differences for explained inertia
        if hasattr(mca, "explained_inertia_"):
            explained_inertia = mca.explained_inertia_
        else:
            explained_inertia = mca.explained_inertia

        # Eigenvalues and explained inertia
        eigenvalues = pd.DataFrame({
            "Eigenvalue": mca.eigenvalues_,
            "Explained Inertia": explained_inertia
        })

        # Row coordinates (optional, useful for plotting)
        row_coords = mca.row_coordinates(data)
        col_coords = mca.column_coordinates(data)

        # Return everything in a dictionary
        result = {
            "mca_eigenvalues": eigenvalues,
            "row_coordinates": row_coords,
            "column_coordinates": col_coords
        }

        
        if output_dir:
            eigenvalues.to_csv(f"{output_dir}/mca_eigenvalues.csv", index=False)
            row_coords.to_csv(f"{output_dir}/mca_row_coords.csv", index=False)
            col_coords.to_csv(f"{output_dir}/mca_col_coords.csv", index=False)

        return result