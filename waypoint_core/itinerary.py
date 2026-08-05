from .distance import Distance


class Itinerary:

    def __init__(self):

        self.trails = []

    def add_trail(self, trail):

        self.trails.append(trail)

    def total_distance(self):

        total = 0

        for trail in self.trails:

            if trail.distance.unit == "km":
                total += trail.distance.magnitude
            else:
                total += trail.distance.convert().magnitude

        return Distance(total, "km")