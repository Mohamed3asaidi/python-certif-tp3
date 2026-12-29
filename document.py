from datetime import date


class Document:
    def __init__(self, titre: str, annee: int):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")

    def est_recent(self, annee_courante=None, duree: int = 5) -> bool:
        """Vrai pour l'année courante et les duree-1 années précédentes."""
        if duree < 1:
            raise ValueError("La durée doit être positive.")
        if annee_courante is None:
            annee_courante = date.today().year
        return annee_courante - duree < self.annee <= annee_courante

    def vers_dict(self) -> dict:
        return {"type": "document", "titre": self.titre, "annee": self.annee}


class Livre(Document):
    def __init__(self, titre: str, annee: int, auteur: str):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")

    def vers_dict(self) -> dict:
        return {"type": "livre", "titre": self.titre, "annee": self.annee,
                "auteur": self.auteur}


class Magazine(Document):
    def __init__(self, titre: str, annee: int, numero: int):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")

    def vers_dict(self) -> dict:
        return {"type": "magazine", "titre": self.titre, "annee": self.annee,
                "numero": self.numero}


def document_depuis_dict(donnees: dict) -> Document:
    """Reconstruit uniquement les types de documents pris en charge."""
    type_document = donnees["type"]
    titre, annee = donnees["titre"], donnees["annee"]
    if type_document == "livre":
        return Livre(titre, annee, donnees["auteur"])
    if type_document == "magazine":
        return Magazine(titre, annee, donnees["numero"])
    if type_document == "document":
        return Document(titre, annee)
    raise ValueError(f"Type de document inconnu : {type_document}")
