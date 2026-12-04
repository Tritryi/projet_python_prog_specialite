import pandas as pd
import re
from scipy.sparse import csr_matrix 
import numpy as np


class Corpus:
    instance = None
    
    def __init__(self, name, ndoc, naut):
        self.name = name
        self.ndoc = ndoc
        self.naut = naut
        self.authors = {}
        self.id2doc = {}
        self.fulltext = None
        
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
    
    def search(self, pattern):
        if not self.fulltext:
            self.fulltext = " ".join(d.texte for d in self.id2doc.values())
        res = ""
        for d in self.id2doc.values():
            for p in re.finditer(pattern, self.fulltext):
                res += " "+p.group()
        
        return res
        
    def concorde(self, contexte, pattern):
        if not self.fulltext:
            self.fulltext = " ".join(d.texte for d in self.id2doc.values())
        cols = ["gauche", "trouve", "droite"]
        lign = []
        df = pd.DataFrame(columns=cols)
        for p in re.finditer(pattern, self.fulltext):
            lign.append([
                self.fulltext[max(0, p.start() - contexte):p.start()],
                p.group(),
                self.fulltext[p.end(): p.end() + contexte]
            ])
            
        return pd.DataFrame(lign, columns=cols)
    
    def supprimer_balises(self, chaine):
        return re.sub(r"<[^>]+>|[\[\]]", " ", chaine)
    
    def nettoyer_texte(self, chaine):
        # remplace balises, lower et retours lignes
        res = self.supprimer_balises(chaine)
        res = res.lower()
        res = re.sub(r"\n", "", res)
        # remplace ponctuation par point virgule
        res = re.sub(r"[.+!\?]", ";", res)
        return res
    
    def construire_dictionnaire(self):
        # questions 2.3 à 2.5 du TD6
        all_mots = []
        mots_par_doc = []
        for d in self.id2doc.values():
            mots = re.split(r"[\s.,;!?]", self.nettoyer_texte(d.texte))
            # ajoute les mots à la liste
            all_mots.extend(mots)
            # ajoute les mots par un set (sans doublon car le comptage de documents est indépendant de l'occurence dans un doc)
            mots_par_doc.extend(set(mots))
        
        # term frequency et document frequency
        tf = pd.Series(all_mots).value_counts()
        df = pd.Series(mots_par_doc).value_counts()
        
        freq = pd.DataFrame({
            "tf" : tf,
            "df": df
        })
        
        # matrice qui associe à chaque mot son tf et son df
        freq = freq[freq.index != ""].sort_index()
        vocab = {}
        for id, (mot, row) in enumerate(freq.iterrows()):
                vocab[mot] = {
                    "id": id,
                    "nb_total_occurence": int(row["tf"]),
                    "nb_documents": int(row["df"])
                }
        
        return vocab
    
    
        
    
        
        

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