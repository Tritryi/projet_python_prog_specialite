import pandas as pd
import re
from scipy.sparse import csr_matrix 
import numpy as np

class SearchEngine:
    def __init__(self, corpus):
        self.corpus =corpus
        self.vocab = self.corpus.construire_dictionnaire()
        self.mat_TF, self.mat_TFxIDF = self.construitr_tfidf()
    
    
    def construitr_tfidf(self):
            rows = []
            col = []
            data = []
            for i,d in enumerate(self.corpus.id2doc.values()):
                mots = re.split(r"[\s.,;!?]", self.corpus.nettoyer_texte(d.texte))
                for w in set(mots):
                    if w in self.vocab:
                        count = mots.count(w)
                        rows.append(i)
                        col.append(self.vocab[w]["id"])
                        data.append(count)
            mat_TF = csr_matrix((data, (rows, col)), shape=(len(self.corpus.id2doc), len(self.vocab)))
                
            # Matrice IDF
            rows = []
            col =[]
            data = []
            for k, m in self.vocab.items():
                idf = round(np.log(len(self.corpus.id2doc) / m["nb_documents"]), 3)
                rows.append(0)
                col.append(m["id"])
                data.append(idf)
                
            mat_IDF = csr_matrix((data, (rows, col)), shape=(1, len (self.vocab)))
    
    
            # Matrice TFxIDF
            mat_TFxIDF = mat_TF.multiply(mat_IDF)
            return mat_TF, mat_TFxIDF
        
    
    def recherche(self, mot_cles, nbdocs): 
            vect_vocab = np.zeros(len(self.vocab))
            for m in mot_cles:
                m = self.corpus.nettoyer_texte(m)
                if m in self.vocab:
                    indice = self.vocab[m]["id"]
                    vect_vocab[indice] += 1
                    
            # produit scalaire entre matrice et requête
            # retourne pour chaque document un score de similarité avec la requête
            scores = self.mat_TFxIDF.dot(vect_vocab)
            # tri des indices de document par meilleur score
            indices_tries = np.argsort(scores)[::-1]
            
            
            # Affichage des résultats
            # transforme les documents en liste
            docs = list(self.corpus.id2doc.values())
            
            cpt = 0
            for i in indices_tries:
                # on affiche les 5 meilleurs ou moins
                if scores[i] == 0 or cpt >= nbdocs:
                    break
                
                print(f"{scores[i]:.3f} | {docs[i].titre}")
                cpt +=1
            if cpt == 0:
                print("Aucun document trouvé")