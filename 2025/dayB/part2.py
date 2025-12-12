import sys

def parse_data(filename: str):
	out = {"out": set()}
	with open(filename, 'r') as file:
		for line in file:
			raw_adjacency_line = line.split(':')
			label = raw_adjacency_line[0]
			neighbors = {e.strip() for e in raw_adjacency_line[1].strip().split(" ")}
			out[label] = neighbors
	return out

def invert_adjacency_matrix(adjacency_matrix):
	out = {k: set() for k in adjacency_matrix}
	for label in adjacency_matrix.keys():
		for neighbor in adjacency_matrix[label]:
			if neighbor not in out:
				out[neighbor] = set()
			out[neighbor].add(label)
	return out

def compute_topological_sort_and_depth(adjacency_matrix, inverted_adjacency_matrix, start_label):
	depths = {k: 0 for k in adjacency_matrix.keys()}

	# deep copy
	iam = {k: {e for e in inverted_adjacency_matrix[k]} for k in inverted_adjacency_matrix.keys()}

	queue = [l for l in inverted_adjacency_matrix.keys() if len(inverted_adjacency_matrix[l]) == 0]
	out = []

	while queue:
		current_label = queue.pop()
		out.append(current_label)

		for neighbor in adjacency_matrix[current_label]:
			depths[neighbor] = max(depths[neighbor], depths[current_label] + 1)
			iam[neighbor].remove(current_label)

			if len(iam[neighbor]) == 0:
				queue.append(neighbor)

	return (out, depths)


def enumerate_paths(inverted_adjacency_matrix, topological_order, start_label, end_label):
	nb_paths_to_end_label = {k: 0 if k != end_label else 1 for k in inverted_adjacency_matrix.keys()}
	seen_end_label_yet = False

	for node in reversed(topological_order):
		if node == end_label:
			seen_end_label_yet = True

		if not seen_end_label_yet:
			continue

		if nb_paths_to_end_label[node] == 0:
			continue

		for predecessor in inverted_adjacency_matrix[node]:
			nb_paths_to_end_label[predecessor] += nb_paths_to_end_label[node]

	return nb_paths_to_end_label[start_label]

def print_matrix(matrix):
	for k in matrix.keys():
		print(f"{k}:")
		for n in matrix[k]:
			print(f"\t{n}")
	print("")

def solve(filename, start_label, end_label):
	data = parse_data(filename)
	inverted_adjacency_matrix = invert_adjacency_matrix(data)
	(topological_order, depths) = compute_topological_sort_and_depth(data, inverted_adjacency_matrix, start_label)

	out = enumerate_paths(inverted_adjacency_matrix, topological_order, start_label, end_label)
	return out

if __name__ == '__main__':
	if len(sys.argv) < 4:
		filename = input("Which file do you want to solve?\n>")
		start_label = input("Which label is your start?\n>")
		end_label = input("Which label is your end?\n>")
	else:
		filename = sys.argv[1]
		start_label = sys.argv[2]
		end_label = sys.argv[3]

	print("PS: To solve the day, just use this script three times and then multiply the answers. sorry for the laziness.")
	print("")
	print(f"Solving <{filename}>: {start_label} -> {end_label}")
	sol = solve(filename, start_label, end_label)
	print(sol, len(str(sol)))
