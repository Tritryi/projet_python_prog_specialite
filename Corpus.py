import pandas as pd
import Document as Document
import re


class Corpus:
    instance = None

    def __init__(self, nom="", authors=None, id2doc=None, ndoc=0, naut=0):
        self.nom = nom
        self.authors = authors if authors is not None else []
        self.id2doc = id2doc if id2doc is not None else {}
        self.ndoc = ndoc
        self.naut = naut
        self.search_regex = ""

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

    def search(self, keyword):
        results = []
        if self.search_regex == "":
            for doc in self.id2doc.values():
                texte = doc.title + " " + doc.content
                self.search_regex += f" {texte}"
                for m in re.finditer(keyword, texte, re.IGNORECASE):
                    results.append(m.group())
        else:
            for m in re.finditer(rf"{keyword}", self.search_regex, re.IGNORECASE):
                results.append(m.group())
        return results

    def concorde(self, regex, context_size):
        results = []
        if self.search_regex == "":
            for doc in self.id2doc.values():
                texte = doc.title + " " + doc.content
                self.search_regex += f" {texte}"
                for m in re.finditer(regex, texte, re.IGNORECASE):
                    results.append([
                            texte[max(0, m.start() - context_size):m.start()],
                            m.group(),
                            texte[m.end():m.end() + context_size]
                        ])
        else:
            for m in re.finditer(rf"{regex}", self.search_regex, re.IGNORECASE):
                results.append([
                    self.search_regex[max(0, m.start() - context_size):m.start()],
                    m.group(),
                    self.search_regex[m.end():m.end() + context_size]
                ])
        return results

    def supprimer_balises(self, texte):
        return re.sub(r'<[^>]+>', '', texte)

    def nettoyer_texte(self, texte):
        texte = self.supprimer_balises(texte)
        texte = texte.lower()
        texte = re.sub(r'\s+', ' ', texte)
        texte = re.sub(r'[^a-zA-Z\s]', '', texte)
        return texte

    def stats(self):
        freq = {}
        for doc in self.id2doc.values():
            texte = doc.title + " " + doc.content
            texte = self.nettoyer_texte(texte)
            mots = re.split(r"[ ,;:.!?()]+", texte)
            for mot in mots:
                if mot not in freq:
                    freq[mot] = {"Term Frequency": 0, "Document Frequency": 0}
                freq[mot]["Term Frequency"] += 1
            for mot in set(mots):
                freq[mot]["Document Frequency"] += 1
        df = pd.DataFrame.from_dict(freq, orient='index')
        return df.sort_index()