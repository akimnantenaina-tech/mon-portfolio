class Module:
    def __init__(self, titre, duree):
        self.titre = titre
        self.duree = duree
        
class formation:
    def __init__(self, intitule):
        self.intitule = intitule
        self.modules = []
        
    def ajouter_modules(self, module):
        self.modules.append(module)
                   
    def duree_totale(self):
        return sum(module.duree for module in self.modules)
    
class Apprenant:
    def __init__(self, nom):
        self.nom = nom
        self.formation = []
        
    def s_inscrire(self, formation):
         if formation in self.formation:
            print(f"{self.nom} est inscrit(e) a {formation.intitule}.")
         else:
             self.formation.append(formation)
             print(f"{self.nom} s'inscrit a {formation.intitule}.")
             
    def afficher_parcours(self):
        print(f"\n=== Parcours de {self.nom} ===")
        if not self.formation:
            print("Aucun formation suivie.")
            return
        for formation in self.formation:
            print(f"- {formation.intitule} ({formation.duree_totale()}h)")
            for module in formation.modules:
             print(f" -{module.titre} {module.duree}h")
                      

python_dev = formation("Python Debutant")
python_dev.ajouter_modules(Module("Bases", 12))
python_dev.ajouter_modules(Module("Programmation orientee", 11))
python_dev.ajouter_modules(Module("TP", 15))


web_formation = formation("Devellopement Web")
web_formation.ajouter_modules(Module("HTML et CSS", 14))
web_formation.ajouter_modules(Module("JavaScript", 14))
web_formation.ajouter_modules(Module("Mode.JS", 12))

Micka = Apprenant("Micka")
Mioty = Apprenant("Mioty")

Micka.s_inscrire(python_dev)
Micka.s_inscrire(web_formation)
Mioty.s_inscrire(python_dev)
Mioty.s_inscrire(web_formation)

Micka.afficher_parcours()
Mioty.afficher_parcours()                            