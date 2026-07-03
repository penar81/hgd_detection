import pandas as pd
from sklearn.cluster import DBSCAN
import numpy as np

def cluster_events(df, eps_seconds=10):
    """
    Regroupe les détections du grand-duc en événements acoustiques.
    eps_seconds = distance max entre deux cris pour les regrouper.
    """

    if df.empty:
        return pd.DataFrame()

    # On utilise le temps de début comme point de clustering
    X = df["start"].values.reshape(-1, 1)

    # DBSCAN en secondes
    clustering = DBSCAN(eps=eps_seconds, min_samples=1).fit(X)
    df["cluster"] = clustering.labels_

    events = []
    for cluster_id, group in df.groupby("cluster"):
        events.append({
            "event_id": cluster_id,
            "start": group["start"].min(),
            "end": group["end"].max(),
            "n_detections": len(group)
        })

    return pd.DataFrame(events)
