def plantPumpkin():
	if get_entity_type() != Entities.Pumpkin:
		harvest()

	if get_ground_type() != Grounds.Soil:
		till()

	if num_items(Items.Pumpkin_seed) == 0:
		trade(Items.Pumpkin_seed)
	return plant(Entities.Pumpkin)

def pumpkin():
	grown = []
	for a in range(get_world_size()):
		grown.append([])
		for b in range(get_world_size()):
			grown[a].append(False)

	while True:
		for x in range(get_world_size()):
			for y in range(get_world_size()):
				if grown[x][y]:
					continue
				goto(x, y)
				plantPumpkin()
				if can_harvest():
					grown[x][y] = True

		grownFully = True
		for a in range(get_world_size()):
			for b in range(get_world_size()):
				if not grown[a][b]:
					grownFully = False
					break

		if grownFully:
			goto(0, 0)
			harvest()
			return
