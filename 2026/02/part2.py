INSTRUCTIONS="roggyrgyoyvyyrvyrgovrrvrgorgvrrygroyyorvgryggvrygoryoyygovrorvrvgrorgygyrvryoroorryryrgrrorvrrgrgrrvrrvgvggryoyoyvyrvrrroyrrgvorvyrrvgyggroggrrrrgyrgvgvvgvrrvrgryoogrvrrryvvgyrryorrvygrrrrrrryrorrgvoyoyyygvrrrgoyyrrrgygvoogyrvrrrygrgrooovogrryrggrvvrygygvrgrggggryrrrorygvyyrrgrrrgvyyoryvorvrgryrrrryyvrorrggryyyvrrrgovyvoogvgyorroyrvyyyvgyygorryoygrogrrrvgrvgvygovyygrvrrrrvgyyvgooryrrrryyroyorrrooogyyrrgogyvgygvoogrrvoygvvyrgvoororrvgroooovgoogrroggvvroryyyoyoyvyvvyrrvyggvoygyygoygvryyyvgyvrrgyggrryovryvyrrrrrorvrgrggvgyygogyrovrvogrvorgryrrvvgvgrvygrgyrrrvroyvovoggrgvrvrrgryrryrrggggrgvrgvyyogoygrrrygoryrvyrrryorrrrovgvrrryrorvgyygrvvggyvvygyvyyyggrvryyoorrrgvryrrvgrgvgyoryoryrogvrvyorgoggryoryrryyvrggrygvygooryggogyyggygggrrrrrvyrrgrgorgyvoryrrgrorooogrgvyrgyorvvgyoogrorrryrovogoovoogyggrgvgyygvrrvgrooygrggoovvyvrrgorrgorgryrygrrgvryrvrvrrvvrgvyrrorrorvgroorgryrrrrgvgygrrgoyggooryyrgggyoorovrygrrovgrygyoyo"
COLOR_SEQUENCES={
    "r": "oygbvr",
    "o": "ygbvro",
    "y": "gbvroy",
    "g": "bvroyg",
    "b": "vroygb",
    "v": "roygbv",
}
OPTIMAL_SEQUENCE="rvbgyo"

def main() -> None:
    # Get optimal sequence
    new_instructions = []
    letters_by_count = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for char in INSTRUCTIONS:
        letters_by_count[char] += 1
    for char in OPTIMAL_SEQUENCE:
        for _ in range(letters_by_count[char]):
            new_instructions.append(char)

    # Check the length
    sequence_total = 0
    current_pos = "r"
    for char in new_instructions:
        sequence_total += COLOR_SEQUENCES[current_pos].index(char) + 1
        current_pos = char
    print(sequence_total)

if __name__ == "__main__":
    main()
