from bibliotheque import Bibliotheque
from document import Livre, Magazine
from employe import Developpeur, Employe, Manager


def main():
    print("Exercice 1 — Gestion des employés")
    personnes = [Employe("Alice", 2000), Manager("Bob", 2500, 800),
                 Developpeur("Charlie", 2200, "Python")]
    for personne in personnes:
        print(personne)

    print("\nExercice 2 — Bibliothèque")
    bibliotheque = Bibliotheque()
    for document in [Livre("1984", 1949, "George Orwell"),
                     Magazine("Science & Vie", 2023, 456),
                     Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")]:
        bibliotheque.ajouter(document)
    bibliotheque.afficher()

    print("\nRecherche : Prince")
    for document in bibliotheque.rechercher("Prince"):
        document.afficher()
    print("\nJSON")
    print(bibliotheque.vers_json())
    copie = Bibliotheque.depuis_json(bibliotheque.vers_json())
    print("Documents restaurés :", len(copie.documents))


if __name__ == "__main__":
    main()
