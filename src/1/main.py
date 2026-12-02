import math


def main():
    with open("input", "r") as f:
        N = [int(n) for n in f]

    list = []
    for n in N:
        if (n, N.count(n)) not in list:
            list.append((n, N.count(n)))

    l = sorted(list, key=lambda t: t[1], reverse=False)

    print(l)
    nbr = l[:3]

    res = math.prod([n[0] for n in nbr])
    print(res)


main()
