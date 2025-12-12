import sys

def parse_data(filename: str):
	matrix = []
	width = None
	height = 0
	with open(filename, 'r') as file:
		for line in file:
			height += 1
			width = len(line) - 1
			matrix += line[:-1]
	return (matrix, width, height)

def convert_to_2d(one_d_pos, grid):
	raw_width_pos = one_d_pos % grid[1]
	raw_height_pos = one_d_pos // grid[1]

	bounded_width_pos = raw_width_pos if 0 <= raw_width_pos and raw_width_pos < grid[1] else None
	bounded_height_pos = raw_height_pos if 0 <= raw_height_pos and raw_height_pos < grid[2] else None

	return (bounded_width_pos, bounded_height_pos)

def convert_to_1d(two_d_pos, grid):
	return two_d_pos[1] * grid[1] + two_d_pos[0]

def check_neighbors(index, grid):
	neighbors = [
		(-1, -1), (0, -1), (1, -1),
		(-1,  0), (1,  0),
		(-1,  1), (0,  1), (1,  1),
	]

	index_2d = convert_to_2d(index, grid)

	count = 0
	for (w, h) in neighbors:
		neighbor_pos = (index_2d[0] + w, index_2d[1] + h)
		if not (0 <= neighbor_pos[0] and neighbor_pos[0] < grid[1] and 0 <= neighbor_pos[1] and neighbor_pos[1] < grid[2]):
			continue
		neighbor_pos_1d = convert_to_1d(neighbor_pos, grid)
		count += grid[0][neighbor_pos_1d] == "@"
	return count

def solve(filename):
	grid = parse_data(filename)
	out = 0
	current_count = None

	while current_count is None or current_count != 0:
		current_count = 0
		removable = []

		for i in range(len(grid[0])):
			if grid[0][i] != "@":
				continue

			n_neighbors = check_neighbors(i, grid)
			if n_neighbors < 4:
				removable.append(i)
				current_count += 1
				out += 1

		for i in removable:
			grid[0][i] = "x"
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))