from pathlib import Path
from collections import Counter

waypoints = 'roygbv'


def calculate_distance(current, color):
    return (waypoints.index(color) - waypoints.index(current)) % len(waypoints) or len(waypoints)


def part1(instructions):
    current = 'r'
    total_distance = 0

    for instruction in instructions:
        total_distance += calculate_distance(current, instruction)
        current = instruction

    return total_distance


def part2(instructions):
    remaining = Counter(instructions)
    current = 'r'
    total_distance = 0

    for _ in instructions:
        instruction = max(+remaining, key=lambda color: calculate_distance(current, color))
        total_distance += calculate_distance(current, instruction)
        remaining[instruction] -= 1
        current = instruction

    return total_distance

instructions = Path("input/day02.txt").read_text().strip()
print(f"Total part 1: {part1(instructions)}")
print(f"Total part 2: {part2(instructions)}")
