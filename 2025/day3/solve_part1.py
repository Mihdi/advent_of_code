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

def solve_bank(bank):
	biggest_pair = (bank[-2], bank[-1])
	for i in range(len(bank) -1):
		current_rh_index = len(bank) - 1 - i
		current_lh_index = current_rh_index -1
		if bank[current_lh_index] >= biggest_pair[0]:
			biggest_pair = (bank[current_lh_index], max(biggest_pair))
	return biggest_pair

def solve(filename):
	banks = parse_data(filename)
	out = 0
	for b in banks:
		solution = solve_bank(b)
		solution_as_int = solution[0] * 10 + solution[1]
		out += solution_as_int
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	print(solve(filename))