class Produit:
    def __init__(self , nom , prix):
        self.nom = nom
        self.prix = prix
        

class Commandes:
    def __init__(self , produit , quantite):
        self.produit = produit
        self.quantite = quantite
        
    def calculer_total(self):
        return self.produit.prix * self.quantite
    
    def afficher_commande(self):
        print("Produit :", self.produit.nom)
        print("Quantite :", self.quantite)
        print("Total :" , self.calculer_total())
        
p = Produit("Cahier", 200)
c = Commandes(p, 5)

print(c.calculer_total())
c.afficher_commande()        
                