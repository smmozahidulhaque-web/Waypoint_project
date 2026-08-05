from waypoint_core.day_hike import DayHike



class GuidedDayHike(DayHike):


    def __init__(
        self,
        trail_id,
        name,
        distance,
        elevation_gain_m,
        difficulty,
        guide_name
    ):

        super().__init__(
            trail_id,
            name,
            distance,
            elevation_gain_m,
            difficulty
        )

        self.guide_name = guide_name



    def summary(self):

        parent = super().summary()

        return f"{parent} with guide {self.guide_name}"