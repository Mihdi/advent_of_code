import sys

def parse_data(filename: str):
	add = []
	mul = []

	with open(filename, 'r') as file:
		for line in file:
			raw_line = [e.strip() for e in line.split(" ")]
			filtered_line = [e for e in raw_line if e != ""]

			if any([e == "+" or e == "*" for e in filtered_line]):
				out = [add[i] if filtered_line[i] == "+" else mul[i] for i in range(len(filtered_line))]
				return out

			numbers = [int(e) for e in filtered_line]

			if len(add) == 0:
				add = [0 for _ in range(len(numbers))]
				mul = [1 for _ in range(len(numbers))]

			for i in range(len(numbers)):
				add[i] += numbers[i]
				mul[i] *= numbers[i]
		...


def solve(filename):
	data = parse_data(filename)
	out = sum(data)
	return out


if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
