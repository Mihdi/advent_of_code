import sys

def verbose(s):
	VERBOSE = True
	if VERBOSE:
		print(s)

def convert_line_to_rotation(line: str):
	sign = -1 if line[0] == "L" else 1
	data = int(line[1:])
	rot = sign * data

	return rot, sign, data

def euclidian_division(a, b):
	q = a // b
	r = a % b

	if r < 0:
		r += abs(b)
		q -= 1

	verbose(f"got: {a} = {q} * {b} + {r}")
	return q, r

def solve(filename):
	current_pos = 50
	zero_counts = 0

	with open(filename, 'r') as file:
		for line in file:
			rot, sign, data = convert_line_to_rotation(line)
			
			simple_rot = rot % 100 - 100 if rot < 0 else rot % 100 # euclidian div but keeping the direction
			raw_new_pos = current_pos + simple_rot
			(_, new_pos) = euclidian_division(raw_new_pos, 100)

			did_cross = (current_pos != 0 and raw_new_pos < 0) or raw_new_pos > 100
			is_on_zero = new_pos == 0
			n_complete_rot = data // 100 - (current_pos == 0 and is_on_zero) # avoid counting twice

			total = n_complete_rot + did_cross + is_on_zero  

			if n_complete_rot:
				verbose(rot)
				verbose(f"c: {100}\tp:{current_pos}\tr:{rot}\tnew_p:{new_pos}\tn_rot_complete:{n_complete_rot}\tsimple_rot:{simple_rot}\traw_new_pos:{raw_new_pos}\tdid_cross:{did_cross}\tis_new_p_zero:{is_on_zero}\ttotal:{total}")

			zero_counts += total
			current_pos = new_pos

	verbose(f"zero_counts: {zero_counts}")
	return zero_counts


if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	print(solve(filename))