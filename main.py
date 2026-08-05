from models.distance import Distance
from models.trail import Trail
from models.itinerary import Itinerary

trail = Trail(
    1,
    "Pine Ridge",
    Distance(10, "km"),
    250,
    "Moderate"
)

trip = Itinerary()
trip.add_trail(trail)

print(trail)
print(trip.total_distance())