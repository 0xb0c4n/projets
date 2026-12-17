import math
import numpy as np

def resolution_triangle_inf(A, b):
    n = A.shape[0]
    x = np.zeros(n)

    for i in range(n):
        somme = 0
        for j in range(i):
            somme += A[i,j]*x[j]

        x[i] = (b[i] - somme)/A[i,i]

    return x

def resolution_triangle_sup(A,b):
    n = A.shape[0]
    x = np.zeros(n)

    for i in range(n-1, -1, -1):
        somme = 0
        for j in range(i+1,n):
            somme += A[i,j]*x[j]
    
        x[i] = (b[i] - somme)/A[i,i]

    return x

def calcul_B(A):
    m,_ = A.shape
    B = np.zeros_like(A)

    for i in range(m):
        for j in range(i+1):
            if (i == j):
                B[i,j] = np.sqrt(A[i,j] - sum([B[i,l]**2 for l in range(i-1)]))
            else:
                B[i,j] = (A[i,j] - sum([B[i,k]*B[j,k] for k in range(j-1)]))/B[j,j]
    return B

def calcul_systeme(A,b):
    B = calcul_B(A)
    Bt = np.transpose(B)

    y = resolution_triangle_inf(B, b)
    x = resolution_triangle_sup(Bt, y)

    return x


def main():
    A = np.array([
        [4,2,0,0,0],
        [2,5,2,0,0],
        [0,2,5,2,0],
        [0,0,2,5,2],
        [0,0,0,2,5]
    ])

    b = [6,9,9,9,7]

    print(calcul_systeme(A,b))


if __name__ == "__main__":
    main()
