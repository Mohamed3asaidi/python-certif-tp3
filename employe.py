class Employe:
    def __init__(self, nom: str, salaire_base: float):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self) -> float:
        return self.salaire_base

    def __str__(self) -> str:
        return f"{self.nom} gagne {self.salaire_total()} €"


class Manager(Employe):
    def __init__(self, nom: str, salaire_base: float, prime: float):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self) -> float:
        return self.salaire_base + self.prime


class Developpeur(Employe):
    def __init__(self, nom: str, salaire_base: float, technologie: str):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self) -> float:
        bonus = 500 if self.technologie == "Python" else 300
        return self.salaire_base + bonus
