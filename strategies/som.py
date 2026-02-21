import pandas as pd
import numpy as np
from minisom import MiniSom
from sklearn.preprocessing import StandardScaler
from .base import AnalysisStrategy

class SOMStrategy(AnalysisStrategy):

    def analyze(self, data, output_dir=None):

        scaler = StandardScaler()
        scaled = scaler.fit_transform(data)

        som = MiniSom(5, 5, scaled.shape[1], sigma=1.0, learning_rate=0.5)
        som.train_random(scaled, 100)

        clusters = []
        for row in scaled:
            clusters.append(str(som.winner(row)))

        cluster_df = pd.DataFrame({
            "Cluster": clusters
        })

        return {
            "som_clusters": cluster_df
        }