def plantPumpkin():
	if get_entity_type() != Entities.Pumpkin:
		harvest()

	if get_ground_type() != Grounds.Soil:
		till()

	if num_items(Items.Pumpkin_seed) == 0:
		trade(Items.Pumpkin_seed)
	return plant(Entities.Pumpkin)

def pumpkin(x, y, size):
	grown = []
	for a in range(size):
		grown.append([])
		for b in range(size):
			grown[a].append(False)

	while True:
		for xx in range(size):
			for yy in range(size):
				if grown[xx][yy]:
					continue
				goto(x + xx, y + yy)
				plantPumpkin()
				if can_harvest():
					grown[xx][yy] = True

		grownFully = True
		for a in range(size):
			for b in range(size):
				if not grown[a][b]:
					grownFully = False
					break

		if grownFully:
			goto(x, y)
			harvest()
			return

def fullPumpkin():
	pumpkin(0, 0, get_world_size())
