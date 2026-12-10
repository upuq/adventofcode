from collections import deque
from heapq import heappop, heappush
from itertools import count
from pathlib import Path


def parse_regions(text):
    regions = []
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if line:
            rows.append(line)
        elif rows:
            regions.append(rows)
            rows = []
    if rows:
        regions.append(rows)
    return regions


def minimum_instructions(grid):
    height = len(grid)
    width = len(grid[0])
    robots = []
    shelters = []

    for y, row in enumerate(grid):
        if len(row) != width:
            raise ValueError("Region rows must have equal width")
        for x, tile in enumerate(row):
            if tile == "@":
                robots.append((y, x))
            elif tile == "S":
                shelters.append((y, x))

    if len(robots) != len(shelters):
        raise ValueError("Each robot must have a shelter")

    distances = []
    for start_y, start_x in robots:
        distance = {(start_y, start_x): 0}
        queue = deque([(start_y, start_x)])
        while queue:
            y, x = queue.popleft()
            for next_y, next_x in (
                (y - 1, x),
                (y + 1, x),
                (y, x - 1),
                (y, x + 1),
            ):
                position = (next_y, next_x)
                if (
                    0 <= next_y < height
                    and 0 <= next_x < width
                    and grid[next_y][next_x] in ".@S"
                    and position not in distance
                ):
                    distance[position] = distance[(y, x)] + 1
                    queue.append(position)
        distances.append([distance.get(shelter) for shelter in shelters])

    costs = [0] + [float("inf")] * ((1 << len(robots)) - 1)
    for robot_distances in distances:
        next_costs = [float("inf")] * len(costs)
        for mask, cost in enumerate(costs):
            if cost == float("inf"):
                continue
            for shelter_index, distance in enumerate(robot_distances):
                bit = 1 << shelter_index
                if distance is not None and not mask & bit:
                    new_mask = mask | bit
                    next_costs[new_mask] = min(
                        next_costs[new_mask], cost + distance
                    )
        costs = next_costs

    result = costs[-1]
    if result == float("inf"):
        raise ValueError("No assignment can place every robot in a shelter")
    return result


def minimum_broadcast_instructions(grid):
    height = len(grid)
    width = len(grid[0])
    robots = []
    shelters = set()

    for y, row in enumerate(grid):
        if len(row) != width:
            raise ValueError("Region rows must have equal width")
        for x, tile in enumerate(row):
            if tile == "@":
                robots.append((y, x))
            elif tile == "S":
                shelters.add((y, x))

    if len(robots) != len(shelters):
        raise ValueError("Each robot must have a shelter")

    distance_to_shelter = {shelter: 0 for shelter in shelters}
    queue = deque(shelters)
    while queue:
        y, x = queue.popleft()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            position = (y + dy, x + dx)
            next_y, next_x = position
            if (
                0 <= next_y < height
                and 0 <= next_x < width
                and grid[next_y][next_x] in ".@S"
                and position not in distance_to_shelter
            ):
                distance_to_shelter[position] = distance_to_shelter[(y, x)] + 1
                queue.append(position)

    if any(position not in distance_to_shelter for position in robots):
        raise ValueError("A robot cannot reach any shelter")

    def heuristic(positions):
        individual_distances = [
            distance_to_shelter[position] for position in positions
        ]
        return max(
            max(individual_distances),
            (sum(individual_distances) + len(positions) - 1) // len(positions),
        )

    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    start = tuple(sorted(robots))
    serial = count()
    queue = [(heuristic(start), 0, next(serial), start)]
    distances = {start: 0}

    while queue:
        _, steps, _, positions = heappop(queue)
        if steps != distances[positions]:
            continue
        if all(position in shelters for position in positions):
            return steps

        for dy, dx in directions:
            if dy:
                order = sorted(
                    range(len(positions)),
                    key=lambda index: positions[index][0],
                    reverse=dy > 0,
                )
            else:
                order = sorted(
                    range(len(positions)),
                    key=lambda index: positions[index][1],
                    reverse=dx > 0,
                )

            next_positions = list(positions)
            occupied = set(positions)
            for index in order:
                y, x = next_positions[index]
                occupied.remove((y, x))
                next_position = (y + dy, x + dx)
                next_y, next_x = next_position
                if (
                    0 <= next_y < height
                    and 0 <= next_x < width
                    and grid[next_y][next_x] in ".@S"
                    and next_position not in occupied
                ):
                    next_positions[index] = next_position
                occupied.add(next_positions[index])

            next_state = tuple(sorted(next_positions))
            next_steps = steps + 1
            if next_steps < distances.get(next_state, float("inf")):
                distances[next_state] = next_steps
                heappush(
                    queue,
                    (
                        next_steps + heuristic(next_state),
                        next_steps,
                        next(serial),
                        next_state,
                    ),
                )

    raise ValueError("No broadcast sequence can place every robot in a shelter")


def main():
    regions = parse_regions(Path("day10.txt").read_text(encoding="utf-8"))
    minimums = [minimum_instructions(region) for region in regions]
    product = 1
    for minimum in minimums:
        product *= minimum

    print("Part 1 region minimums:", minimums)
    print("Part 1 product:", product)

    broadcast_minimums = [
        minimum_broadcast_instructions(region) for region in regions
    ]
    broadcast_product = 1
    for minimum in broadcast_minimums:
        broadcast_product *= minimum

    print("Part 2 region minimums:", broadcast_minimums)
    print("Part 2 product:", broadcast_product)


if __name__ == "__main__":
    main()
