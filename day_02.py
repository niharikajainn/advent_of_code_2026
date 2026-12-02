from collections import defaultdict

sequence = open("aoc_2.txt").read().strip()
colors_dict = {c: i for i, c in enumerate("roygbv")}

def find_distance(operations):
	curr_pos = 0

	for instruction in operations:
		if colors_dict[instruction] <= curr_pos % 6:
			curr_pos += 6 - (curr_pos % 6 - colors_dict[instruction])
		else:
			curr_pos += colors_dict[instruction] - (curr_pos % 6)
		

	print(curr_pos)

def part_two():
	num_rs = sequence.count("r")
	reverse_rainbow = num_rs * "r" + "".join(sorted(list(sequence), key=lambda x: colors_dict[x], reverse=True))[:len(sequence) - num_rs]
	find_distance(reverse_rainbow)
	

def part_one():
	find_distance(sequence)

part_one()
part_two()
