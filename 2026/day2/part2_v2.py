def main(input_data: list[str]) -> int:
    data = list(map("roygbv".index, input_data[0]))

    current = 0
    tot = 0
    i = 0

    while data:
        # cerco il waypoint più lontano
        if (target := (current + i + 6) % 6) in data:
            data.remove(target)
            tot += (target - current) % 6 or 6
            current = target
            i = 0
        else:
            i -= 1

    return tot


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
result = main(input_data)
print(result)
