def solve(input_data: str) -> int:
    data = list(map("roygbv".index, input_data))
    current = 0
    tot = 0
    for target in data:
        tot += (target - current) % 6 or 6
        current = target
    return tot


with open("2026/day2/input.txt") as f:
    input_data = f.read()

part1 = solve(input_data)
part2 = solve("".join(sorted(input_data, key="rvbgyo".index)))
print(f"Part 1: {part1}\nPart 2: {part2}")
