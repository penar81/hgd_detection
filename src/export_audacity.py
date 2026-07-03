def export_audacity(events_df, output_file="audacity_labels.txt"):
    """
    Exporte les événements du grand-duc au format Audacity.
    Format : start<TAB>end<TAB>label
    """

    if events_df.empty:
        print("Aucun événement à exporter.")
        return

    with open(output_file, "w") as f:
        for _, row in events_df.iterrows():
            start = row["start"]
            end = row["end"]
            label = "Bubo bubo"
            f.write(f"{start}\t{end}\t{label}\n")

    print(f"Export Audacity terminé : {output_file}")
