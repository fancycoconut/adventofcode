
def build_diagram_map(filename: str) -> list[list[str]]:
    lines = open(filename).readlines()

    map = []
    for line in lines:
        normalized_line = line.strip()

        line_array = []
        for char in normalized_line:
            line_array.append(char)
        map.append(line_array)
    return map

def print_diagram_map(map: list[list[str]]):
    rows = len(map)
    cols = len(map[0])

    for row in range(rows):
        output = ""
        for col in range(cols):
            output += map[row][col]
        print(output)
    print()

def get_starting_point(map: list[list[str]]) -> tuple[int, int]:
    cols = len(map[0])
    for col in range(cols):
        if map[0][col] == 'S':
            return (0, col)
    raise "Cannot find starting point"

def beam_can_move_down(pos: tuple[int, int], map: list[list[str]]) -> bool:
    rows = len(map)
    row = pos[0]
    col = pos[1]

    return row + 1 < rows and map[row + 1][col] != '^'

def mark_beam_going_down(pos: tuple[int, int], map: list[list[str]]):
    row = pos[0]
    col = pos[1]
    map[row + 1][col] = '|'

def beam_can_split(pos: tuple[int, int], map: list[list[str]]) -> bool:
    rows = len(map)
    row = pos[0]
    col = pos[1]
    return row + 1 < rows and map[row + 1][col] == '^'

def mark_beam_split(pos: tuple[int, int], map: list[list[str]]):
    row = pos[0]
    col = pos[1]
    map[row + 1][col-1] = '|'
    map[row + 1][col+1] = '|'

def analyze_diagram_map(starting_pos: tuple[int, int],  map: list[list[str]]):
    queue = [starting_pos]

    uniqueSplits = set()
    numOfSplits = 0
    while len(queue) > 0:
        #print_diagram_map(map)
        pos = queue.pop(0)
        row = pos[0]
        col = pos[1]

        if beam_can_move_down(pos, map):
            mark_beam_going_down(pos, map)
            queue.append((row + 1, col))
            continue

        if beam_can_split(pos, map):
            uniqueSplits.add(pos)
            mark_beam_split(pos, map)
            queue.append((row + 1, col - 1))
            queue.append((row + 1, col + 1))
            continue
    print(len(uniqueSplits))


def calculate_split_timelines(starting_pos: tuple[int, int], map: list[list[str]]) -> int:
    rows = len(map)
    cols = len(map[0])

    answer = 0
    beams = [0] * cols
    beams[starting_pos[1]] = map[0].index('S')
    for row in range(rows - 1):
        for col in range(cols):
            if map[row][col] == '^' and beams[col] > 0:
                beams[col - 1] += beams[col]
                beams[col + 1] += beams[col]
                answer += 1
                beams[col] = 0
            #print(beams)
    print(answer)
    print(sum(beams))

diagram_map = build_diagram_map("sample.txt")
print_diagram_map(diagram_map)
starting_point = get_starting_point(diagram_map)

analyze_diagram_map_part2(starting_point, diagram_map)

