INPUT_FILE_PATH = './inputs/2.txt'
WAYPOINT_COLORS = 'roygbv'
START_COLOR= 'r'

def read_program(path: str) -> str:
    with open(path) as file:
        program = file.read()

        return program


def distance_between(current_color: str, next_color: str) -> int:
    color_count = len(WAYPOINT_COLORS)
    steps = WAYPOINT_COLORS.index(next_color) - WAYPOINT_COLORS.index(current_color)

    return (steps - 1) % color_count + 1


def calculate_total_distance(program: str) -> int:
    total_distance = 0
    current_color = START_COLOR

    for next_color in program:
        total_distance += distance_between(current_color, next_color)
        current_color = next_color

    return total_distance


def count_colors(program: str) -> dict[str, int]:
    color_counts = {}

    for color in program:
        color_counts[color] = color_counts.get(color, 0) + 1

    return color_counts


def pick_furthest_color(current_color: str, color_counts: dict[str, int]) -> str:
    best_color = None
    best_distance = 0

    for color, count in color_counts.items():
        if count == 0:
            continue

        distance = distance_between(current_color, color)

        if distance > best_distance:
            best_color = color
            best_distance = distance

    return best_color

def rearrange_program(program: str) -> str:
    color_counts = count_colors(program)
    current_color = START_COLOR
    rearranged = ''

    for color in program:
        current_color = pick_furthest_color(current_color, color_counts)
        color_counts[current_color] -= 1
        rearranged += current_color

    return rearranged


def main() -> None:
    program = read_program(INPUT_FILE_PATH)

    print(calculate_total_distance(program))
    print(calculate_total_distance(rearrange_program(program)))


if __name__ == '__main__':
    main()