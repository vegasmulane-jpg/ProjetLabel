import pandas as pd

def generer_dataframe(catalogue):
    """Transforme le catalogue en un DataFrame Pandas plat."""
    donnees_plates = []
    
    for artiste in catalogue:
        for album in artiste['albums']:
            donnees_plates.append({
                "Artiste": artiste['nom'],
                "Genre": artiste['genre'],
                "Pays": artiste['pays'],
                "Album": album['titre'],
                "Annee": album['annee'],
                "Streams": album['streams']
            })
            
    return pd.DataFrame(donnees_plates)

def afficher_statistiques(catalogue):
    """Affiche un résumé statistique du catalogue."""
    df = generer_dataframe(catalogue)
    
    if df.empty:
        print("Aucune donnée disponible pour les statistiques.")
        return

    print("\n--- RAPPORT STATISTIQUE ---")
    
    # 1. Total des streams par artiste
    print("\nTotal des streams par artiste :")
    streams_par_artiste = df.groupby('Artiste')['Streams'].sum()
    print(streams_par_artiste)
    
    # 2. Nombre d'albums par genre
    print("\nRépartition des albums par genre :")
    albums_par_genre = df['Genre'].value_counts()
    print(albums_par_genre)
    
    # 3. L'album le plus écouté
    top_album = df.loc[df['Streams'].idxmax()]
    print(f"\nAlbum le plus populaire : {top_album['Album']} de {top_album['Artiste']} ({top_album['Streams']} streams)")