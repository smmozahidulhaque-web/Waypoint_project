from waypoint_core.trail import Trail



class BackpackingRoute(Trail):


    def estimated_time(self):

        days = self.distance.magnitude / 15

        return f"{days:.1f} days"



    def summary(self):

        return f"Backpacking route: {self.name}"