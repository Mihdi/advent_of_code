import sys

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		content = file.read()
		bounds = content.split(',')
		for b in bounds:
			out.append(b.split('-'))
	return out

def invalid_ids_in_bound(lower_bound, upper_bound):
	out = set()
	lb = int(lower_bound)
	ub = int(upper_bound)
	for i in range(lb, ub+1):
		word = str(i)
		if len(word) % 2 == 1:
			continue
		mid = len(word)//2
		if word[:mid] == word[mid:]:
			out.add(word)
	return out

def sum_bounds(bounds):
	out = 0
	for b in bounds:
		found = invalid_ids_in_bound(b[0], b[1])
		out += sum([int(e) for e in found])
	return out

def solve(filename):
	bounds = parse_data(filename)
	res = sum_bounds(bounds)
	return res

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	print(solve(filename))