from Document import Document

class HackerNewsDocument(Document):

    def __init__(self, titre, auteur, date, url, texte, num_comments, matchlevel):
        super().__init__(titre, auteur, date, url, texte)
        self.num_comments = num_comments
        self.matchLevel = matchlevel
        self.type = "hackernews"
        
        
    def get_num_comments(self):
        return self.num_comments
    
    def set_num_comments(self, nComments):
        if not nComments:
            print("Spécifiez un chiffre")
        else:
            self.num_comments = nComments
    def getMatchLevel(self):
        return self.matchLevel
    
    def setMatchLevel(self, mLevel):
        self.matchLevel = mLevel
        
    def __str__(self):
        return super().__str__() + " " + self.auteur + " " + str(self.num_comments)
    
    
    