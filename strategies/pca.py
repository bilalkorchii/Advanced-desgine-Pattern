import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from .base import AnalysisStrategy
from core.plotter import save_scree_plot

class PCAStrategy(AnalysisStrategy):

    def analyze(self, data, output_dir):

        scaler = StandardScaler()
        scaled = scaler.fit_transform(data)

        pca = PCA()
        components = pca.fit_transform(scaled)

        explained = pca.explained_variance_ratio_
        cumulative = np.cumsum(explained)

        # Select components explaining 95%
        n_components = np.argmax(cumulative >= 0.95) + 1

        save_scree_plot(explained, output_dir)

        loadings = pd.DataFrame(
            pca.components_.T,
            columns=[f"PC{i+1}" for i in range(len(explained))],
            index=data.columns
        )

        # Feature Importance
        importance = (abs(loadings.iloc[:, :n_components])
                      .multiply(explained[:n_components], axis=1)
                      .sum(axis=1)
                      .sort_values(ascending=False))

        importance_df = importance.reset_index()
        importance_df.columns = ["Feature", "Importance"]

        variance_df = pd.DataFrame({
            "Component": [f"PC{i+1}" for i in range(len(explained))],
            "Variance": explained,
            "Cumulative": cumulative
        })

        return {
            "pca_variance": variance_df,
            "pca_loadings": loadings,
            "feature_importance": importance_df
        }