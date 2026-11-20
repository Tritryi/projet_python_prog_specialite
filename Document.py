class Document:
    def __init__(self, titre, auteur, date, url, texte, type="Document"):
        self.title = titre
        self.author = auteur
        self.date = date
        self.url = url
        self.content = texte
        self.type = type

    def afficher(self):
        print("Titre :", self.title)
        print("Auteur :", self.author)
        print("Date :", self.date)
        print("URL :", self.url)
        print("Contenu :", self.content)

    def __str__(self):
        return str(self.title)

class HackerNewsDocument(Document):
    def __init__(self, titre, auteur, date, url, texte, points):
        super().__init__(titre, auteur, date, url, texte, type="HackerNews")
        self.points = points

    def afficher(self):
        super().afficher()
        print("Points :", self.points)

    def getType(self):
        return self.type

    def __str__(self):
        return f"{self.title}"

class ArxivDocument(Document):
    def __init__(self, titre, auteur, date, url, texte, coauthors):
        super().__init__(titre, auteur, date, url, texte, type="Arxiv")
        self.coauthors = coauthors

    def afficher(self):
        super().afficher()
        print("Co-auteurs :", *self.coauthors)

    def getType(self):
        return self.type

    def __str__(self):
        return f"{self.title}"

class DocumentFactory:
    @staticmethod
    def create(source, titre, auteur, date, url, texte, extra=None):
        source = source.lower()
        if source in ("hackernews", "hacker news"):
            return HackerNewsDocument(titre, auteur, date, url, texte, extra if extra is not None else 0)
        if source == "arxiv":
            return ArxivDocument(titre, auteur, date, url, texte, extra if extra is not None else [])
        return Document(titre, auteur, date, url, texte)