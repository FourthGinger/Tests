class HexTile:

    def __init__(self, q, r):
        self.q = q
        self.r = r

    def print_coords(self):
        print(f"{self.q},{self.r}")

