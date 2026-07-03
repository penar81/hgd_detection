import os
import librosa
import librosa.display
import matplotlib.pyplot as plt

def export_spectrograms(events_df, audio_file, output_dir="results/spectrograms"):
    """
    Exporte un spectrogramme PNG pour chaque événement clusterisé.
    """

    if events_df.empty:
        print("Aucun événement à exporter en spectrogramme.")
        return

    os.makedirs(output_dir, exist_ok=True)

    # Charger l'audio complet
    y, sr = librosa.load(audio_file, sr=None)

    for _, row in events_df.iterrows():
        start = row["start"]
        end = row["end"]
        event_id = row["event_id"]

        # Extraire le segment
        y_seg = y[int(start * sr): int(end * sr)]

        # Spectrogramme
        plt.figure(figsize=(10, 4))
        S = librosa.stft(y_seg)
        S_db = librosa.amplitude_to_db(abs(S))

        librosa.display.specshow(S_db, sr=sr, x_axis='time', y_axis='log')
        plt.colorbar(format='%+2.0f dB')
        plt.title(f"Spectrogramme - Événement {event_id} ({start:.2f}s → {end:.2f}s)")

        # Sauvegarde
        out_path = os.path.join(output_dir, f"spectrogram_event_{event_id}.png")
        plt.savefig(out_path, dpi=150, bbox_inches='tight')
        plt.close()

    print(f"Spectrogrammes exportés dans : {output_dir}")
