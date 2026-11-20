class Author:
    def __init__(self, name, ndoc, production):
        self.name = name
        self.ndoc = ndoc
        self.production = production

    def add(self, doc):
        self.production[self.ndoc] = doc
        self.ndoc += 1

    def afficher(self):
        print("Nom :", self.name)
        print("Nombre de documents :", self.ndoc)
        print("Taille moyenne des productions :", sum(len(doc.content) for doc in self.production.values()) / self.ndoc if self.ndoc > 0 else 0)

    def __str__(self):
        return str(self.name)