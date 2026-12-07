class Apprenant:
     def __init__(self, nom, identifiant):
        self.nom = nom
        self.identifiant = identifiant
        self.modules = []
        
     def inscire(self, module):
         self.modules.append(module)
         
     def afficher_module(self):
         print(f"Nom:" , self.nom)
         print(f"Identifiant:", self.identifiant)
         print(f"Module suivis :")
         for module in self.modules:
             print(module.titre, module.nombre_heures, "heures")
             
             
class Module:
    def __init__(self, titre, nombre_heures):
        self.titre = titre
        self.nombre_heures = nombre_heures
        
    def afficher_modules(self):
         for apprenant in self.apprenant:
            apprenant.afficher_details()
            
apprenant1 = Apprenant("Mika", "A1")
apprenant2 = Apprenant("Mioty", "A2")


module1 = Module("Couture", 20)
module2 = Module("Information", 15)
module3 = Module("Coiffure", 10)

apprenant1.inscire(module1)
apprenant1.inscire(module2)

apprenant2.inscire(module1)
apprenant2.inscire(module3)


print("Apprenant1")
apprenant1.afficher_module()
print("Apprenant2")
apprenant2.afficher_module()            
                        
        
     
        
     
         