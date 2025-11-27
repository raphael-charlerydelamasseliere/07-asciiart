"""
    Programme encodant une chaîne de caractères en tuples selon un codage itératif et récursif.
"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne passée en argument

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    c = [s[0]]
    o = [1]
    for k in range(1,len(s)):
        if s[k]==s[k-1]:
            o[-1]+=1
            k+=1
        else :
            c.append(s[k])
            o.append(1)
            k+=1
    tupleresult = list(zip(c,o))

    return tupleresult


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne passée en argument

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    # cas de base
    # recherche nombre de caractères identiques au premier
    # appel récursif
    k=1
    n = 0
    if not s:
        return []
    k = 0
    while(k < len(s) and s[k]==(s[0])):
        n+=1
        k+=1
    reste = artcode_r(s[k:])
    tuplefinal = [(s[0], n)] + reste
    return tuplefinal

#### Fonction principale
def main():
    """
    Fonction principale de test des fonctions d'encodage itératif et récursif
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
