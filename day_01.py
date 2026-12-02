from collections import defaultdict
import math

ids = [int(line.strip()) for line in open("aoc_1.txt", "r").readlines()]

freq_dict = defaultdict(int)
for id in ids:
	freq_dict[id] += 1


def top_or_bottom_3(is_top=True):
	top_3 = sorted(freq_dict.items(), key=lambda x: x[1], reverse=is_top)[0:3]
	print(math.prod([item[0] for item in top_3]))

top_or_bottom_3(True)
top_or_bottom_3(False)
