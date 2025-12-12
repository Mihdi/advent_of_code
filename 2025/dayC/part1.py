import sys

def parse_data(filename: str):
	out = dict()
	out["shapes"] = []
	out["problems"] = []
	with open(filename, 'r') as file:
		for line in file:
			if ":" in line:
				if line[-2] == ":": # found index
					# shape_index = int(line.split(":")[0])
					# current_shape["shape_index"] = shape_index
					out["shapes"].append([])
					parser_state = "looking_for_shape_lines"
				else: # found requirement
					space_inventory_couple = line.split(":")
					space = [int(e) for e in space_inventory_couple[0].split("x")]
					assert len(space) == 2
					inventory = [int(e.strip()) for e in space_inventory_couple[1].strip().split(" ")]
					out["problems"].append({"space": space, "inventory": inventory})
			else:
				if line == "\n":
					parser_state == "expecting_index_or_requirement"
					continue
				current_line = [e == "#" for e in line[:-1]]
				out["shapes"][-1].append(current_line)
	return out

def pretty_print_data(data):
	print("shapes:")
	for shape_i in range(len(data["shapes"])):
		print(f"\t{shape_i}:")
		for line in data["shapes"][shape_i]:
			print(f"\t\t{line}")
	print("problems:")
	for problem in data["problems"]:
		print(f"\tspace: {problem["space"]}")
		print(f"\tinventory: {problem["inventory"]}")
		print("")

def shape_area(shape):
	return sum([sum(line) for line in shape])

def shape_comfy_area(shape):
	return sum([len(line) for line in shape])

def is_problem_solvable(problem, shapes):
	# lmao i tried this heuristic just for the fun of it and it worked !!
	# if it ain't broken don't fix it i guess x))
	# i'm so glad i won't have to generate every permutation
	# or starting to bring my big meta-heuristics guns

	area_available = problem["space"][0] * problem["space"][1]
	comfy_area = sum([problem["inventory"][i] * shape_comfy_area(shapes[i]) for i in range(len(shapes))])

	# remove trivial cases of having plenty of space
	if area_available >= comfy_area:
		return True

	# remove obviously impossible cases
	area_needed = sum([problem["inventory"][i] * shape_area(shapes[i]) for i in range(len(shapes))])

	return area_needed <= area_available

def solve_all(data):
	partial_results = [is_problem_solvable(problem, data["shapes"]) for problem in data["problems"]]
	out = sum(partial_results)
	return out

def solve(filename):
	data = parse_data(filename)
	pretty_print_data(data)
	print("------")
	out = solve_all(data)
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
