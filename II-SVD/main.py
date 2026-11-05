import math
import numpy as np
import matplotlib.pyplot as plt


def uk_vk(A, k):
    """Renvoie les matrices de la SVD au rang k
    Prend en paramètre une matrice A et un rang entier k"""
    U, S, Vt = np.linalg.svd(A)
    
    #On utilise ici le slicing pour récupérer les k premières colonnes des matrices (on aurait pu aussi faire avec des boucles sur i)
    uk = U[:, :k]
    vk = Vt[:k, :]
    sk = S[:k]

    return uk, vk, sk

def taux_compression(A,k):
    m,n = A.shape
    return (m*n)/(k*(m+n+1))

def approx_err_epsilon(A, p):
    """"""
    U, S, Vt = np.linalg.svd(A)
    r = len(S)
     
    #Méthode avec energie

    energie_a = np.sum(S**2)
    energie_ak = 0

    k = 0

    while(energie_ak <= p * energie_a and k < r):
        energie_ak += S[k]**2
        k+=1  

def main():
    """Programme principal"""
    img = plt.imread("paysage.jpg")

    #Taille

    shape = img.shape
    w = img.shape[0]
    h = img.shape[1]
    size = img.nbytes
    print(shape)
    print(f"{w}*{h}")
    print(size)
    
    A = img.astype(np.float32)
    approx_err_epsilon(A, 0.995)

    # Test du taux de compression

    k_list = [1,2,5,10,20,50,100]

    for k in k_list:
        print(taux_compression(A,k), "% : pour k =", k)

if __name__ == "__main__":
    main()
    
    
    
