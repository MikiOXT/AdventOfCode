def main() -> None:
    with open("./2026/03/map.txt") as f:
        squares_found = 0
        tree_map = f.readlines()
        for index, line in enumerate(tree_map):
            tree_indexes_set: set[int] = set([i if char == "#" else -1 for i, char in enumerate(line)])
            tree_indexes_set.remove(-1)
            tree_indexes: list[int] = list(tree_indexes_set)

            edges: list[tuple[int, int]] = []
            for i in range(len(tree_indexes)):
                for j in range(i + 1, len(tree_indexes)):
                    edges.append((tree_indexes[i], tree_indexes[j]))

            for edge in edges:
                line_index = index + abs(edge[0] - edge[1])
                if line_index + 1 > len(tree_map):
                    continue

                if tree_map[line_index][edge[0]] == "#" and tree_map[line_index][edge[1]] == "#":
                    squares_found += 1

        print(squares_found)

if __name__ == "__main__":
    main()
