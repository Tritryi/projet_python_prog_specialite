import pandas as pd
class Corpus:
    def __init__(self, name, ndoc, naut):
        self.name = name
        self.ndoc = ndoc
        self.naut = naut
        self.authors = {}
        self.id2doc = {}
        
    def afficher(self):
        print(f"Le corpus {self.name} a pour auteurs :")
        for a in self.authors:
            print(a.name)
        print(f"Il contient aussi des documents dont les détails sont : ")
        for d in sorted(self.id2doc.values(), key=lambda d: (d.date, d.titre)):
            print(d)
            
    def __repr__(self):
        return f"Le corpus {self.name} a {self.naut} auteurs et {self.ndoc} documents"

    def save(self, filename):
        content = []
        for d in self.id2doc.values():
            data = {
                "auteur": d.auteur,
                "titre": d.titre,
                "date_publication": d.date,
                "url": d.url,
                "content": d.texte
            }
            content.append(data)
        
        df = pd.DataFrame(content)
        df.index.name="index"
        df.to_csv(filename, sep='\t', index=True)
            
    def load(self, filename):
        return pd.read_csv(filename, sep='\t')
        

class FactoryChoseCsv:
    @staticmethod
    def choisircsv(type):
        if type == "hackernews":
            return 1
        elif type == "arxiv":
            return 0
        else:
            raise ValueError("Ce type n'est pas pris en charge")