import os
import sys
import re
from bs4 import BeautifulSoup

# Fonction pour extraire les noms de médicaments par substance active
def extraire_substances(dossier_vidal):
    substances = {}

    # Parcourir tous les fichiers HTML du dossier
    for fichier in os.listdir(dossier_vidal):
        if fichier.endswith(".htm"):
            chemin_fichier = os.path.join(dossier_vidal, fichier)
            # Lire le contenu du fichier HTML
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()

            # Parser le contenu avec BeautifulSoup
            soup = BeautifulSoup(contenu, "html.parser")

            # Extraire les noms de médicaments (ajustez le sélecteur selon la structure réelle des fichiers HTML)
        uliste = soup.findAll(
            'ul', {'class': 'substances list_index has_children'})
        for ul in uliste:
                liste = ul.findAll('li')
                for li in liste:
                    a_tags = li.findAll('a')
                    for a in a_tags:
                     nom = a.text.strip()
                     lettre_initiale = nom[0].upper()
                     if lettre_initiale not in substances:
                         substances[lettre_initiale] = []
                     substances[lettre_initiale].append(nom)

    return substances

# Fonction pour générer le fichier subst.dic au format DELAF
def generer_dictionnaire(substances, chemin_sortie):
 
    chemin_dic = os.path.join(chemin_sortie, "subst.dic")
    with open(chemin_dic, "w", encoding="utf-16") as f:
        for lettre, noms in sorted(substances.items()):
            for nom in noms:
                f.write(f"{nom},.N+subst\n")
    print(f"Dictionnaire généré : {chemin_dic}")

# Fonction pour générer le fichier infos1.txt
def generer_infos(substances, chemin_sortie):
    chemin_infos = os.path.join(chemin_sortie, "infos1.txt")
    total = 0
    with open(chemin_infos, "w", encoding="utf-8") as f:
        for lettre, noms in sorted(substances.items()):
            nombre = len(noms)
            total += nombre
            f.write(f"{lettre}:nombre de substances  {nombre}\n")
            print(f"{lettre}:nombre de substances actives {nombre}")
        f.write(f"Total: {total}\n")
        print(f"Total: {total}")

    print(f"Fichier d'informations généré : {chemin_infos}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extraire.py <dossier_VIDAL>")
        sys.exit(1)

    dossier_vidal = sys.argv[1]

    if not os.path.isdir(dossier_vidal):
        print(f"Erreur : Le dossier {dossier_vidal} n'existe pas.")
        sys.exit(1)

    substances = extraire_substances(dossier_vidal)

    # Générer le fichier subst.dic
    generer_dictionnaire(substances, './')

    # Générer le fichier infos1.txt
    generer_infos(substances, './')
    