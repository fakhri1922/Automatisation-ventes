# ============================================================# ============================================================
# Projet : Automatisation des Ventes
# Description : Analyse automatique d'un fichier CSV de ventes
# ============================================================

import csv          # Pour lire et écrire des fichiers CSV
import os           # Pour vérifier si un fichier existe

# --- PARTIE 1 : Lecture du fichier ventes.csv ---

def lire_ventes(nom_fichier):
    """Lit le fichier CSV et retourne une liste de dictionnaires."""
    ventes = []
    
    # On vérifie que le fichier existe avant de l'ouvrir
    if not os.path.exists(nom_fichier):
        print(f"Erreur : le fichier '{nom_fichier}' est introuvable.")
        return []
    
    with open(nom_fichier, newline='', encoding='utf-8') as f:
        lecteur = csv.DictReader(f)  # Lit avec les en-têtes comme clés
        for ligne in lecteur:
            ventes.append({
                "ID"       : int(ligne["ID"]),
                "Prix"     : float(ligne["Prix"]),
                "Quantite" : int(ligne["Quantite"]),
                "Remise"   : float(ligne["Remise"])
            })
    
    print(f"{len(ventes)} produits chargés depuis '{nom_fichier}'.\n")
    return ventes


# --- PARTIE 2 : Calculs ---

def calculer_resultats(ventes):
    """Ajoute les colonnes calculées à chaque ligne de vente."""
    resultats = []
    
    for v in ventes:
        ca_brut = v["Prix"] * v["Quantite"]                    # Étape 2
        ca_net  = ca_brut * (1 - v["Remise"] / 100)            # Étape 3
        tva     = ca_net * 0.20                                 # Étape 4

        resultats.append({
            "ID"      : v["ID"],
            "Prix"    : v["Prix"],
            "Quantite": v["Quantite"],
            "Remise"  : v["Remise"],
            "CA_Brut" : round(ca_brut, 2),
            "CA_Net"  : round(ca_net, 2),
            "TVA"     : round(tva, 2)
        })
    
    return resultats


# --- PARTIE 3 : Analyse ---

def analyser(resultats):
    """Calcule le CA total et identifie le meilleur produit."""
    
    ca_total = sum(r["CA_Net"] for r in resultats)             # Étape 5
    
    # Étape 6 : produit avec le CA Net le plus élevé
    meilleur = max(resultats, key=lambda r: r["CA_Net"])
    
    print("=" * 45)
    print(f"  CA Total de l'entreprise : {round(ca_total, 2)} €")
    print(f"  Meilleur produit         : ID {meilleur['ID']} ({meilleur['CA_Net']} € net)")
    print("=" * 45)
    print()
    
    return ca_total, meilleur


# --- PARTIE 4 : Export ---

def exporter(resultats, nom_sortie):
    """Exporte les résultats dans un nouveau fichier CSV."""
    
    colonnes = ["ID", "Prix", "Quantite", "Remise", "CA_Brut", "CA_Net", "TVA"]
    
    with open(nom_sortie, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=colonnes)
        writer.writeheader()       # Écrit la ligne d'en-têtes
        writer.writerows(resultats)
    
    print(f"Résultats exportés dans '{nom_sortie}'.")


# --- PARTIE 5 (BONUS) : Graphique ---

def afficher_graphique(resultats):
    """Affiche un graphique du CA Net par produit."""
    try:
        import matplotlib.pyplot as plt  # Import ici pour que le projet marche sans matplotlib
        
        ids     = [str(r["ID"]) for r in resultats]
        ca_nets = [r["CA_Net"] for r in resultats]
        
        plt.figure(figsize=(10, 5))
        plt.bar(ids, ca_nets, color='steelblue', edgecolor='black')
        plt.title("Chiffre d'Affaires Net par Produit")
        plt.xlabel("ID Produit")
        plt.ylabel("CA Net (€)")
        plt.tight_layout()
        plt.savefig("graphique_ventes.png")   # Sauvegarde l'image
        plt.show()
        print("Graphique sauvegardé : graphique_ventes.png")
        
    except ImportError:
        print("Matplotlib non installé — graphique ignoré.")


# --- PROGRAMME PRINCIPAL ---

if __name__ == "__main__":
    
    # Lecture dynamique : accepte n'importe quel fichier CSV (bonus)
    fichier_entree = "ventes.csv"
    fichier_sortie = "resultats_final.csv"
    
    ventes    = lire_ventes(fichier_entree)
    
    if ventes:
        resultats = calculer_resultats(ventes)
        analyser(resultats)
        exporter(resultats, fichier_sortie)
        afficher_graphique(resultats)