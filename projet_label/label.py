import json  # Module pour lire et écrire des fichiers JSON

def charger_catalogue(chemin):
    """Charge le dictionnaire depuis le fichier JSON."""
    try:
        with open(chemin, 'r', encoding='utf-8') as f:  # Ouvre le fichier en lecture UTF-8
            return json.load(f)  # Retourne les données JSON converties en objet Python
    except FileNotFoundError:
        return []  # Si le fichier n'existe pas, retourne une liste vide

def sauvegarder_catalogue(data, chemin):
    """Écrit les données dans le fichier JSON."""
    with open(chemin, 'w', encoding='utf-8') as f:  # Ouvre le fichier en écriture UTF-8
        json.dump(data, f, indent=4, ensure_ascii=False)  # Écrit le JSON avec indentation et caractères non ASCII


def lister_artistes(catalogue):
    """Retourne la liste des artistes avec des infos résumées (nom, genre, pays, nb d'albums)."""
    liste_resume = []  # Prépare une liste vide pour stocker les résumés
    for art in catalogue:  # Parcourt chaque artiste du catalogue
        info = {
            "nom": art["nom"],  # Nom de l'artiste
            "genre": art["genre"],  # Genre musical de l'artiste
            "pays": art["pays"],  # Pays d'origine de l'artiste
            "nb_albums": len(art["albums"])  # Nombre d'albums de l'artiste
        }
        liste_resume.append(info)  # Ajoute le résumé dans la liste
    return liste_resume  # Retourne la liste des résumés

def rechercher_artiste(catalogue, critere, valeur):
    """Recherche un artiste par nom ou par genre (insensible à la casse)."""
    resultats = []  # Initialise la liste des résultats
    for art in catalogue:  # Parcourt chaque artiste du catalogue
        if valeur.lower() in art[critere].lower():  # Compare en minuscules pour ignorer la casse
            resultats.append(art)  # Ajoute l'artiste trouvé aux résultats
    return resultats  # Retourne les résultats de recherche

def ajouter_artiste(catalogue, nouvel_artiste):
    """Ajoute un artiste au catalogue si l'ID est unique."""
    for artiste in catalogue:  # Vérifie chaque artiste existant
        if artiste["id"] == nouvel_artiste["id"]:  # Si un ID identique est déjà présent
            return False, "Erreur : Cet identifiant existe déjà."  # Retourne une erreur
    catalogue.append(nouvel_artiste)  # Ajoute le nouvel artiste au catalogue
    return True, "Artiste ajouté avec succès !"  # Retourne un message de succès

def ajouter_album_a_artiste(catalogue, id_artiste, nouvel_album):
    """Trouve un artiste par ID et lui ajoute un album."""
    for artiste in catalogue:  # Parcourt les artistes pour trouver l'artiste ciblé
        if artiste["id"] == id_artiste:  # Si l'ID correspond à l'artiste recherché
            for album in artiste["albums"]:  # Vérifie les albums déjà présents pour cet artiste
                if album["titre"].lower() == nouvel_album["titre"].lower():  # Recherche un doublon de titre
                    return False, "Erreur : Cet album existe déjà pour cet artiste."  # Erreur si l'album existe déjà
            artiste["albums"].append(nouvel_album)  # Ajoute l'album à la liste de l'artiste
            return True, f"Album '{nouvel_album['titre']}' ajouté à {artiste['nom']} !"  # Retourne un message de succès
    return False, "Erreur : Aucun artiste trouvé avec cet identifiant."  # Aucun artiste trouvé pour l'ID fourni
