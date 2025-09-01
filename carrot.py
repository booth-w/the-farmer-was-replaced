def plantCarrot():
	if get_ground_type() != Grounds.Soil:
		till()

	if num_items(Items.Carrot_seed) == 0:
		trade(Items.Carrot_seed)
	return plant(Entities.Carrots)

def fullCarrot():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
			plantCarrot()
			move(North)
		move(East)
