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


def main(input_data: list[str]) -> int:
    instructions = list(input_data[0])
    current = Waypoints.r
    tot = 0
    for i in instructions:
        i = Waypoints[i]
        d = 0
        if i.value == current.value:
            d = 6
        elif i.value > current.value:
            d = i.value - current.value
        else:
            d = 6 - (current.value - i.value)
        tot += d
        current = i
    return tot


result = main(input_data)
print(result)
