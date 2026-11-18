class Author:
    def __init__(self, name, ndoc, production):
        self.name = name
        self.ndoc = ndoc
        self.production = {}
        
    def add(self, doc):
        newkey = len(self.production)
        self.production[newkey] = doc
        self.ndoc += 1
        
    def __str__(self):
        return self.name + " a écrit " + str(self.ndoc) + " document(s)."