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

        max1 = ["", 0]
        max2 = ["", 0]
        max3 = ["", 0]
        for id in ids_record:
            count = ids_record[id]
            if count > max3[1]:
                if count > max2[1]:
                    max3 = max2
                    if count > max1[1]:
                        max2 = max1
                        max1 = [id, count]
                    else:
                        max2 = [id, count]
                else:
                    max3 = [id, count]

        print(f"1: {max1}, 2: {max2}, 3: {max3}, result: {int(max1[0])*int(max2[0])*int(max3[0])}")

if __name__ == "__main__":
    main()
