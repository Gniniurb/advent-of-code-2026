from pathlib import Path

instructions = list(Path("input/day02.txt").read_text().strip())
waypoints = ['r','o','y','g','b','v']
current_position = 0
destination_position = 0
total_distance = 0

for instruction in instructions:
    destination_position = waypoints.index(instruction)
    distance = (destination_position - current_position) % len(waypoints)

    if distance == 0:
        distance = len(waypoints)
    
    total_distance += distance
    current_position = destination_position

print(f"Total distance: {total_distance}")