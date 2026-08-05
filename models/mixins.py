class ElevationMixin:


    def grade_percent(self):

        return (
            self.elevation_gain_m /
            self.distance.magnitude
        ) * 100



class RatingMixin:


    def average_rating(self):

        return 4.5