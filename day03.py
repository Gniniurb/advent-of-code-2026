from pathlib import Path

forest_input = Path("input/day03.txt").read_text().strip().splitlines()

def collect_tree_coordinates(forest):
    trees = set()
    for x, row in enumerate(forest):
        for y, col in enumerate(row):
            if col == "#":
                trees.add((x, y))
    return trees

def count_squares(forest):
    trees = collect_tree_coordinates(forest)
    height, width = len(forest), len(forest[0])
    count = 0
    for x, y in trees:
        side_length = 1
        while x + side_length < height and y + side_length < width:
            if (x + side_length, y) in trees and (x, y + side_length) in trees and (x + side_length, y + side_length) in trees:
                count += 1
            side_length += 1
    return count

def count_rotated_squares(forest):
    trees = collect_tree_coordinates(forest)
    count = 0
    for x1, y1 in trees:
        for x2, y2 in trees:
            if (x1, y1) == (x2, y2):
                continue
            dx, dy = x2 - x1, y2 - y1
            if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
                count += 1
    return count // 4 

print({"part1": count_squares(forest_input)})
print({"part2": count_rotated_squares(forest_input)})