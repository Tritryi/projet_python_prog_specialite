import pandas as pd
import Document as Document


class Corpus:
    instance = None

    def __init__(self, nom="", authors=None, id2doc=None, ndoc=0, naut=0):
        self.nom = nom
        self.authors = authors if authors is not None else []
        self.id2doc = id2doc if id2doc is not None else {}
        self.ndoc = ndoc
        self.naut = naut

    @classmethod
    def get_instance(cls):
        if cls.instance is None:
            cls.instance = Corpus()
        return cls.instance

    def afficherParAnnee(self, nb):
        documents = sorted(self.id2doc.items(), key=lambda x: x[1].date)[:nb]
        for i, doc in documents:
            print(f"Document {doc.getType()}: {doc}")

    def afficherParTitre(self, nb):
        documents = sorted(self.id2doc.items(), key=lambda x: x[1].title)[:nb]
        for i, doc in documents:
            print(f"Document {doc.getType()}: {doc}")

    def __repr__(self):
        return f"Corpus: {self.nom}, Nombre de documents: {self.ndoc}, Nombre d'auteurs: {self.naut}"

    def save(self, filename):
        docs = list(self.id2doc.values())
        df = pd.DataFrame({
            'Type': [doc.getType() for doc in docs],
            'Title': [doc.title for doc in docs],
            'Author': [doc.author for doc in docs],
            'Date': [doc.date for doc in docs],
            'URL': [doc.url for doc in docs],
            'Content': [doc.content for doc in docs],
            # champs spécifiques : vides si non applicable
            'Points': pd.array([getattr(doc, 'points', None) for doc in docs], dtype="Int64"),
            'Coauthors': [
                ";".join(map(str, doc.coauthors)) if hasattr(doc, 'coauthors') else None
                for doc in docs
            ],
        })
        df.to_csv(filename, index=False)

    def load(self, filename):
        df = pd.read_csv(filename)
        self.id2doc = {}
        for i, row in df.iterrows():
            t = row['Type']
            if t == "HackerNews":
                pts = row['Points']
                extra = int(pts) if pd.notna(pts) else 0
            elif t == "Arxiv":
                co = row['Coauthors']
                extra = co.split(";") if isinstance(co, str) and co else []
            else:
                extra = None
            self.id2doc[i] = Document.DocumentFactory.create(
                t, row['Title'], row['Author'], row['Date'], row['URL'], row['Content'], extra
            )

        self.nom = filename.split('.')[0]
        self.ndoc = len(self.id2doc)
        self.authors = list(set(doc.author for doc in self.id2doc.values()))
        self.naut = len(self.authors)

