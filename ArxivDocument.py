from Document import Document

class ArxivDocument(Document):
    
    def __init__(self, titre, auteur, date, url, texte):
        super().__init__(titre, auteur, date, url, texte)
        self.co_authors = []
        self.type = "arxiv"
        
    def get_co_authors(self):
        return self.co_authors
    
    def set_co_authors(self, authors):
        if not authors or len(authors) == 0:
            print("Les auteurs doivent être renseignés")
        else:
            self.co_authors = authors
            
    def __str__(self):
        return super().__str__() + " \nnb auteurs : " + str(len(self.co_authors))