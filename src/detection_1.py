# birdnet_minimal.py

from birdnet_analyzer.analyze import analyze

# Chemin vers ton fichier audio
INPUT_FILE = "data/bubobubo.wav"

# Dossier où BirdNET va écrire les résultats
OUTPUT_DIR = "results/results"

# Analyse simple
results = analyze(
    INPUT_FILE,
    OUTPUT_DIR,

)


#print(dir(results))

print("Analyse terminée.")
# Les prédictions sont dans results.predictions
df = results.to_dataframe()

print("Nombre de prédictions :", len(df))

# Afficher les 5 premières lignes
print(df)

df.to_csv("/home/penar/hgd_detection/results/species.csv",index=False)