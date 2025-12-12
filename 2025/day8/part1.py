import sys

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		for line in file:
			coordinates = [int(e.strip()) for e in line.split(",")]
			out.append(coordinates)
	return out

def build_kdtree(data):
	# actually i'm too lazy today so let's first try to see if we can compute all distances or if we need to optimize more
	...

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

def solve(filename, n):
	data = parse_data(filename)
	distance_pairs = process_distance_pairs(data)
	smaller_distance_pairs = keep_n_biggest(distance_pairs, n)
	clusters = dict()
	for i in range(len(data)):
		clusters[i] = {i}

	count = 0
	for (i_a, i_b, _) in smaller_distance_pairs:
		unified_cluster = set(clusters[i_a].union(clusters[i_b]))
		for e in unified_cluster:
			clusters[e] = unified_cluster
		count += 1

	unique_cluster_sizes = set([(id(clusters[k]), len(clusters[k])) for k in clusters.keys()])
	sorted_unique_cluster_sizes = sorted([e[1] for e in unique_cluster_sizes], reverse=True)
	kept = sorted_unique_cluster_sizes[:3]

	out = 1
	for e in kept:
		out *= e
	return out

if __name__ == '__main__':
	if len(sys.argv) < 3:
		filename = input("Which file do you want to solve?\n>")
		n = int(input("which n are you picking?"))
	else:
		filename = sys.argv[1]
		n = int(sys.argv[2])

	print(f"Solving <{filename}>:")
	sol = solve(filename, n)
	print(sol, len(str(sol)))
