import label
import analyse

# Nom du fichier de données
FICHIER_JSON = "catalogue.json"

def menu_consultation(catalogue):
    """Sous-menu pour l'option 1 : Consulter le catalogue."""
    while True:
        print("\n--- MENU CONSULTATION ---")
        print("a. Afficher tous les artistes")
        print("b. Rechercher un artiste (nom/genre)")
        print("c. Détail d'un artiste (albums)")
        print("d. Retour au menu principal")
        
        choix = input("Votre choix (a/b/c/d) : ").lower()
        
        if choix == 'a':
            print("\nLISTE DES ARTISTES :")
            artistes = label.lister_artistes(catalogue)
            for a in artistes:
                print(f"{a['nom']} | Genre: {a['genre']} | Pays: {a['pays']} | Albums: {a['nb_albums']}")
        
        elif choix == 'b':
            critere = input("Chercher par 'nom' ou 'genre' ? ").lower()
            if critere in ["nom", "genre"]:
                valeur = input(f"Entrez le {critere} à chercher : ")
                resultats = label.rechercher_artiste(catalogue, critere, valeur)
                if resultats:
                    for r in resultats:
                        print(f"Trouvé : {r['nom']} (ID: {r['id']})")
                else:
                    print("Aucun résultat trouvé.")
            else:
                print("Critère invalide.")

        elif choix == 'c':
            nom_art = input("Entrez le nom de l'artiste pour voir ses albums : ")
            art = next((a for a in catalogue if a["nom"].lower() == nom_art.lower()), None)
            if art:
                print(f"\nArtiste : {art['nom']} ({art['pays']})")
                print("Albums :")
                if not art['albums']:
                    print("  (Aucun album enregistré)")
                for alb in art['albums']:
                    print(f"  - {alb['titre']} ({alb['annee']}) : {alb['streams']} streams")
            else:
                print("Artiste introuvable.")
                
        elif choix == 'd':
            break

def menu_ajouter_artiste(catalogue):
    """Saisie des informations pour l'option 2 : Ajouter un artiste."""
    print("\n--- NOUVEL ARTISTE ---")
    id_art = input("Identifiant (ex: ART-002) : ")
    nom = input("Nom de l'artiste : ")
    genre = input("Genre musical : ")
    pays = input("Pays : ")
    
    nouvel_artiste = {
        "id": id_art,
        "nom": nom,
        "genre": genre,
        "pays": pays,
        "albums": []
    }
    
    succes, message = label.ajouter_artiste(catalogue, nouvel_artiste)
    print(message)
    
    if succes:
        label.sauvegarder_catalogue(catalogue, FICHIER_JSON)

def menu_ajouter_album(catalogue):
    """Saisie pour l'option 3 : Ajouter un album à un artiste."""
    print("\n--- AJOUTER UN ALBUM ---")
    id_art = input("Entrez l'ID de l'artiste (ex: ART-001) : ")
    
    titre = input("Titre de l'album : ")
    try:
        annee = int(input("Année de sortie : "))
        streams = int(input("Nombre de streams : "))
        
        nouvel_album = {
            "titre": titre,
            "annee": annee,
            "streams": streams
        }
        
        succes, message = label.ajouter_album_a_artiste(catalogue, id_art, nouvel_album)
        print(message)
        
        if succes:
            label.sauvegarder_catalogue(catalogue, FICHIER_JSON)
            
    except ValueError:
        print("Erreur : L'année et les streams doivent être des nombres entiers.")

def main():
    """Boucle principale de l'application."""
    # Chargement initial des données
    catalogue = label.charger_catalogue(FICHIER_JSON)
    
    while True:
        print("\n=== SAHELSOUND RECORDS ===")
        print("1. Consulter le catalogue")
        print("2. Ajouter un artiste")
        print("3. Ajouter un album")
        print("4. Statistiques et rapport")
        print("5. Quitter")
        
        choix = input("Sélectionnez une option (1-5) : ")
        
        if choix == "1":
            menu_consultation(catalogue)
        elif choix == "2":
            menu_ajouter_artiste(catalogue)
        elif choix == "3":
            menu_ajouter_album(catalogue)
        elif choix == "4":
            # Appel du module analyse.py (Etape 4)
            analyse.afficher_statistiques(catalogue)
        elif choix == "5":
            print("Fermeture de l'application. Au revoir !")
            break
        else:
            print("Choix invalide, veuillez recommencer.")

if __name__ == "__main__":
    main()