import sys

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		for line in file:
			bank = []
			for c in line:
				if c == "\n":
					continue
				bank.append(int(c))
			out.append(bank)
	return out

def convert_solution_to_int(solution):
	out = 0
	for v in solution:
		out *= 10
		out += v
	return out

def argmax(arr):
	vmax = max(arr)
	for i in range(len(arr)):
		if arr[i] == vmax:
			return i
	...

def solve_bank(bank):
	print(f"for <{len(bank)}> {bank}")
	solution = []
	left = 0
	offset = 0

	right = len(bank)-11
	while len(solution) != 12:
		search_space = bank[left:right]
		print(f"\t got partial solution <{len(solution)}> {solution} - now looking into {search_space} - got l: {left}\t r:{right}")
		biggest_i = argmax(search_space)
		solution.append(search_space[biggest_i])
		left = offset + biggest_i + 1
		offset += biggest_i + 1
		right += 1

	out = convert_solution_to_int(solution)
	print(f"\t got {out}")
	return out

def solve(filename):
	banks = parse_data(filename)
	out = 0
	for b in banks:
		solution = solve_bank(b)
		out += solution
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	if filename == "sample.txt":
		assert sol == 3121910778619, f"found: {sol} instead of 3121910778619"
	print(sol, len(str(sol)))