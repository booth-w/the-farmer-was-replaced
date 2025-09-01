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

def testGoto():
	goto(0, 0)
	if get_pos_x() != 0 or get_pos_y() != 0:
		quick_print("goto(0, 0) failed")

	goto(1, 0)
	if get_pos_x() != 1 or get_pos_y() != 0:
		quick_print("goto(1, 0) failed")

	goto (5, 0)
	if get_pos_x() != 5 or get_pos_y() != 0:
		quick_print("goto(5, 0) failed")

	goto(3, 4)
	if get_pos_x() != 3 or get_pos_y() != 4:
		quick_print("goto(3, 4) failed")

	goto(get_world_size() - 1, get_world_size() - 1)
	if get_pos_x() != get_world_size() - 1 or get_pos_y() != get_world_size() - 1:
		quick_print("goto(world_size-1, world_size-1) failed")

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

field = [
	plantGrass,
	plantGrass,
	plantGrass,
	plantGrass,
	plantCarrot,
	plantCarrot,
	plantCarrot
]

while True:
	pumpkin(2, 1, 2)
	continue
	for a in range(get_world_size()):
		if can_harvest():
			harvest()
			if plantTree():
				move(North)
				continue
			field[a % len(field)]()
		move(North)
	move(East)
