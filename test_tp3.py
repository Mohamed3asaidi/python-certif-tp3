import unittest
from contextlib import redirect_stdout
from io import StringIO

from bibliotheque import Bibliotheque
from document import Document, Livre, Magazine
from employe import Developpeur, Employe, Manager


class TestEmployes(unittest.TestCase):
    def test_salaires(self):
        personnes = [Employe("Alice", 2000), Manager("Bob", 2500, 800),
                     Developpeur("Charlie", 2200, "Python"), Developpeur("Dana", 2200, "Java")]
        self.assertEqual([p.salaire_total() for p in personnes], [2000, 3300, 2700, 2500])
        self.assertEqual(str(personnes[1]), "Bob gagne 3300 €")
        self.assertEqual(str(personnes[2]), "Charlie gagne 2700 €")


class TestBibliotheque(unittest.TestCase):
    def setUp(self):
        self.bibliotheque = Bibliotheque()
        for document in [Livre("1984", 1949, "George Orwell"),
                         Magazine("Science & Vie", 2023, 456),
                         Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")]:
            self.bibliotheque.ajouter(document)

    def test_affichage(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            self.bibliotheque.afficher()
        self.assertEqual(sortie.getvalue().splitlines(), [
            "Livre: 1984 par George Orwell (1949)",
            "Magazine: Science & Vie No. 456 (2023)",
            "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)"])

    def test_recherche(self):
        self.assertEqual(len(self.bibliotheque.rechercher("PRINCE")), 1)
        self.assertEqual(self.bibliotheque.rechercher("absent"), [])

    def test_recent(self):
        self.assertTrue(Document("A", 2022).est_recent(2026))
        self.assertFalse(Document("B", 2021).est_recent(2026))
        self.assertFalse(Document("C", 2027).est_recent(2026))
        with self.assertRaises(ValueError):
            Document("D", 2026).est_recent(2026, 0)

    def test_json(self):
        self.bibliotheque.ajouter(Document("Archive", 2000))
        copie = Bibliotheque.depuis_json(self.bibliotheque.vers_json())
        self.assertEqual(copie.vers_json(), self.bibliotheque.vers_json())
        self.assertIsInstance(copie.documents[0], Livre)
        self.assertIsInstance(copie.documents[1], Magazine)
        self.assertIs(type(copie.documents[3]), Document)

    def test_type_inconnu(self):
        with self.assertRaises(ValueError):
            Bibliotheque.depuis_json('[{"type":"inconnu","titre":"X","annee":2020}]')


if __name__ == "__main__":
    unittest.main()
