import networkx as nx
import matplotlib.pyplot as plt
import math
import sys
import graphes1 as gp

def est_eulerien(G):
    """Vérifie si un graphe G est eulérien"""
    liste_degre = [elt[1] for elt in G.degree()]
    eulerien = True

    for deg in liste_degre:
        if(deg % 2 != 0):
            return False

    return True

def est_eulerien_oriente(G):
    """Vérifie si un graphe G orienté est eulérien"""

    liste_sommet = [elt for elt in G.nodes()]
    eulerien = True

    for sommet in liste_sommet:
        if(G.in_degree(sommet) != G.out_degree(sommet)):
            eulerien = False

    return eulerien

def hierholzer(G):
    """Prend en paramètre un graphe G connexe et eulérien et renvoie un circuit eulérien pour le graphe"""

    if(est_eulerien(G)):
        G_c = G.copy()
        C = []
        P = [list(G.nodes())[0]]

        while(len(P) > 0):
            v = P[-1] 
            if(G_c.degree(v) >= 1):
                u = next(iter(list(G_c[v])[0]))
                print(u, " - ", v)
                G_c.remove_edge(v, u)
                P.append(u)
            else:
                v = P.pop()
                C.append(v)
        return list(reversed(C))
    else:
        return "Le graphe n'est pas eulérien donc aucun circuit"

def hierholzer_oriente(G):
    """Prend en paramètre un graphe G orienté fortement connexe et eulérien et renvoie un circuit eulérien pour le graphe"""

    if(est_eulerien_oriente(G)):
        G_c = G.copy()
        C = []
        P = [list(G.nodes())[0]]

        while(len(P) > 0):
            v = P[-1]
            if(G_c.degree(v) >= 1):
                u = next(iter(list(G_c[v])[0]))
                print(u, " - ", v)
                G_c.remove_edge(v, u)
                P.append(u)
            else:
                v = P.pop()
                C.append(v)
        return list(reversed(C))
    else:
        return "Le graphe n'est pas eulérien donc aucun circuit"



def dessiner_circuit(G, circuit):
    """Prend en paramètre un graphe G connexe et eulérien, et un circuit eulérien associé à ce graphe
    Dessine le graphe et numérote les arêtes dans l'ordre de passage du circuit eulérien"""
    
    graine = nx.spring_layout(G, seed=1)
    nx.draw(G, graine)
    nx.draw_networkx_labels(G, graine)
    nx.draw_networkx_edge_labels(G, graine, edge_labels=circuit)
    plt.show()

def main():
    """Programme principal"""
    #Cas non orienté
    G1 = gp.construction_liste_adj()
    G1.add_node("H")
    G1.add_edge("H", "C")
    G1.add_edge("H", "F")

    print(est_eulerien(G1))

    circuit = hierholzer(G1)
    print(circuit)    
    etiquettes_aretes = {}
    for i in range(len(circuit) - 1):
        u = circuit[i]
        v = circuit[i + 1]
        etiquettes_aretes[(u, v)] = i + 1
    print("Hierholzer cas non orienté")
    dessiner_circuit(G1, etiquettes_aretes)

    #Cas orienté
    Go = nx.DiGraph()

    Go.add_edges_from([
            ['A', 'D'],
            ['A', 'B'],
            ['B', 'C'],
            ['B', 'F'],
            ['C', 'H'],
            ['C', 'A'],
            ['D', 'E'],
            ['D', 'J'],
            ['E', 'A'],
            ['F', 'G'],
            ['G', 'B'],
            ['H', 'I'], 
            ['I', 'C'],
            ['J', 'D']
    ])

    print(est_eulerien_oriente(Go))
    circuit2 = hierholzer_oriente(Go)
    print(circuit2)
   
    etiquettes_aretes2 = {}
    for i in range(len(circuit2) - 1):
        u = circuit2[i]
        v = circuit2[i + 1]
        etiquettes_aretes2[(u, v)] = i + 1
    print("Hierholzer cas orienté")
    dessiner_circuit(Go, etiquettes_aretes2)


    #utilisation avec nx.eulerian_circuit()
    #cas non orienté 
    print("nx.eulerian_circuit() cas non orienté")
    circuit_def = {}
    for i in range(len(list(nx.eulerian_circuit(G1, source="A")))):
        circuit_def[list(nx.eulerian_circuit(G1, source="A"))[i]] = i + 1
    dessiner_circuit(G1, circuit_def)

    #cas orienté
    print("nx.eulerian_circuit() cas orienté")
    circuit_def2 = {}
    for i in range(len(list(nx.eulerian_circuit(Go, source="A")))):
        circuit_def2[list(nx.eulerian_circuit(Go, source="A"))[i]] = i + 1

    dessiner_circuit(Go, circuit_def2)

if __name__ == "__main__":
    main()

