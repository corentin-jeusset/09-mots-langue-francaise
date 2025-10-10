"""Programme sur les mots de la langue française"""

#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    """
    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[290761]
    'sans'
    >>> mots[166128]
    'gloire'
    """
    l = []
    with open(filename, mode = "r", encoding="utf8") as f:
        for ligne in f:
            mot = ligne.strip()
            l.append(mot)
    return l

def ensemble_mots(filename):
    """retourne les mots contenus dans filename

    Args:
        filename (str): nom du fichier

    Returns:
        list: la liste des mots

    >>> mots = ensemble_mots(FILENAME)
    >>> isinstance(mots, set)
    True
    >>> len(mots)
    336531
    >>> "glomérules" in mots
    True
    >>> "glycosudrique" in mots
    False
    """
    ensemble = set(read_data(filename))
    return ensemble


def mots_de_n_lettres(mots, n):
    """retourne le sous ensemble des mots de n lettres

    Args:
        mots (set): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres

    >>> mots = ensemble_mots(FILENAME)
    >>> m15 = mots_de_n_lettres(mots, 15)
    >>> isinstance(m15, set)
    True
    >>> len(m15)
    8730
    >>> list({ len(mots_de_n_lettres(mots,i)) for i in range(15,26)})
    [4418, 2, 4, 2120, 42, 11, 205, 977, 437, 8730, 94]
    >>> sorted(list(mots_de_n_lettres(mots,23)))[0]
    'constitutionnalisassent'
    >>> sorted(list(mots_de_n_lettres(mots,25)))
    ['anticonstitutionnellement', 'oto-rhino-laryngologistes']
    """
    ens = set()
    for elt in mots:
        if len(elt) == n:
            ens.add(elt)
    return ens


def mots_avec(mots, s):
    """retourne le sous ensemble des mots incluant la lettre l

    Args:
        mots (set): ensemble de mots
        s (str): chaine de caractères à inclure

    Returns:
        set: sous ensemble des mots incluant la chaine de caractères s

    >>> mots = ensemble_mots(FILENAME)
    >>> mk = mots_avec(mots, 'k')
    >>> isinstance(mk, set)
    True
    >>> len(mk)
    1621
    >>> sorted(list(mk))[35:74:7]
    ['ankyloseraient', 'ankyloserons', 'ankylostome', 'ankylosée', 'ashkénaze', 'bachi-bouzouks']
    >>> sorted(list(mk))[147:359:38]
    ['black', 'blackboulèrent', 'cheikhs', 'cokéfierais', 'dock', 'dénickeliez']
    >>> sorted(list(mk))[999::122]
    ['képi', 'nickela', 'parkérisiez', 'semi-coke', 'stockais', 'week-end']
    """
    ens = set()
    for elt in mots:
        if s in elt:
            ens.add(elt)
    return ens


def cherche1(mots, start, stop, n):
    """retourne le sous ensemble des mots de n lettres commençant par start et finissant par stop

    Args:
        mots (set): ensemble de mots
        start (str): première lettre
        stop (str): dernière lettre
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres commençant par start et finissant par stop

    >>> mots = ensemble_mots(FILENAME)
    >>> m_z = cherche1(mots, 'z', 'z', 7)
    >>> isinstance(m_z, set)
    True
    >>> len(m_z)
    10
    >>> sorted(list(m_z))[4:7]
    ['zinguez', 'zippiez', 'zonerez']
    """
    ens = set()
    for elt in mots:
        if len(elt) == n and elt.startswith(start) and elt.endswith(stop):
            ens.add(elt)
    return ens


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """effectue une recherche complexe dans un ensemble de mots

    Args:
        mots (set): ensemble de mots
        lstart (list): liste des préfixes
        lmid (list): liste des chaines de caractères intermédiaires
        lstop (list): liste des suffixes
        nmin (int): nombre de lettres minimum
        nmax (int): nombre de lettres maximum

    Returns:
        retourne le sous ensemble des mots sélectionnés par une recherche complexe

    >>> mots = ensemble_mots(FILENAME)
    >>> mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    >>> isinstance(mab17ez, set)
    True
    >>> len(mab17ez)
    1
    >>> mab17ez
    {'alphabétisassiez'}
    """
    ens = set()
    for elt in mots:
        if nmin <= len(elt) <= nmax:
            for start in lstart:
                if elt.startswith(start):
                    for mid in lmid:
                        if mid in elt:
                            for stop in lstop:
                                if elt.endswith(stop):
                                    ens.add(elt)
    return ens

def main():
    """Fonction permettant de tester les fonctions précédentes"""
    mots = ensemble_mots(FILENAME)
    m7 = mots_de_n_lettres(mots, 7)
    print(len(m7))
#     # # 27945 mots de 7 lettres
    print( random.sample(list(m7), 5))
    mk = mots_avec(mots, 'k')
    print(len(mk))
#     # # 1621 mots contenant un k
    print( random.sample(list(mk), 5))
    m7k = m7 & mk
    print(len(m7k))
#     # 180 mots de 7 lettres contenant un k
    mw = mots_avec(mots, 'w')
    mkw = mk & mw
    print(len(mkw))
#     # 32 mots contenant un k ET un w
    mz = mots_avec(mots, 'z')
    print(len(mz))
#     # 35177 mots contenant un z
    m_z = { mot for mot in mz if mot.startswith('z')}
    print(len(m_z))
#     # 796 mots commençant par z
    mz_ = { mot for mot in mz if mot.endswith('z')}
    print(len(mz_))
#     # 33118 mots terminant par z
    mznt = mz - m_z - mz_
    print(len(mznt))
#     # # 1330 mots avec z en position non terminale
    print(m_z & mz_)
    print(mznt&mk)
    m_k = { mot for mot in mk if mot.startswith('k')}
    print(len(m_k))
#     # 491 mots commençant par k
    mk_ = { mot for mot in mk if mot.endswith('k')}
    print(len(mk_))
#     # 84 mots terminant par k
    mknt = mk - m_k - mk_
    print(len(mknt))
#     # 1052 mots avec k en position non terminale
    print(mknt&mz)

if __name__ == "__main__":
    main()
