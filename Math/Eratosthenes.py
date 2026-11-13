# https://github.com/Mitsuharu-YAMAURA/competitive-programming-library


def eratosthenes(nmax: int, nmin: int = None):
    primeList = [True] * max(nmax + 1, 2)
    primeList[0] = False
    primeList[1] = False

    for i in range(2, nmax + 1):
        if primeList[i] == False:
            continue
        for j in range(i * i, nmax + 1, i):
            primeList[j] = False
    if nmin:
        return [i for i, prime in enumerate(primeList[nmin:], start=nmin) if prime]
    else:
        return [i for i, prime in enumerate(primeList) if prime]


# print(eratosthenes(10, 5))
