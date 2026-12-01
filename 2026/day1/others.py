# solution(s) by other people

import collections

input_data = []
try:
    with open("input.txt") as file:
        for line in file:
            line = line.strip()
            if line:
                input_data.append(line)
except FileNotFoundError:
    with open("2026/day1/input.txt") as file:
        for line in file:
            line = line.strip()
            if line:
                input_data.append(line)


def main(input_data: list[str]) -> int:
    # input_data: list[str], one element per line of raw input
    data = collections.Counter(input_data).most_common()
    most = int(data[0][0]) * int(data[1][0]) * int(data[2][0])
    least = int(data[-1][0]) * int(data[-2][0]) * int(data[-3][0])

    return most, least


def mainv2(input_data: list[str]) -> (int, int):
    n = [int(n) for n in input_data]
    a, b, c, *_, x, y, z = sorted(set(n), key=n.count)
    return x * y * z, a * b * c


result = main(input_data)
result2 = mainv2(input_data)
print(result)
print(result2)
