import networkx as nx
import matplotlib.pyplot as plt
import math
import numpy as np

def construction_liste_aretes():
    """Construction du graphe à partir d'une liste d'arêtes"""

    liste_aretes = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "D"), ("D", "E"), ("D", "G"), ("E", "F"), ("F", "G")]

    G1 = nx.Graph()
    G1.add_edges_from(liste_aretes)

    G1.add_node("H")
    G1.add_edge("H", "D")
    G1.add_edge("H", "C")

    return G1

def construction_liste_adj():
    """Construction du graphe à partir de la liste d'adjacence"""
    
    dico_adj = {"A": ["B", "C"], "B": ["A", "C", "D", "F"], "C": ["A", "B", "D"], "D": ["C", "B", "E"], "E": ["D", "F"], "F": ["B", "G"], "G": ["F", "D"]}

    G2 = nx.Graph(dico_adj)

    return G2

def construction_matrice_adj():
    """Construction du graphe à partir de la matrice d'adjacence"""

    mat_adj = np.array([
        [0,1,1,0,0,0,0],
        [1,0,1,1,0,1,0],
        [1,1,0,1,0,0,0],
        [0,1,1,0,1,0,1],
        [0,0,1,1,0,1,0],
        [0,1,0,0,1,0,1],
        [0,0,0,1,0,1,0]
    ])

    G3 = nx.from_numpy_array(mat_adj)

    return G3

def statistiques_graphe(G):
    """Affiche les informations relatives à la taille du graphe"""

    print("Ordre : ", G.order())
    print("Taille : ", G.size())
    print("Arêtes : ", G.nodes())
    print("Degrés des sommets : ", G.degree())
    list_adj = { key: G[key] for key in G.nodes() }
    print("Liste d'adjacence : ", nx.to_dict_of_lists(G))

    mat_adj = nx.to_numpy_array(G)
    print("Matrice d'adjacence : ", mat_adj)

def main():
    G1 = construction_liste_aretes()
    #construction_liste_adj()
    #construction_matrice_adj()
    
    #nx.draw(G1)
    #plt.show()

    statistiques_graphe(G1)

if __name__ == "__main__":
    main()

