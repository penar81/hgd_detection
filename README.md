🦉 README — BirdNET Pipeline for Eurasian Eagle-Owl (Bubo bubo)
📌 Overview
This project implements a complete bioacoustic detection pipeline for the Eurasian Eagle-Owl (Bubo bubo) using audio recordings.
It builds on BirdNET‑Analyzer, enhanced with:

post‑processing of detections

automatic clustering (DBSCAN)

Audacity label export

Matplotlib spectrogram export

a clean, modular Python architecture

The pipeline is designed for ecological monitoring, nocturnal surveys, and bioacoustic reporting.

📁 Project Structure
Code
hgd_detection/
│── data/                     # Audio files (.wav)
│── results/                  # BirdNET outputs + spectrograms
│   │── BirdNET_CombinedTable.csv
│   │── audacity_labels.txt
│   └── spectrograms/
│       └── spectrogram_event_0.png
│── src/
│   │── pipeline_hgd_detection.py   # Main pipeline script
│   │── clustering_hgd.py           # DBSCAN clustering
│   │── export_audacity.py          # Audacity label export
│   └── export_spectrograms.py      # Matplotlib spectrogram export
│── README.md
│── requirements.txt
⚙️ Installation
1. Create a Python environment
bash
python -m venv birdnet_env
source birdnet_env/bin/activate
2. Install dependencies
bash
pip install -r requirements.txt
3. Install BirdNET‑Analyzer
bash
pip install birdnet-analyzer
🎧 Usage
Place your .wav files inside:

Code
data/
Run the pipeline:

bash
python src/pipeline_hgd_detection.py
The pipeline will:

run BirdNET‑Analyzer

filter detections for Bubo bubo

cluster vocal activity into acoustic events

export an Audacity label file

generate spectrograms for each event

📊 Generated Outputs
✔ BirdNET_CombinedTable.csv
Combined detection table produced by BirdNET‑Analyzer.

✔ Raw detections
Example:

Code
start     end    species         confidence
5.50      8.50   Bubo bubo       0.94
16.50    19.50   Bubo bubo       0.96
...
✔ Automatic clustering
Grouped vocal sessions:

Code
event_id   start     end     n_detections
0          5.50      41.50   5
1          60.50     63.50   1
...
✔ Audacity export
File:

Code
results/audacity_labels.txt
Format:

Code
5.50    41.50    Bubo bubo
60.50   63.50    Bubo bubo
...
Import via:

File → Import → Labels…

✔ Spectrograms
Generated in:

Code
results/spectrograms/
Example:

Code
spectrogram_event_0.png
spectrogram_event_1.png
Each PNG contains:

log‑frequency spectrogram

dB color scale

event timestamps

🧠 Main Modules
🔹 pipeline_hgd_detection.py
Coordinates the entire pipeline.

🔹 clustering_hgd.py
DBSCAN clustering of detections.

🔹 export_audacity.py
Exports acoustic events as Audacity labels.

🔹 export_spectrograms.py
Generates Matplotlib spectrograms for each event.

🦉 Ecological Purpose
This pipeline enables:

automatic detection of Eagle‑Owl calls

grouping of vocal activity into meaningful sessions

visual inspection via spectrograms

export for bioacoustic analysis tools

documentation of nocturnal activity patterns

It is suitable for:

territory monitoring

breeding pair surveys

long‑term ecological studies

conservation projects

📜 License
Free to use for research, ecology, and conservation.

🚀 Possible Extensions
Time‑based heatmaps of vocal activity

Raven Selection Table export

Automatic HTML/PDF reporting

Multi‑species detection

BirdNET‑Lite integration for embedded inference

If you want, I can also generate:

requirements.txt for your full pipeline

a Cookiecutter template for your project structure

a heatmap module for clustered events