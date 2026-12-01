class Formation:
    def __init__(self , intitule , duree ):
        self.intitule = intitule
        self.duree = duree
        
class Etudiant :
    def __init__(self , nom , age , formation ):
        self.nom = nom
        self.age = age
        self.formation = formation

    def afficher_informations(self):
        print(f"Etudiant : {self.nom} | Formation : {self.formation.intitule}")
        
formation = Formation("Developpement Web" , "6") 

etudiant1 = Etudiant("Nantenaina" , 20 , formation)
etudiant2 = Etudiant("Mitia" , 22 , formation)

for etudiant in [etudiant1 , etudiant2]:
    etudiant.afficher_informations()
                   
    
    