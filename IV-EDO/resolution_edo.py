import numpy as np
import math
import cholesky


def f(x):
    """Prend en paramètre un x et calcule f(x) = pi^2 * sin(pi*x)"""
    return np.pi**2 * np.sin(np.pi*x)

def construction_systeme(N):
    """On construit notre systeme puis on le résout à l'aide de Cholesky"""
    a = 0
    b = 1

    h = (b-a)/N
    
    #Construction de nos diagonales pour la matrice tridiagonale
    d1 = np.full(N-2, -1.0)
    d2 = np.full(N-1, 2.0)
    d3 = np.full(N-2, -1.0)
    
    #Découpage de notre intervalle en N-1 parties
    x = np.linspace(a,b,N+1)

    A = (np.diag(d2,k=0) + np.diag(d1, k=1) + np.diag(d3,k=-1))/(h**2)
    b = np.array([f(xi) for xi in x[1:N]])

    sol = cholesky.calcul_systeme(A,b)

    comp_exact = np.array([-np.sin(np.pi*xi) for xi in x[1:N]])

    err = np.max(np.abs(comp_exact - sol))
    print("Erreur d'approximation :", err)

    return err 

if __name__ == "__main__":
    k = [5,10,20,100]

    for elt in k:
        construction_systeme(elt)
