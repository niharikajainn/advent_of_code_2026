def min_instructions(barcode):
	for i in range(1, len(barcode)+1): # step size

		min_found = True

		for j in range(i):

			if len(set(barcode[j::i])) != 1 and ("?" not in barcode[j::i] or len(set(barcode[j::i])) != 2): # letters do not match at this step size
				min_found = False
				break

		if min_found:
			return i

	return i

def part_one():
	barcodes = [line.strip() for line in open("aoc_4.txt")]
	total_instructions = 0
	for barcode in barcodes:
		total_instructions += min_instructions(barcode)
	print(total_instructions)

def part_two():
	barcode = open("aoc_4.txt").read().replace("\n", "")
	print(min_instructions(barcode))


part_one()
part_two()

