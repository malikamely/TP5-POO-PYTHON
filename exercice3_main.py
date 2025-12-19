import logging
from csv_reader import (
    charger_csv, 
    CsvException, 
    FichierIntrouvableException, 
    LigneInvalideException, 
    PrixNegatifException
)

# Configuration du logger
logging.basicConfig(
    filename='erreurs.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def executer_import(chemin_fichier):
    print(f"\n--- Importation de : {chemin_fichier} ---")
    try:
        data = charger_csv(chemin_fichier)
        print(f"✅ Succès ! {len(data)} articles importés.")
        for item in data:
            print(f"   > {item['nom']} (ID: {item['id']}) : {item['prix']}€")
            
    except FichierIntrouvableException as e:
        print(f"❌ Erreur critique : {e}")
    except (LigneInvalideException, PrixNegatifException) as e:
        print(f"⚠️ Données invalides : {e}")
        logging.error(f"Anomalie métier sur {chemin_fichier} : {e}")
    except CsvException as e:
        print(f"❌ Erreur inconnue : {e}")
        logging.exception("Exception non gérée lors du traitement CSV")

if __name__ == "__main__":
    # Testez ici vos différents fichiers
    executer_import("articles_valides.csv")
    executer_import("fichier_inexistant.csv")
    executer_import("prix_texte.csv")