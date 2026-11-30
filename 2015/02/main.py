def main() -> None:
    with open("./2015/02/gifts.txt") as f:
        raw_gifts = f.readlines()
        total = 0
        for gift in raw_gifts:
            sizes_str = gift.strip().split("x")
            [a, b, c] = [int(x) for x in sizes_str]
            ab = a*b
            bc = b*c
            ac = a*c
            total += 2*ab + 2*bc + 2*ac + min(ab, bc, ac)
        print(total)

if __name__ == "__main__":
    main()
