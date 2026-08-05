from waypoint_core.trail import Trail



class TrailRun(Trail):


    def estimated_time(self):

        hours = self.distance.magnitude / 10

        return f"{hours:.1f} hours"



    def summary(self):

        return f"Trail run: {self.name}"