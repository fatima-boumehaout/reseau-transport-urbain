
import sqlite3
from pathlib import Path

# Chemins des fichiers
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "transport.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"


# 1. Connexion à la base de données
def obtenir_connexion():
    connexion = sqlite3.connect(DB_PATH)
    connexion.row_factory = sqlite3.Row
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion


# 2. Création de la base de données
def creer_base():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connexion = obtenir_connexion()

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as fichier:
            script = fichier.read()

        connexion.executescript(script)
        connexion.commit()
        print("Base de données créée avec succès !")

    except sqlite3.Error as erreur:
        connexion.rollback()
        print("Erreur lors de la création :", erreur)

    finally:
        connexion.close()


# 3. Exécuter une requête INSERT
def inserer(requete, parametres=()):
    connexion = obtenir_connexion()

    try:
        curseur = connexion.execute(requete, parametres)
        connexion.commit()
        return curseur.lastrowid

    except sqlite3.Error as erreur:
        connexion.rollback()
        print("Erreur lors de l'insertion :", erreur)
        return None

    finally:
        connexion.close()


# 4. Exécuter une requête UPDATE ou DELETE
def executer_requete(requete, parametres=()):
    connexion = obtenir_connexion()

    try:
        curseur = connexion.execute(requete, parametres)
        connexion.commit()
        return curseur.rowcount

    except sqlite3.Error as erreur:
        connexion.rollback()
        print("Erreur lors de l'exécution :", erreur)
        return 0

    finally:
        connexion.close()


# 5. Lire plusieurs résultats
def lire_tout(requete, parametres=()):
    connexion = obtenir_connexion()

    try:
        curseur = connexion.execute(requete, parametres)
        return [dict(ligne) for ligne in curseur.fetchall()]

    except sqlite3.Error as erreur:
        print("Erreur lors de la lecture :", erreur)
        return []

    finally:
        connexion.close()


# 6. Lire un seul résultat
def lire_un(requete, parametres=()):
    connexion = obtenir_connexion()

    try:
        curseur = connexion.execute(requete, parametres)
        resultat = curseur.fetchone()

        return dict(resultat) if resultat else None

    except sqlite3.Error as erreur:
        print("Erreur lors de la lecture :", erreur)
        return None

    finally:
        connexion.close()


# Exécution directe du fichier
if __name__ == "__main__":
    creer_base()
