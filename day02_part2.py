from pathlib import Path
from collections import Counter

instructions = list(Path("input/day02.txt").read_text().strip())
waypoints = ['r','o','y','g','b','v']

remaining = Counter(instructions)

current_position = 0
total_distance = 0

def distance_to(color):
    destination_position = waypoints.index(color)
    distance = (destination_position - current_position) % len(waypoints)

    if distance == 0:
        distance = len(waypoints)

    return distance

while remaining:
    instruction = max(remaining, key=distance_to)
    distance = distance_to(instruction)

    total_distance += distance
    current_position = waypoints.index(instruction)

    remaining[instruction] -= 1
    if remaining[instruction] == 0:
        del remaining[instruction]

print(f"Total distance: {total_distance}")