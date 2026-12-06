def main() -> None:
    with open("./2026/03/map.txt") as f:
        squares_found: set[frozenset[tuple[int, int]]] = set()
        tree_map = [line.strip() for line in f.readlines()]
        edges: list[tuple[tuple[int, int], tuple[int, int]]] = []
        map_w = len(tree_map[0])
        map_h = len(tree_map)
        for y1 in range(map_h):
            for x1 in range(map_w):
                if tree_map[y1][x1] == "#":
                    for y2 in range(y1, map_h):
                        for x2 in range(x1 + 1 if y2 == y1 else 0, map_w):
                            if tree_map[y2][x2] == "#":
                                edges.append(((x1, y1), (x2, y2)))

        for edge in edges:
            [x1, y1] = edge[0]
            [x2, y2] = edge[1]

            edge_vector: tuple[int, int] = (x2 - x1, y2 - y1)
            # Rotated Edge Vector
            rev: tuple[int, int] = (edge_vector[1], -1 * edge_vector[0])

            [x3, y3] = x1 + rev[0], y1 + rev[1]
            [x4, y4] = x2 + rev[0], y2 + rev[1]

            points: list[tuple[int, int]] = [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]
            points_out_of_bounds = False
            for point in points:
                if not (0 <= point[0] <= map_w - 1 and 0 <= point[1] <= map_h - 1):
                    points_out_of_bounds = True
                    break

            if points_out_of_bounds:
                continue

            if tree_map[y3][x3] == "#" and tree_map[y4][x4] == "#":
                square = frozenset(points)
                squares_found.add(square)

        print(len(squares_found))

if __name__ == "__main__":
    main()
