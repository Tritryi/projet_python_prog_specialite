class Document:
    def __init__(self, titre, auteur, date, url, texte):
        self.titre = titre
        self.auteur = auteur
        self.date = date
        self.url = url
        self.texte = texte
        self.type = "document"
        
    def afficher(self):
        print(f"Titre : {self.titre}")
        print(f"Auteur : {self.auteur}")
        print(f"Publié le : {self.date}")
        print(f"Disponible à l'adresse : {self.url}")
        print(f"Contenu : {self.texte}")
        
    def getType(self):
        return self.type
        
    def __str__(self):
        return self.titre