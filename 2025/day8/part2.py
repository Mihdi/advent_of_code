import sys

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		for line in file:
			coordinates = [int(e.strip()) for e in line.split(",")]
			out.append(coordinates)
	return out

def square_dist(a, b):
	return sum([(a[i] - b[i]) ** 2  for i in range(3)])

def process_distance_pairs(data):
	distances = []
	for i_a in range(len(data)):
		for i_b in range(i_a + 1, len(data)):
			d = square_dist(data[i_a], data[i_b])
			distances.append((i_a, i_b, d))
	return distances

def keep_n_biggest(distance_pairs, n):
	distance_pairs.sort(key=lambda a: a[2])
	return distance_pairs[:n]

def solve(filename):
	data = parse_data(filename)
	distance_pairs = process_distance_pairs(data)
	smaller_distance_pairs = keep_n_biggest(distance_pairs, len(distance_pairs))
	clusters = dict()
	for i in range(len(data)):
		clusters[i] = {i}

	for (i_a, i_b, _) in smaller_distance_pairs:
		unified_cluster = set(clusters[i_a].union(clusters[i_b]))
		for e in unified_cluster:
			clusters[e] = unified_cluster
		if len(set([id(clusters[k]) for k in clusters.keys()])) == 1:
			return data[i_a][0] * data[i_b][0]
	assert False, "shouldn't be able to reach this"

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
