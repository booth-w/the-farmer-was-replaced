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

def plantGrass():
	return plant(Entities.Grass)

def plantBush():
	return plant(Entities.Bush)

def plantTree():
	if get_pos_x() % 2 == 0 and get_pos_y() % 2 == 0:
		plant(Entities.Tree)
		return True
	return False

def plantCarrot():
	if get_ground_type() != Grounds.Soil:
		till()

	if num_items(Items.Carrot_seed) == 0:
		trade(Items.Carrot_seed)
	return plant(Entities.Carrots)

def plantPumpkin():
	if get_ground_type() != Grounds.Soil:
		till()

	if num_items(Items.Pumpkin_seed) == 0:
		trade(Items.Pumpkin_seed)
	return plant(Entities.Pumpkin)

def pumpkin(x, y, size):
	while True:
		grown = True
		for xx in range(size):
			for yy in range(size):
				goto(x + xx, y + yy)
				plantPumpkin()
				if not can_harvest():
					grown = False

		goto(x, y)
		if grown:
			harvest()
			return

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

def fullGrass():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
			plantGrass()
			move(North)
		move(East)

def fullWood():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
			if not plantTree():
				plantBush()
			move(North)
		move(East)

def fullCarrot():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
			plantCarrot()
			move(North)
		move(East)

def fullPumpkin():
	pumpkin(0, 0, get_world_size())

fullFields = [
	fullGrass,
	fullWood,
	fullCarrot,
	fullPumpkin
]

field = [
	plantGrass,
	plantGrass,
	plantGrass,
	plantGrass,
	plantGrass,
	plantCarrot,
	plantCarrot,
	plantCarrot,
	plantCarrot
]

while True:
	runNextFarm()
	continue
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
				if not plantTree():
					field[y % len(field)]()
			move(North)
		move(East)
