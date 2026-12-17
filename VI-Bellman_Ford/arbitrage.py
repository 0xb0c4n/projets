import csv
import networkx as nx
from bellman_ford import bellman_ford


def charger_graphe(nom_fichier):
  """
    Lit un fichier CSV contenant les taux de change et construit un DiGraph.
    Arg:
       nom_fichier (string): le nom du fichier
    return:
       G  (nx.DiGraph) : Le graphe construit à l'aide des données lues
    """
  G = nx.DiGraph()
  devises = set()
  nb_aretes = 0

  with open(nom_fichier, mode="r", encoding="utf-8", newline="") as fichier:
    lecteur = csv.DictReader(fichier)

    for row in lecteur:
      depart = row["from"]
      arrivee = row["to"]

      devises.add(depart)
      devises.add(arrivee)
      nb_aretes += 1

      G.add_edge(
          depart,
          arrivee,
          weight=float(row["weight"]),
          rate=float(row["rate"]),
      )

  print(f"Nombre de devises : {len(devises)}")
  print(f"Nombre d'arêtes   : {nb_aretes}\n")
  return G


def liste_arbitrages(G):
    """
       Cette fonction renvoie tous les cycles absorbants du graphe.
    Arg:
       G (nx.DiGraph): le graphe des devises
    return:
       negative_cycles (liste de listes) : tous les cycles absorbants de G
    """
    negative_cycles = []
    for source in G.nodes:
        try:
            cycle = nx.find_negative_cycle(
                G,
                source=source,
                weight="weight"
            )
            cycle = cycle[:-1]
            rotations = [
                tuple(cycle[i:] + cycle[:i])
                for i in range(len(cycle))
            ]
            canonical = list(min(rotations))
            canonical.append(canonical[0])
            if canonical not in negative_cycles:
                negative_cycles.append(canonical)
        except nx.NetworkXError:
                pass
    return negative_cycles

def existe_arbitrage(G):
  """
    Vérifie s'il existe au moins un cycle absorbant n'importe où dans G.
    Pour résoudre les problèmes de connexité du graphe, on
    ajoute un sommet virtuel relié à tous les nœuds avec arête telle que weight=0.0 et rate=1.0/
    On utilise ensuite la fonction bellman_ford pour détecter la présence d'au moins un cycle absorbant.
    Arg:
       G (nx.DiGraph): le graphe des devises
    return:
       cycle_detecte (bool) : True|False (cycle détecté ou pas)
    """
  ***** à compléter *****


def calcule_gain(G, negative_cycles,somme=1000.0):
    ***** à compléter *****




# =====================================================================
# Programme principal (Partie 2)
# =====================================================================
if __name__ == "__main__":
  fichier_csv = "taux_change.csv"
  ***** à compléter *****
