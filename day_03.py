from collections import defaultdict

grid = [list(line.strip()) for line in open("aoc_3.txt").readlines()]

tree_dict = defaultdict(list) # key: row number, val: list of cols
for r, row in enumerate(grid):
	for c, item in enumerate(row):
		if item == "#":
			tree_dict[r].append(c)

def part_one():
	num_squares = 0
	for r in tree_dict:
		for i in range(len(tree_dict[r])):
			left_corner = tree_dict[r][i]
			# print("Left corner:", left_corner)
			for j in range(i + 1, len(tree_dict[r])):
				right_corner = tree_dict[r][j]
				# print("Right corner:", right_corner)
				height =  r + (right_corner - left_corner)

				# for each top left and right corner pair, check if the bottom left and right corner of the square is in the tree dict
				if height in tree_dict and left_corner in tree_dict[height] and right_corner in tree_dict[height]:
					num_squares += 1
					# print("Square found:", r, left_corner, right_corner)

	return num_squares

def part_two():
	num_squares = part_one()
	for i in range(len(tree_dict)):
		for c_l in tree_dict[i]:
			left_corner = c_l
			for j in range(i+1, len(tree_dict)):
				for c_r in tree_dict[j]:
					if c_r > left_corner:
						right_corner = c_r
						dist_right = right_corner - left_corner
						dist_down = j - i
						if i+dist_right in tree_dict and left_corner - dist_down in tree_dict[i+dist_right] and j+dist_right in tree_dict and right_corner - dist_down in tree_dict[j+dist_right]:
								num_squares += 1

	return num_squares

print(part_one())
print(part_two())

