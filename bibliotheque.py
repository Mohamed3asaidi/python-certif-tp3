import json

from document import Document, document_depuis_dict


class Bibliotheque:
    def __init__(self):
        self.documents = []

    def ajouter(self, document: Document):
        if not isinstance(document, Document):
            raise TypeError("Un document est attendu.")
        self.documents.append(document)

    def rechercher(self, titre: str) -> list:
        recherche = titre.casefold()
        return [document for document in self.documents
                if recherche in document.titre.casefold()]

    def afficher(self):
        for document in self.documents:
            document.afficher()

    def vers_json(self) -> str:
        return json.dumps([document.vers_dict() for document in self.documents],
                          ensure_ascii=False, indent=2)

    @classmethod
    def depuis_json(cls, contenu: str) -> 'Bibliotheque':
        donnees = json.loads(contenu)
        if not isinstance(donnees, list):
            raise ValueError("Une liste de documents est attendue.")
        bibliotheque = cls()
        for element in donnees:
            bibliotheque.ajouter(document_depuis_dict(element))
        return bibliotheque
