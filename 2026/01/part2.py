def main() -> None:
    with open("./2026/01/ids.txt") as f:
        ids = f.readlines()
        ids_record: dict[str, int] = {}
        for id in ids:
            id = id.strip()
            if id in ids_record:
                ids_record[id] += 1
            else:
                ids_record[id] = 1

        min1 = ["", 10000]
        min2 = ["", 10000]
        min3 = ["", 10000]
        for id in ids_record:
            count = ids_record[id]
            if count < min3[1]:
                if count < min2[1]:
                    min3 = min2
                    if count < min1[1]:
                        min2 = min1
                        min1 = [id, count]
                    else:
                        min2 = [id, count]
                else:
                    min3 = [id, count]

        print(f"1: {min1}, 2: {min2}, 3: {min3}, result: {int(min1[0])*int(min2[0])*int(min3[0])}")

if __name__ == "__main__":
    main()
