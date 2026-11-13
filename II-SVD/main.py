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

def approx_rang_k(A, k):
    """Renvoie Ak = Uk * diag(Sk) * Vk^T, l'approximation de rang k de A"""
    uk, vk, sk = uk_vk(A, k)
    return uk @ np.diag(sk) @ vk



def score_compression(A,k):
    """
    Calcule le score de compression pour une matrice A et un rang k"""
    m,n = A.shape
    return (m*n)/(k*(m+n+1))

def taux_compression(A, k):
    """
    Calcule le taux de compression pour une matrice A et un rang k
    """
    m,n = A.shape
    return 100*(1 - (k*(m+n+1))/(m*n))


def enregistrer_image_compressee(uk, sk, vk, nom_fichier):
    """
    Enregistre une image compressée dans un fichier
    """
    np.savez_compressed(nom_fichier, uk=uk, sk=sk, vk=vk)

def charger_image_compressee(nom_fichier):
    """
    Charge une image compressée depuis un fichier
    """
    data = np.load(nom_fichier)
    uk = data['uk']
    sk = data['sk']
    vk = data['vk']
    return uk, sk, vk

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

    return k

def afficher_images(A, Ak):
    """Affiche l'image originale et l'image compressée"""
    plt.subplot(1, 2, 1)
    plt.imshow(A, cmap='gray')
    plt.title("Image originale")
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(Ak, cmap='gray')
    plt.title("Image compressée")
    plt.axis('off')

    plt.show()


def traiter_couleurs(A):
    Ar = A[:,:,0]
    Ag = A[:,:,1]
    Ab = A[:,:,2]

    kr = approx_err_epsilon(Ar, 0.995)
    kg = approx_err_epsilon(Ag, 0.995)
    kb = approx_err_epsilon(Ab, 0.995)

    i = 0

    images = []

    for Ak in [Ar, Ag, Ab]:
        uk, vk, sk = uk_vk(Ak, 100)
        
        enregistrer_image_compressee(uk, sk, vk, "compressed/image_compressee" + str(i) + ".npz")
        i+=1

    for i in range(3):
        uk, sk, vk = charger_image_compressee("compressed/image_compressee" + str(i) + ".npz")
        Ak = uk @ np.diag(sk) @ vk
        images.append(Ak)

    x = np.stack(images, axis=2)
    print(A)
    x = np.clip(x, 0, 255)
    x = x.astype(np.uint8)
    afficher_images(A, x)

def main():
    """Programme principal"""
    img = plt.imread("paysage.jpg")

    #Taille

    shape = img.shape
    w_a = img.shape[0]
    h_a = img.shape[1]
    size_a = img.nbytes
    print(f"Longueur x hauteur : {w_a}*{h_a}")
    print(f"Taille : {size_a} pixels")
    print(f"Taille : {size_a/1024**2} Mo")

    A = img.astype(np.float32)

    # Calcul du rang k pour une approximation avec 99.5% de l'énergie de l'image originale
    k = approx_err_epsilon(A, 0.995)
    print(f"On a donc k = {k} pour une erreur de 99.5%")

    # Test du taux de compression

    k_list = [1,2,5,10,20,50,100]

    print("Pour chaque k listé on a : ")
    for k2 in k_list:
        print(score_compression(A,k2), "% : pour k =", k2)

    # On enregistre l'image compressée dans un fichier .npz

    uk, vk, sk = uk_vk(A, 100)

    enregistrer_image_compressee(uk, sk, vk, "compressed/image_compressee.npz")

    # Ici on la charge à présent 

    uk, sk, vk = charger_image_compressee("compressed/image_compressee.npz")
    Ak = uk @ np.diag(sk) @ vk
    afficher_images(A, Ak)

    # On peut afficher les informations sur l'image compressée

    size_ak = Ak.nbytes
    taille_ak_mo = uk.nbytes + sk.nbytes + vk.nbytes
    print(f"Taille de l'image compressée : {size_ak} pixels")
    print(f"Taille de l'image compressée : {taille_ak_mo/1024**2} Mo")
    print(f"Taux de compression : {taux_compression(A,k)} %")   

def main2():
    """On s'occupe du cas coloré"""

    img = plt.imread("couleurs.jpg")
    shape = img.shape
    w_a = img.shape[0]
    h_a = img.shape[1]
    size_a = img.nbytes
    print(f"Longueur x hauteur : {w_a}*{h_a}")
    print(f"Taille : {size_a} pixels")
    print(f"Taille : {size_a/1024**2} Mo")

    A = img.astype(np.uint8)


    traiter_couleurs(A)

if __name__ == "__main__":
    main2()
    
    
    
