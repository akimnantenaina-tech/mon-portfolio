class Transport:
    def se_deplacer(self):
        print("Le transport se deplace.")

class Voiture(Transport):
    def se_deplacer(self):
        print("La voiture se deplace sur la route.")
        
class Avion(Transport):
    def se_deplacer(self):
        print("L'avion vole dans les airs.")
        
class Bateau(Transport):
    def se_deplacer(self):
        print("Le bateau navigue sur l'eau.")
        

Voiture = Voiture()
Avion = Avion()
Bateau = Bateau()

Transport = [Voiture, Avion, Bateau]

for t in Transport:
    t.se_deplacer()
                                