import sys

def parse_data(filename: str):
	out = dict()
	with open(filename, 'r') as file:
		for line in file:
			raw_adjacency_line = line.split(':')
			label = raw_adjacency_line[0]
			neighbors = {e.strip() for e in raw_adjacency_line[1].strip().split(" ")}
			out[label] = neighbors
	return out

def enumerate_paths(adjacency_matrix, start_labels = {"you"}, end_labels = {"out"}):
	queue = [l for l in start_labels]

	n_paths = 0

	while queue:
		current_label = queue.pop()
		for neighbor in adjacency_matrix[current_label]:
			if neighbor in end_labels:
				n_paths += 1
			else:
				queue.append(neighbor)

	return n_paths


def solve(filename):
	data = parse_data(filename)
	out = enumerate_paths(data)
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
