def main():
    with open("input", "r") as f:
        prg = f.read()

    farm = "roygbv"

    prg = [int(farm.index(p)) if p in farm else print() for p in prg]
    prg.pop()  # remove \n ou jsp quoi

    print(prg)

    distance = 0
    prevp: int = 0

    for p in prg:
        if p == prevp:
            distance += 6
        else:
            distance += (p - prevp) % 6
            prevp = p
        print(distance)


main()
