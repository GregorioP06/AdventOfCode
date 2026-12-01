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
    id_list: list[int] = map(lambda x: int(x), input_data)
    count: dict[int, int] = {}
    for id_ in id_list:
        if id_ in count:
            count[id_] += 1
        else:
            count[id_] = 1

    tuples = [(key, val) for key, val in count.items()]
    sorted_tuples = list(sorted(tuples, key=lambda t: t[1], reverse=True))
    res = sorted_tuples[0][0] * sorted_tuples[1][0] * sorted_tuples[2][0]

    return res


result = main(input_data)
print(result)
