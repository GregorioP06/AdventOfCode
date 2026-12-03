from enum import Enum


class Waypoints(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


input_data = []
try:
    with open("input.txt") as file:
        for line in file:
            line = line.strip()
            if line:
                input_data.append(line)
except FileNotFoundError:
    with open("2026/day2/input.txt") as file:
        for line in file:
            line = line.strip()
            if line:
                input_data.append(line)


def calculate_distance(start: Waypoints, to: Waypoints) -> int:
    return (to.value - start.value) % 6 or 6


def main(input_data: list[str]) -> int:
    data = list(map(lambda x: Waypoints[x], input_data[0]))

    current = Waypoints.r
    tot = 0
    i = 0

    while data:
        # cerco il waypoint più lontano
        if (target := Waypoints((current.value + i + 6) % 6)) in data:
            data.remove(target)
            tot += calculate_distance(current, target)
            current = target
            i = 0
        else:
            i -= 1

    return tot


result = main(input_data)
print(result)
