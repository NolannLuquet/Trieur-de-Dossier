import os
import shutil

def trieur_automatique(chemin):
    if not os.path.exists(chemin):
        print("Le chemin spécifié n'existe pas.")
        return

    dossiers = {
        "Documents": [".pdf", ".doc", ".odt", ".odp", ".odg" ".docx", ".txt", ".xls", ".xlsx", ".ods"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
        "Vidéos": [".mp4", ".mkv", ".avi", ".mov"],
        "Musiques": [".mp3", ".wav", ".flac", ".aac"],
        "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
        "Autres": []
    }

    for dossier in dossiers.keys():
        chemin_dossier = os.path.join(chemin, dossier)
        if not os.path.exists(chemin_dossier):
            os.makedirs(chemin_dossier)

    for fichier in os.listdir(chemin):
        chemin_fichier = os.path.join(chemin, fichier)

        if os.path.isdir(chemin_fichier):
            continue

        _, extension = os.path.splitext(fichier)
        destination = None
        for dossier, extensions in dossiers.items():
            if extension.lower() in extensions:
                destination = os.path.join(chemin, dossier)
                break

        if destination is None:
            destination = os.path.join(chemin, "Autres")

        try:
            shutil.move(chemin_fichier, destination)
            print(f"Fichier '{fichier}' déplacé dans '{destination}'.")
        except Exception as e:
            print(f"Erreur lors du déplacement de '{fichier}': {e}")

if __name__ == "__main__":
    chemin_utilisateur = input("Entrez le chemin du répertoire à trier : ")
    trieur_automatique(chemin_utilisateur)
