def convert_line_to_rotation(line: str):
	sign = -1 if line[0] == "L" else 1
	data = int(line[1:])
	rot = sign * data

	return rot

def solve(filename):
	current_pos = 50
	zero_counts = 0

	with open(filename, 'r') as file:
		for line in file:
			rot = convert_line_to_rotation(line)

			current_pos = (current_pos + rot) % 100
			zero_counts += current_pos == 0

	return zero_counts


if __name__ == '__main__':
	filename = input("Which file do you want to solve?\n>")
	print(solve(filename))