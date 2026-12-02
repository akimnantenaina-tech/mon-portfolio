class Livre:
    def __init__(self, titre , auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
    def afficher_details(self):
        print(f"Titre : {self.titre}, Auteur : {self.auteur}, Annee : {self.annee}")
            
        
class Bibliotheque:
    def __init__(self):
        self.livres = []
        
    def ajouter_livre(self, livre):
        self.livres.append(livre) 

    def afficher_catalogue(self):
        for livre in self.livres:
            livre.afficher_details()
                
bibliotheque = Bibliotheque()

livre1 = Livre("Le Petit prince", "Antoine de Saint-Exupery", 1943)
livre2 = Livre("Les Miserables", "Victor Hugo", 1862)
livre3 = Livre("L'etranger", "Albert Camus", 1942)         
            
bibliotheque.ajouter_livre(livre1)
bibliotheque.ajouter_livre(livre2)
bibliotheque.ajouter_livre(livre3)

bibliotheque.afficher_catalogue()