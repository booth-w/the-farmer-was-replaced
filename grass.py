def plantGrass():
	return plant(Entities.Grass)

def grass():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
			plantGrass()
			move(North)
		move(East)
