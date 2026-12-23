from HexTile import HexTile

class World:

    def __init__(self, radius):
        self.radius = radius
        self.tiles = {}

    def generate_world(self):

        limit = self.radius - 1

        for q in range(-limit, limit + 1):
            for r in range(-limit, limit + 1):

                if abs(q + r) <= limit:
                    tile = HexTile(q, r)
                    self.tiles[(q, r)] = tile