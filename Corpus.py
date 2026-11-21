import pandas as pd
class Corpus:
    instance = None
    
    def __init__(self, name, ndoc, naut):
        self.name = name
        self.ndoc = ndoc
        self.naut = naut
        self.authors = {}
        self.id2doc = {}
        
    @classmethod
    def get_instance(cls):
        if cls.instance is None:
            cls.instance = Corpus("mycorpus", 0, 0)
        return cls.instance
        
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
        content_hacker = []
        content_arxiv = []
        for d in self.id2doc.values():
            choix, data = FactoryChoseCsv.choisircsv(d)
            if choix == 1:
                content_hacker.append(data)
            elif choix == 0:
                content_arxiv.append(data)
        
        if content_hacker:
            df = pd.DataFrame(content_hacker)
            df.index_name = "index"
            df.to_csv("hacker_"+filename, sep="\t", index=True)
            
        if content_arxiv:
            df = pd.DataFrame(content_arxiv)
            df.index_name = "index"
            df.to_csv("arxiv_"+filename, sep="\t", index=True)
            
    def load(self, filename):
        return pd.read_csv(filename, sep='\t', index_col=0)
        

class FactoryChoseCsv:
    @staticmethod
    def choisircsv(d):
        data = {
            "auteur": d.auteur,
            "titre": d.titre,
            "date_publication": d.date,
            "url": d.url,
            "content": d.texte,
            "type": d.getType()
        }
        
        if d.getType() == "hackernews":
            data["num_comments"] = d.get_num_comments()
            data["matchLevel"] = d.getMatchLevel()
            return 1, data
        elif d.getType() == "arxiv":
            data["co_authors"] = ", ".join(d.get_co_authors())
            return 0, data
        else:
            raise ValueError("Ce type de document n'existe pas")