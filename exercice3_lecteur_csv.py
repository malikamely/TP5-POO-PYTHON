import csv
import os

# --- 1. HIÉRARCHIE D'EXCEPTIONS ---

class CsvException(Exception):
    """Classe de base pour toutes les erreurs liées au CSV."""
    pass

class FichierIntrouvableException(CsvException):
    """Levée si le chemin du fichier n'existe pas."""
    pass

class LigneInvalideException(CsvException):
    """Levée si le format de la ligne (colonnes) est incorrect ou non numérique."""
    pass

class PrixNegatifException(CsvException):
    """Levée si le prix est inférieur ou égal à zéro."""
    pass

# --- 2. LOGIQUE DE CHARGEMENT ---

def charger_csv(chemin: str) -> list:
    """
    Lit un fichier CSV d'articles (id;nom;prix) et valide les données.
    Retourne une liste de dictionnaires.
    """
    # Vérification de l'existence du fichier
    if not os.path.exists(chemin):
        raise FichierIntrouvableException(f"Le fichier spécifié est introuvable : {chemin}")

    articles = []

    try:
        with open(chemin, mode='r', encoding='utf-8', newline='') as csvfile:
            # Utilisation du délimiteur ';' comme spécifié dans le scénario
            reader = csv.reader(csvfile, delimiter=';')
            
            for index, ligne in enumerate(reader, start=1):
                # Ignorer les lignes vides
                if not ligne or not any(field.strip() for field in ligne):
                    continue
                
                # Contrôle du format de ligne (id;nom;prix -> 3 colonnes)
                if len(ligne) != 3:
                    raise LigneInvalideException(f"Ligne {index} : Format incorrect (attendu 3 colonnes, reçu {len(ligne)}).")

                art_id, nom, prix_str = ligne

                # Validation du prix (Numérique et Positif)
                try:
                    prix = float(prix_str.replace(',', '.')) # Gestion des virgules françaises
                except ValueError:
                    raise LigneInvalideException(f"Ligne {index} : Le prix '{prix_str}' n'est pas numérique.")

                if prix <= 0:
                    raise PrixNegatifException(f"Ligne {index} : Le prix ({prix}€) doit être strictement positif.")

                articles.append({
                    "id": art_id.strip(),
                    "nom": nom.strip(),
                    "prix": prix
                })

    except IOError as e:
        raise CsvException(f"Erreur lors de la lecture du fichier : {e}")

    return articles