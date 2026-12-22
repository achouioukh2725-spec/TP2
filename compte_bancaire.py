
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")

        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant):
        if montant <= 0:
            print("Montant invalide.")
            return

        self.__solde += montant
        self._operations.append(f"Dépôt : +{montant} €")

    def retirer(self, montant):
        if montant <= 0:
            print("Montant invalide.")
        elif montant > self.__solde:
            print("Fonds insuffisants.")
        else:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} €")

    @property
    def solde(self):
        return self.__solde

    def afficher_historique(self):
        for operation in self._operations:
            print(operation)

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)

    compte.deposer(200)
    compte.retirer(150)

    print(compte)
    print("Solde accessible (lecture) :", compte.solde)

    print("\nHistorique :")
    compte.afficher_historique()

    # Tentative de modification directe
    compte.solde = 500
