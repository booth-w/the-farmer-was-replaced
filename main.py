clear()

def goto(targetX, targetY):
	while get_pos_x() < x:
		move(East)
	while get_pos_x() > x:
		move(West)
	while get_pos_y() < y:
		move(North)
	while get_pos_y() > y:
		move(South)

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
	planted = False
	for xx in range(size):
		for yy in range(size):
			goto(x + xx, y + yy)
			if plantPumpkin():
				planted = True

	goto(x, y)
	if not planted:
		harvest()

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
	# pumpkin(0, 0, get_world_size())
	# continue
	for a in range(get_world_size()):
		if can_harvest():
			harvest()
			if plantTree():
				move(North)
				continue
			field[a % len(field)]()
		move(North)
	move(East)
