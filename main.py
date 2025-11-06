"""
Contient une fonction nombre premier qui détermine si un nombre est premier
"""
from math import sqrt

#### Fonction secondaire


def isprime(p):

    """

    Retourne vrai si n est premier, faux sinon.


    Args:

        p: valeur entiere positive


    Returns:
        premier(0 ou 1): false
        premier(p) : sqrt(p)%2==0 : false
        premier(p) : (de2 à sqrt(p))%2!=0 : true

    """

    estpremier=True
    if p in (0,1):
        estpremier=False
        return False
    n=int(sqrt(p))
    for i in range(2,n+1):
        if p % i == 0:
            estpremier=False
            break
    return estpremier

#### Fonction principale


def main():
    """
    Teste la fonction nombre premier avec tous les nombres de 0 à 100
    """
    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
