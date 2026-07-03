import os
import glob
import subprocess
import pandas as pd

# Modules internes
from clustering_hgd import cluster_events
from export_audacity import export_audacity
from export_spectrograms import export_spectrograms


DATA_DIR = "data"
RESULTS_DIR = "results"
MIN_CONF = 0.7
SPECIES = "Bubo bubo"


def run_birdnet_cli(input_file):
    """
    Lance BirdNET-Analyzer CLI sur un fichier audio.
    """
    cmd = [
        "python", "-m", "birdnet_analyzer.analyze",
        input_file,
        "-o", RESULTS_DIR,
        "--min_conf", str(MIN_CONF),
        "--overlap", "0.25",
        "--top_n", "5",
        "--n_workers", "4",
        "-b", "32",
        "--rtype", "csv"
    ]
    subprocess.run(cmd, check=True)


def load_and_filter_results():
    """
    Charge BirdNET_CombinedTable.csv et filtre Bubo bubo.
    Compatible avec TA version de BirdNET.
    """
    combined = os.path.join(RESULTS_DIR, "BirdNET_CombinedTable.csv")
    if not os.path.exists(combined):
        print("Aucun fichier BirdNET_CombinedTable.csv trouvé.")
        return pd.DataFrame()

    df = pd.read_csv(combined)

    # Renommer les colonnes pour uniformiser
    df = df.rename(columns={
        "Start (s)": "start",
        "End (s)": "end",
        "Confidence": "confidence",
        "Scientific name": "species",
        "File": "source_file"
    })

    # Filtrer grand-duc
    df = df[df["species"] == SPECIES]
    df = df[df["confidence"] >= MIN_CONF]

    return df


def main():
    # 1. Analyse BirdNET
    wav_files = glob.glob(os.path.join(DATA_DIR, "*.wav"))
    for wav in wav_files:
        print(f"Analyse : {wav}")
        run_birdnet_cli(wav)

    # 2. Charger et filtrer
    df = load_and_filter_results()
    print("\nDétections brutes grand-duc :")
    print(df)

    # 3. Clustering automatique
    events = cluster_events(df, eps_seconds=10)
    print("\nÉvénements clusterisés :")
    print(events)

    # 4. Export Audacity
    export_audacity(events, output_file="audacity_labels.txt")

    # 5. Export spectrogrammes
    audio_file = df["source_file"].iloc[0] if not df.empty else None
    if audio_file:
        export_spectrograms(events, audio_file)

if __name__ == "__main__":
    main()
