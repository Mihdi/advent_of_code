import sys

def parse_data(filename: str):
	fresh_ranges = []
	available_ids = []
	parse_mode = "fresh_ranges"

	with open(filename, 'r') as file:
		for line in file:
			if line == "\n":
				parse_mode = "available_ids"
				continue
			if parse_mode == "fresh_ranges":
				bounds = line.split("-")
				fresh_ranges.append((int(bounds[0]), int(bounds[1])))
				continue
			if parse_mode == "available_ids":
				available_ids.append(int(line))
				continue

	return (fresh_ranges, available_ids)

def intersects_with_simple_set(a, b):
	(a_lb, a_ub) = a
	(b_lb, b_ub) = b

	return any([
		b_lb <= a_lb and a_lb <= b_ub,
		b_lb <= a_ub and a_ub <= b_ub,
		a_lb <= b_lb and b_lb <= a_ub,
		a_lb <= b_ub and b_ub <= a_ub,
	])


def intersects_with_disjunctive_normal_form_set(candidate_set, disjunctive_normal_form_set):
	intersecting_subsets = []

	for dnf_subset_index in range(len(disjunctive_normal_form_set)):
		dnf_subset = disjunctive_normal_form_set[dnf_subset_index]
		if intersects_with_simple_set(candidate_set, dnf_subset):
			intersecting_subsets.append(dnf_subset_index)

	return intersecting_subsets

def remove_overlaps_from_ranges(fresh_ranges):
	disjunctive_normal_form_set = []

	for candidate_set in fresh_ranges:
		intersecting_subsets = intersects_with_disjunctive_normal_form_set(candidate_set, disjunctive_normal_form_set)

		new_lb = min([disjunctive_normal_form_set[i][0] for i in intersecting_subsets] + [candidate_set[0]])
		new_ub = max([disjunctive_normal_form_set[i][1] for i in intersecting_subsets] + [candidate_set[1]])

		new_dnfs = [disjunctive_normal_form_set[i] for i in range(len(disjunctive_normal_form_set)) if i not in intersecting_subsets]
		new_dnfs.append((new_lb, new_ub))
		disjunctive_normal_form_set = new_dnfs

	return disjunctive_normal_form_set	

def compute_number_possible_fresh_ingredients(args):
	(fresh_ranges, available_ids) = args

	overlapless_ranges = remove_overlaps_from_ranges(fresh_ranges)
	n_kept = sum([ub - lb + 1 for (lb, ub) in overlapless_ranges])
	return n_kept

def solve(filename):
	data = parse_data(filename)
	out = compute_number_possible_fresh_ingredients(data)
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
