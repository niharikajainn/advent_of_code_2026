from collections import deque

debug = False

def parse_button(curr, button):
	if debug:
		print("Before:", curr)
	button = button[1:len(button)-1] # remove enclosing brackets
	if debug:
		print("Button:", button)
	if button == "oct":
		return octal(curr)
	elif button == "bksp":
		return bksp(curr)
	elif "/" in button:
		return div(curr, int(button[1:]))
	elif "->" in button:
		return repl(curr, int(button[0:button.index("-")]), int(button[button.index(">")+1:]))
	elif "*" in button:
		return mult(curr, int(button[1:]))
	else:
		return app(curr, int(button))

def octal(curr):
	if debug:
		print("Octal")
		print(oct(curr))
	return int(oct(curr)[2:])
	

def bksp(curr):
	if debug:
		print("Backspace")
	curr_str = str(curr)
	if len(curr_str) == 1:
		return 0
	else:
		return int(curr_str[:-1])

def div(curr, divisor):
	if debug:
		print("Divide")
	return curr // divisor

def repl(curr, old, new):
	if debug:
		print("Replace")
	return int(str(curr).replace(str(old), str(new)))

def mult(curr, factor):
	if debug:
		print("Multiply")
	return curr * factor


def app(curr, num):
	if debug:
		print("Append")
	curr_str = str(curr)
	if curr == 0:
		return num
	else:
		return int(curr_str + str(num))

buttons = open("aoc_5.txt").read().strip().split(" ")

def microwave(max_presses, max_digits):
	reachable = set()
	frontier = deque()

	frontier.append(0)
	reachable.add(0)
	num_on_level = 1

	i = 0
	while (max_presses is None or i < max_presses) and frontier:
		for _ in range(num_on_level):
			val = frontier.popleft()
			for button in buttons:
				new_val = parse_button(val, button)
				if new_val not in reachable:
					if max_digits is None or len(str(new_val)) < max_digits:
						frontier.append(new_val)
						reachable.add(new_val)
		num_on_level = len(frontier)

		i += 1

	return sum(reachable)



def part_one():
	print(microwave(3, None))


def part_two():
	print(microwave(None, 5))

part_one()
part_two()



