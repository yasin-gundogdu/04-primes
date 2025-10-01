"""Test pour vérifier si un nombre est premier."""

import math


def isprime(p):
    """Vérifie si un entier p est un nombre premier."""
    if p < 2:
        return False

    for d in range(2, int(math.sqrt(p)) + 1):
        if p % d == 0:
            return False
        return True


def main():
    """Fonction principale : teste la fonction isprime."""
    print(5, isprime(5))
    print(83, isprime(83))
    print(991, isprime(991))

    print("Nombres premiers < 100 :")
    for i in range(100):
        if isprime(i):
            print(i, end=" ")
    print()


if __name__ == "__main__":
    main()
