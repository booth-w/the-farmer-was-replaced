clear()

def goto(targetX, targetY):
	currentX, currentY = get_pos_x(), get_pos_y()
	halfSize = get_world_size() // 2

	while currentX != targetX or currentY != targetY:
		xDiff = targetX - currentX
		yDiff = targetY - currentY

		if xDiff > halfSize:
			xDiff -= get_world_size()
		elif xDiff < -halfSize:
			xDiff += get_world_size()
		if yDiff > halfSize:
			yDiff -= get_world_size()
		elif yDiff < -halfSize:
			yDiff += get_world_size()

		if xDiff > 0:
			for a in range(xDiff):
				move(East)
		elif xDiff < 0:
			for a in range(-xDiff):
				move(West)
		if yDiff > 0:
			for a in range(yDiff):
				move(North)
		elif yDiff < 0:
			for a in range(-yDiff):
				move(South)

		currentX, currentY = get_pos_x(), get_pos_y()

def flip(count):
	for a in range(count):
		do_a_flip()

fullFields = [
	grass,
	wood,
	carrot,
	pumpkin,
	sunflower
]

def runNextFarm():
	counts = [
		num_items(Items.Hay),
		num_items(Items.Wood),
		num_items(Items.Carrot),
		num_items(Items.Pumpkin)
	]

	minIndex = 0
	for item in range(1, len(counts)):
		if counts[item] < counts[minIndex]:
			minIndex = item

	fullFields[minIndex]()

while True:
	runNextFarm()
