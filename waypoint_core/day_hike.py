from waypoint_core.trail import Trail
from waypoint_core.mixins import ElevationMixin, RatingMixin



class DayHike(
    Trail,
    ElevationMixin,
    RatingMixin
):


    def __init__(
        self,
        trail_id,
        name,
        distance,
        elevation_gain_m,
        difficulty
    ):

        super().__init__(
            trail_id,
            name,
            distance,
            elevation_gain_m,
            difficulty
        )



    def estimated_time(self):

        hours = self.distance.magnitude / 5

        return f"{hours:.1f} hours"



    def summary(self):

        return f"Day hike: {self.name}"