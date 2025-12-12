import sys

def parse_data(filename: str):
	fresh_ranges = []
	available_ids = []
	parse_mode = "fresh_ranges"

	with open(filename, 'r') as file:
		for line in file:
			if line == "\n":
				parse_mode = "available_ids"
				continue
			if parse_mode == "fresh_ranges":
				bounds = line.split("-")
				fresh_ranges.append((int(bounds[0]), int(bounds[1])))
				continue
			if parse_mode == "available_ids":
				available_ids.append(int(line))
				continue

	return (fresh_ranges, available_ids)

def compute_number_fresh_ingredients(args):
	(fresh_ranges, available_ids) = args
	kept = []
	for i in available_ids:
		is_valid = False
		for (lb, ub) in fresh_ranges:
			if lb <= i and i <= ub:
				is_valid = True
				break
		if is_valid:
			kept.append(i)
	return len(kept)

def solve(filename):
	data = parse_data(filename)
	out = compute_number_fresh_ingredients(data)
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))