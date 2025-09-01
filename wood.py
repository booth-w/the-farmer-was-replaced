def plantBush():
	return plant(Entities.Bush)

def plantTree():
	if (get_pos_x() + get_pos_y()) % 2 == 0:
		plant(Entities.Tree)
		return True
	return False

def fullWood():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
			if not plantTree():
				plantBush()
			move(North)
		move(East)
