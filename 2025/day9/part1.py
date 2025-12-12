import sys

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		for line in file:
			coordinates = [int(e.strip()) for e in line.split(",")]
			out.append(coordinates)
	return out

def compute_area(a, b):
	x_val = abs(a[0] - b[0] + 1)
	y_val = abs(a[1] - b[1] + 1)

	return x_val * y_val

def process_area_pairs(data):
	distances = []
	for i_a in range(len(data)):
		for i_b in range(i_a + 1, len(data)):
			area = compute_area(data[i_a], data[i_b])
			distances.append((i_a, i_b, area))
	return distances

def keep_n_biggest(distance_pairs, n):
	distance_pairs.sort(key=lambda a: a[2], reverse=True)
	return distance_pairs[:n]

def solve(filename):
	data = parse_data(filename)
	distance_pairs = process_area_pairs(data)
	smaller_distance_pairs = keep_n_biggest(distance_pairs, 1)
	return smaller_distance_pairs

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
