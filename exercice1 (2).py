class TransactionException(Exception):
    """Classe de base pour toutes les erreurs de transaction financière."""
    pass

class SoldeInsuffisantException(TransactionException):
    """Exception levée lorsque le solde est insuffisant pour un retrait."""
    def __init__(self, message):
        super().__init__(message)

class MontantNegatifException(TransactionException):
    """Exception levée pour les transactions (dépôt ou retrait) avec un montant négatif ou nul."""
    def __init__(self, message):
        super().__init__(message)


class CompteBancaire:
    """Représente un compte bancaire avec des opérations de dépôt et de retrait."""
    
    def __init__(self, nom: str, solde: float = 0):
        """Initialise le compte avec un nom et un solde initial."""
        self.nom = nom
        self.solde = solde

    def deposer(self, montant: float):
        """Ajoute un montant au solde, lève une exception si le montant est <= 0."""
        if montant <= 0:
            raise MontantNegatifException(
                f"Le montant du dépôt ({montant}€) doit être strictement positif."
            )
        self.solde += montant
        print(f"{montant}€ déposé. Nouveau solde: {self.solde}€")

    def retirer(self, montant: float):
        """Retire un montant du solde, lève des exceptions si le solde est insuffisant ou le montant est <= 0."""
        if montant <= 0:
            raise MontantNegatifException(
                f"Le montant du retrait ({montant}€) doit être strictement positif."
            )
        
        if montant > self.solde:
            raise SoldeInsuffisantException(
                f"Solde insuffisant pour ce retrait. Solde actuel: {self.solde}€, Retrait demandé: {montant}€."
            )
            
        self.solde -= montant
        print(f"{montant}€ retiré. Nouveau solde: {self.solde}€")

    def afficher(self):
        """Affiche les informations actuelles du compte."""
        print(f"\n--- Compte: {self.nom} ---")
        print(f"Solde: {self.solde}€")
        print("--------------------------")



print("=== Exemple 1: Retrait d'un solde insuffisant ===")
try:
    compte_alice = CompteBancaire("Alice", 100)
    compte_alice.afficher()
    compte_alice.retirer(150) 

except SoldeInsuffisantException as e:
    print("ERREUR DE SOLDE:", e)
except TransactionException as e:
    print("ERREUR DE TRANSACTION:", e)
    
compte_alice.afficher() 

print("\n=== Exemple 2: Dépôt négatif (Extension) ===")
try:
    compte_bob = CompteBancaire("Bob")
    compte_bob.afficher()
    compte_bob.deposer(-50) 

except MontantNegatifException as e:
    print("ERREUR DE MONTANT:", e)
    
compte_bob.afficher() 


print("\n=== Exemple 3: Transactions réussies ===")
try:
    compte_charlie = CompteBancaire("Charlie", 500)
    compte_charlie.afficher()
    compte_charlie.deposer(200)
    compte_charlie.retirer(100)
    compte_charlie.afficher()

except TransactionException as e:
    print("ERREUR DE TRANSACTION NON PRÉVUE:", e)